#!/usr/bin/env python3
"""Compare byte and content layers without claiming visual equivalence."""
import argparse
import json
from pathlib import Path
from ooxml_audit import audit_bytes, load_parts, sha

def compare(before, after):
    a = audit_bytes(before); b = audit_bytes(after)
    if a['integrity_errors'] or b['integrity_errors']: raise ValueError('repair package integrity before comparison')
    x = load_parts(before); y = load_parts(after)
    return {'before_sha256': sha(before), 'after_sha256': sha(after), 'byte_identical': before == after,
            'content_layers_equal': {k: a['signature'][k] == b['signature'][k] for k in a['signature']},
            'added_parts': sorted(set(y)-set(x)), 'removed_parts': sorted(set(x)-set(y)),
            'changed_parts': sorted(n for n in x.keys() & y.keys() if x[n] != y[n]),
            'layout_equivalence': 'NOT_ESTABLISHED', 'rendered_pixel_comparison': 'NOT_PERFORMED',
            'instruction': 'Content equality does not authorize overwrite or prove layout equality.'}

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('before',type=Path);p.add_argument('after',type=Path);p.add_argument('--output',type=Path);a=p.parse_args()
    result=compare(a.before.read_bytes(),a.after.read_bytes());text=json.dumps(result,ensure_ascii=False,indent=2)
    if a.output:
        if a.output.resolve() in {a.before.resolve(),a.after.resolve()}:p.error('output must differ from inputs')
        with a.output.open('x', encoding='utf-8') as stream:
            stream.write(text+'\n')
    else:print(text)

if __name__=='__main__':main()
