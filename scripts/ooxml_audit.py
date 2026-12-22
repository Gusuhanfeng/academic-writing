#!/usr/bin/env python3
"""Read-only OOXML integrity and privacy inventory; never a visual verdict."""
from __future__ import annotations
import argparse
import hashlib
import io
import json
import posixpath
import re
import zipfile
from pathlib import Path, PurePosixPath
from xml.etree import ElementTree as ET
from urllib.parse import unquote, urlsplit

W = 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'
M = 'http://schemas.openxmlformats.org/officeDocument/2006/math'
A = 'http://schemas.openxmlformats.org/drawingml/2006/main'
P = 'http://schemas.openxmlformats.org/presentationml/2006/main'
R = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships'
MAX_BYTES = 80 * 1024 * 1024
PATTERNS = {
    'local-user-path': re.compile(r'(?:[A-Za-z]:[\\/](?:Users|home)[\\/]|/(?:Users|home)/[^/\s]+/|file:/{2,}|\\\\[A-Za-z0-9_.-]+\\)', re.I),
    'credential-pattern': re.compile(r'(?:-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----|\bgh[pousr]_[A-Za-z0-9]{20,}|\bsk-[A-Za-z0-9_-]{24,})'),
}

def sha(data):
    return hashlib.sha256(data).hexdigest()

def text_findings(text, location):
    return [{'category': key, 'location': location} for key, pattern in PATTERNS.items() if pattern.search(text)]

def load_parts(data: bytes):
    with zipfile.ZipFile(io.BytesIO(data)) as z:
        infos = z.infolist()
        names = [i.filename for i in infos if not i.is_dir()]
        if len(names) != len(set(names)):
            raise ValueError('duplicate ZIP member')
        if sum(i.file_size for i in infos) > MAX_BYTES:
            raise ValueError('expanded package exceeds inspection limit')
        for name in names:
            if '\\' in name or name.startswith('/') or '..' in PurePosixPath(name).parts:
                raise ValueError('unsafe ZIP member name')
        return {name: z.read(name) for name in names}

def rel_owner(name):
    if name == '_rels/.rels':
        return ''
    before, after = name.rsplit('/_rels/', 1)
    return before + '/' + after[:-5]

def resolve_target(owner, target):
    path = unquote(urlsplit(target).path)
    return posixpath.normpath(path.lstrip('/') if path.startswith('/') else posixpath.join(posixpath.dirname(owner), path))

def xml_signature(node):
    """Namespace-prefix independent; preserve delimiters and operator attrs."""
    return [node.tag, sorted(node.attrib.items()), node.text or '', [xml_signature(c) for c in node]]

def content_signature(parts):
    body = []
    equations = []
    roots = []
    if 'word/document.xml' in parts:
        roots.append(('word/document.xml', ET.fromstring(parts['word/document.xml'])))
    elif 'ppt/presentation.xml' in parts:
        pres = ET.fromstring(parts['ppt/presentation.xml'])
        rels = ET.fromstring(parts['ppt/_rels/presentation.xml.rels'])
        targets = {e.get('Id'): resolve_target('ppt/presentation.xml', e.get('Target', '')) for e in rels}
        for sid in pres.findall(f'.//{{{P}}}sldId'):
            target = targets[sid.get(f'{{{R}}}id')]
            roots.append((target, ET.fromstring(parts[target])))
    for name, root in roots:
        body.append(''.join(e.text or '' for e in root.iter() if e.tag in {f'{{{W}}}t', f'{{{A}}}t'}))
        equations.extend(xml_signature(e) for e in root.iter(f'{{{M}}}oMath'))
    return {
        'ordered_body_text': sha(json.dumps(body, ensure_ascii=False).encode()),
        'native_equation_structure': sha(json.dumps(equations, ensure_ascii=False).encode()),
        'svg_hash_multiset': sorted(sha(b) for n, b in parts.items() if n.endswith('.svg')),
        'media_hash_multiset': sorted(sha(b) for n, b in parts.items() if '/media/' in n),
        'ordered_body_part_count': len(roots),
    }

def audit_bytes(data: bytes, label='package', depth=0, budget=None):
    if budget is None:
        budget = [MAX_BYTES]
    parts = load_parts(data)
    if depth == 0 and ("[Content_Types].xml" not in parts or "_rels/.rels" not in parts
                       or not {"word/document.xml", "ppt/presentation.xml"}.intersection(parts)):
        raise ValueError("Missing DOCX/PPTX package components")
    budget[0] -= sum(map(len, parts.values()))
    if budget[0] < 0:
        raise ValueError('nested package inspection budget exceeded')
    findings = []
    broken = []
    parsed = {}
    for name, value in parts.items():
        where = label + '!' + name
        if name.endswith(('.xml', '.rels', '.svg')):
            if b'<!DOCTYPE' in value.upper() or b'<!ENTITY' in value.upper():
                raise ValueError('DTD/entity declarations are not supported')
            try:
                root = ET.fromstring(value)
            except ET.ParseError:
                broken.append({'part': name, 'reason': 'invalid XML'})
                continue
            parsed[name] = root
            findings.extend(text_findings(value.decode('utf-8', errors='replace'), where))
            for e in root.iter():
                local = e.tag.rsplit('}', 1)[-1]
                if local in {'creator', 'lastModifiedBy', 'Company', 'Manager'} and (e.text or '').strip():
                    findings.append({'category': 'identity-metadata', 'location': where + ':' + local})
                for key in ('author', 'initials'):
                    if any(k.rsplit('}', 1)[-1] == key and v.strip() for k, v in e.attrib.items()):
                        findings.append({'category': 'reviewer-metadata', 'location': where})
            if name == 'docProps/custom.xml':
                findings.append({'category': 'custom-properties-review', 'location': where})
        elif value.startswith(b'PK\x03\x04'):
            if depth >= 3:
                findings.append({'category': 'nested-depth-uninspected', 'location': where})
            else:
                nested = audit_bytes(value, where, depth + 1, budget)
                findings.extend(nested['privacy_findings'])
                broken.extend({'part': name + '!' + v['part'], 'reason': v['reason']} for v in nested['integrity_errors'])
        elif '/embeddings/' in name or name.endswith(('.bin', '.dat')):
            findings.append({'category': 'opaque-binary-review', 'location': where})
    for name, root in parsed.items():
        if not name.endswith('.rels'):
            continue
        owner = rel_owner(name)
        for rel in root:
            target = rel.get('Target', '')
            if rel.get('TargetMode') == 'External':
                category = 'external-link-review' if target.startswith(('https://', 'http://')) else 'external-local-or-opaque-link'
                findings.append({'category': category, 'location': label + '!' + name})
                continue
            resolved = resolve_target(owner, target)
            if resolved not in parts:
                broken.append({'part': name, 'reason': 'missing relationship target', 'target': resolved})
    content_types = parsed.get('[Content_Types].xml')
    if content_types is not None:
        for e in content_types:
            name = e.get('PartName')
            if name and name.lstrip('/') not in parts:
                broken.append({'part': '[Content_Types].xml', 'reason': 'override targets absent part', 'target': name.lstrip('/')})
    counts = {'native_equations': 0, 'comments': 0, 'tracked_changes': 0, 'hidden_text': 0,
              'speaker_note_text_nodes': 0, 'hidden_slides': 0, 'animations': 0, 'transitions': 0}
    fonts = set()
    for name, root in parsed.items():
        for e in root.iter():
            if e.tag == f'{{{M}}}oMath': counts['native_equations'] += 1
            if e.tag in {f'{{{W}}}comment', f'{{{P}}}cm'}: counts['comments'] += 1
            if e.tag in {f'{{{W}}}ins', f'{{{W}}}del', f'{{{W}}}moveFrom', f'{{{W}}}moveTo'}: counts['tracked_changes'] += 1
            if e.tag == f'{{{W}}}vanish' and e.get(f'{{{W}}}val', '1') not in {'0', 'false', 'off'}: counts['hidden_text'] += 1
            if e.tag == f'{{{P}}}sld' and e.get('show') in {'0', 'false'}: counts['hidden_slides'] += 1
            if e.tag == f'{{{P}}}timing': counts['animations'] += 1
            if e.tag == f'{{{P}}}transition': counts['transitions'] += 1
            if e.tag.rsplit('}', 1)[-1] in {'latin', 'ea', 'cs'} and e.get('typeface'): fonts.add(e.get('typeface'))
            if e.tag == f'{{{W}}}rFonts': fonts.update(v for k,v in e.attrib.items() if k.rsplit('}',1)[-1] in {'ascii','hAnsi','eastAsia','cs'})
        if name.startswith('ppt/notesSlides/notesSlide'):
            for shape in root.iter(f'{{{P}}}sp'):
                ph = shape.find(f'.//{{{P}}}ph')
                if ph is not None and ph.get('type') in {'sldNum', 'dt', 'hdr', 'ftr'}: continue
                counts['speaker_note_text_nodes'] += sum(bool((t.text or '').strip()) for t in shape.iter(f'{{{A}}}t'))
    return {'sha256': sha(data), 'part_count': len(parts), 'integrity_errors': broken,
            'privacy_findings': findings, 'counts': counts, 'declared_fonts': sorted(fonts),
            'signature': content_signature(parts) if not broken and depth == 0 else None,
            'visual_review': 'NOT_PERFORMED', 'font_glyph_verification': 'NOT_PERFORMED',
            'privacy_complete': False}

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('input', type=Path); p.add_argument('--output', type=Path)
    args = p.parse_args()
    try:
        result = audit_bytes(args.input.read_bytes(), args.input.name)
    except (ValueError, zipfile.BadZipFile, KeyError, ET.ParseError) as e:
        result = {'integrity_errors': [{'part': 'package', 'reason': str(e)}], 'visual_review': 'NOT_PERFORMED'}
    out = json.dumps(result, ensure_ascii=False, indent=2)
    if args.output:
        if args.output.resolve() == args.input.resolve(): p.error('output must differ from input')
        with args.output.open('x', encoding='utf-8') as stream:
            stream.write(out + '\n')
    else: print(out)
    return 1 if result['integrity_errors'] else 0

if __name__ == '__main__':
    raise SystemExit(main())
