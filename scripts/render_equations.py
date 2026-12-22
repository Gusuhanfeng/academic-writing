#!/usr/bin/env python3
"""Render a MathText subset and audit actual glyph fonts, including fallbacks."""
import argparse
import json
import re
import unicodedata
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.mathtext import MathTextParser

def render(source,out,font='Times New Roman',no_calligraphy=False):
    spec=json.loads(Path(source).read_text('utf-8'));items=spec['equations']
    if out.exists():raise ValueError('use a fresh output directory')
    faces=[font,font+':italic',font+':bold',font+':bold:italic']
    allowed={font_manager.get_font(font_manager.findfont(face,fallback_to_default=False)).postscript_name for face in faces}
    if len({e['id'] for e in items})!=len(items):raise ValueError('duplicate equation id')
    for item in items:
        if not re.fullmatch(r'[a-zA-Z0-9_-]+',item['id']):raise ValueError('unsafe equation id')
        if re.search(r'\\math(?:cal|scr|frak)\b',item['tex']) or any('SCRIPT' in unicodedata.name(c,'') or 'FRAKTUR' in unicodedata.name(c,'') for c in item['tex']):raise ValueError('this renderer requires explicit symbol mapping for calligraphic expressions; it never silently flattens them')
    matplotlib.rcParams.update({'mathtext.fontset':'custom','mathtext.rm':font,'mathtext.it':font+':italic','mathtext.bf':font+':bold','mathtext.bfit':font+':bold:italic','mathtext.sf':font,'mathtext.tt':font,'mathtext.cal':font+':italic','mathtext.fallback':'cm','svg.fonttype':'path','svg.hashsalt':'academic-skills','font.family':font})
    parser=MathTextParser('path');audits=[]
    # Legacy CM math fonts use non-Unicode character slots for delimiters/operators.
    symbol_prefixes=('radical','paren','bracket','brace','floor','ceiling','angbracket','arrow','vextend','slash','backslash','union','intersection','integral','contintegral','summation','product','coproduct','hat','tilde','logical','circle','bar','element','openbullet','similar','nabla','turnstile','wreathproduct','subset','superset','section','dagger','paragraph','club','diamond','heart','spade')
    for item in items:
        parsed=parser.parse('$'+item['tex']+'$',dpi=72);glyphs=[]
        for glyph in parsed.glyphs:
            if len(glyph) not in {5,6}:raise ValueError('unsupported MathText glyph record')
            face,size,code=glyph[:3]
            glyph_index=glyph[3] if len(glyph)==6 else face.get_char_index(code)
            glyph_name=face.get_glyph_name(glyph_index)
            family=face.postscript_name;known_symbol=family in {'Cmex10','Cmsy10'} and glyph_name.startswith(symbol_prefixes)
            if family not in allowed and chr(code).isalpha() and not known_symbol:raise ValueError('target letter font fallback detected: '+item['id'])
            glyphs.append({'font':family,'character_code':code,'glyph_name':glyph_name,'requested_family':family in allowed,'legacy_symbol_slot':known_symbol})
        audits.append({'id':item['id'],'tex':item['tex'],'glyphs':glyphs,'linear_slash_review': '/' in item['tex']})
    out.mkdir(parents=True)
    for item in items:
        fig=plt.figure(figsize=(12,2));fig.text(0,0,'$'+item['tex']+'$',fontsize=30)
        for suffix in ['svg','png']:fig.savefig(out/(item['id']+'.'+suffix),format=suffix,dpi=240,bbox_inches='tight',pad_inches=.04,transparent=True,metadata={'Date':None} if suffix=='svg' else None)
        plt.close(fig)
    receipt={'requested_font':font,'letter_font_verification':'ACTUAL_MATHTEXT_GLYPHS','office_rendering':'NOT_PERFORMED','equations':audits}
    (out/'font-audit.json').write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    return receipt

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('source',type=Path);p.add_argument('output',type=Path);p.add_argument('--font',default='Times New Roman');p.add_argument('--no-calligraphy',action='store_true');a=p.parse_args()
    r=render(a.source,a.output,a.font,a.no_calligraphy);print('Rendered '+str(len(r['equations']))+' equations with glyph audit')

if __name__=='__main__':main()
