#!/usr/bin/env python3
"""Set target OMML letter fonts in a copy while preserving math structure."""
import argparse
import copy
import io
import json
import zipfile
from pathlib import Path
from lxml import etree as E
from ooxml_audit import load_parts, sha

M='http://schemas.openxmlformats.org/officeDocument/2006/math'
W='http://schemas.openxmlformats.org/wordprocessingml/2006/main'
NS={'m':M,'w':W}
def tag(ns,name):return '{'+ns+'}'+name
def target(ch,greek):return ('A'<=ch<='Z' or 'a'<=ch<='z' or (greek and '\u0370'<=ch<='\u03ff' and ch.isalpha()))

def change(data,font='Times New Roman',greek=False):
    parts=load_parts(data);original=dict(parts);count=0
    for name in list(parts):
        if not name.startswith('word/') or not name.endswith('.xml'):continue
        if b'<!DOCTYPE' in parts[name].upper() or b'<!ENTITY' in parts[name].upper():raise ValueError('DTD/entity declarations are not supported')
        root=E.fromstring(parts[name],parser=E.XMLParser(resolve_entities=False,no_network=True));changed=False
        for run in list(root.xpath('//m:oMath//m:r',namespaces=NS)):
            ts=run.findall('m:t',NS)
            if len(ts)!=1:continue
            text=ts[0].text or ''
            if not any(target(c,greek) for c in text):continue
            if any(child.tag not in {tag(M,'rPr'),tag(W,'rPr'),tag(M,'t')} for child in run):raise ValueError('unsupported mixed OMML run; inspect manually')
            mpr=run.find('m:rPr',NS);nor=mpr.find('m:nor',NS) if mpr is not None else None
            normal=nor is not None and nor.get(tag(M,'val'),'1') not in {'0','false','off'}
            sty=mpr.find('m:sty',NS) if mpr is not None else None
            style=sty.get(tag(M,'val')) if sty is not None else ('p' if normal else 'i')
            segments=[]
            for ch in text:
                yes=target(ch,greek)
                if segments and segments[-1][0]==yes:segments[-1][1]+=ch
                else:segments.append([yes,ch])
            parent=run.getparent();at=parent.index(run)
            for yes,value in segments:
                rr=copy.deepcopy(run);rr.find('m:t',NS).text=value
                if yes:
                    mm=rr.find('m:rPr',NS)
                    if mm is None:mm=E.Element(tag(M,'rPr'));rr.insert(0,mm)
                    # Preserve custom scripts by stopping rather than silently flattening calligraphy.
                    scr=mm.find('m:scr',NS)
                    if scr is not None and scr.get(tag(M,'val')) not in {None,'roman'}:raise ValueError('non-Roman math script requires explicit symbol mapping')
                    nn=mm.find('m:nor',NS)
                    if nn is None:nn=E.Element(tag(M,'nor'));mm.insert(1 if len(mm) and mm[0].tag==tag(M,'lit') else 0,nn)
                    nn.set(tag(M,'val'),'1')
                    wp=rr.find('w:rPr',NS)
                    if wp is None:wp=E.Element(tag(W,'rPr'));rr.insert(list(rr).index(mm)+1,wp)
                    rf=wp.find('w:rFonts',NS)
                    if rf is None:rf=E.Element(tag(W,'rFonts'));wp.insert(0,rf)
                    for key in ['ascii','hAnsi','cs']:rf.set(tag(W,key),font)
                    for key in ['asciiTheme','hAnsiTheme','cstheme','csTheme']:rf.attrib.pop(tag(W,key),None)
                    for key,value_flag in [('i',style in {'i','bi'}),('b',style in {'b','bi'})]:
                        e=wp.find('w:'+key,NS)
                        # Existing explicit Word properties are retained unless math style overrides them.
                        if e is None or sty is not None:
                            if e is None:e=E.SubElement(wp,tag(W,key))
                            e.set(tag(W,'val'),'1' if value_flag else '0')
                    count+=len(value);changed=True
                parent.insert(at,rr);at+=1
            parent.remove(run)
        if changed:parts[name]=E.tostring(root,encoding='UTF-8',xml_declaration=True,standalone=True)
    out=io.BytesIO()
    with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED) as z:
        for n,b in parts.items():z.writestr(n,b)
    changed_parts=[n for n in parts if parts[n]!=original[n]]
    return out.getvalue(),{'target_letter_count':count,'requested_font':font,'changed_parts':changed_parts,
                           'verification':'OOXML_SETTING_ONLY; verify actual Office glyphs and pagination',
                           'source_sha256':sha(data),'output_sha256':sha(out.getvalue())}

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('source',type=Path);p.add_argument('output',type=Path);p.add_argument('--font',default='Times New Roman');p.add_argument('--greek',action='store_true');a=p.parse_args()
    if a.output.exists() or a.output.with_suffix('.font-audit.json').exists() or a.output.resolve()==a.source.resolve():p.error('use a new output file and receipt')
    data,receipt=change(a.source.read_bytes(),a.font,a.greek);a.output.write_bytes(data);a.output.with_suffix('.font-audit.json').write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');print(json.dumps(receipt,ensure_ascii=False))

if __name__=='__main__':main()
