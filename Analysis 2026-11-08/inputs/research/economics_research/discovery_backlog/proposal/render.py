"""Build the proposal, review, research plan and offline practice file."""
from pathlib import Path
import base64
from html import escape
import json
import re
import sys
from collections import defaultdict
import markdown
import pypdfium2 as pdfium
from weasyprint import HTML
from analysis import BASE,read

ROOT=BASE.parent
sys.path.insert(0,str(ROOT))
from publish import styles,paper

def build_pilot():
    cases=defaultdict(list)
    for row in read(BASE/'weekly_scores.csv'):
        cases[row['area'],int(row['block'])].append([int(row['lookback_days']),float(row['screen_A']),
                                                     float(row['review_B']),float(row['audit_C'])])
    bank=[dict(area=area,block=b,scores=sorted(scores,key=lambda s:(s[1],s[0])))
          for (area,b),scores in cases.items()]
    assert len(bank)==56 and all(len(r['scores'])==6 for r in bank)
    template=(BASE/'pilot.in').read_text(encoding='utf-8')
    assert template.count('__BANK__')==1
    (ROOT/'Pilot.html').write_text(template.replace('__BANK__',json.dumps(bank)),encoding='utf-8')

def art(path):
    raw=path.read_bytes()
    w,h=map(int,re.search(rb'width="(\d+)" height="(\d+)"',raw).groups())
    src='data:image/svg+xml;base64,'+base64.b64encode(raw).decode()
    doc=HTML(string=f'<style>@page{{size:{w}px {h}px;margin:0}}body{{margin:0}}img{{display:block}}</style><img src="{src}">')
    pdf=pdfium.PdfDocument(doc.write_pdf())
    assert len(pdf)==1
    pdf[0].render(scale=8/3).to_pil().save(path.with_suffix('.png'))
    return src

def make(stem,tags):
    parts=(ROOT/(stem+'.md')).read_text(encoding='utf-8').split('\n\n---\n\n')
    assert len(tags)==len(parts)
    brief=stem=='Proposal_brief'
    review=stem=='Proposal_review'
    role='Project brief' if brief else ('Proposal review' if review else 'Research plan')
    name=('The Discovery Backlog in the Age of ASI' if brief or review else 'Who pays to prove an idea?')+' | '+role
    html=[]
    for i,(s,tag) in enumerate(zip(parts,tags),1):
        page=markdown.markdown(s,extensions=['tables','toc','sane_lists'])
        for src in re.findall(r'src="([^"]+)"',page):
            page=page.replace('src="'+src+'"','src="'+art(ROOT/src)+'"')
        for link in re.findall('href="(.+?)"',page):
            if not link.startswith(('https://','#')):
                assert (ROOT/link.split('#')[0]).exists(),link
        page=re.sub(r'<a href="(?!https://)[^"]+">(.+?)</a>',r'\1',page)
        html.append(f'<section class="n{i}"><div class="kicker">{tag}</div>{page}</section>')
    base=styles.split('.s1 td')[0]+"""
    img{display:block;width:100%;height:auto}
    .n1 h1{font-size:2.77em}
    h2{font-size:2.0em}
    table{font-size:.902em}
    th,td{padding:.5em .6em}
    .n2 td:first-child{width:28%}
    .n4 td:first-child{width:17%}
    .n8 td:first-child,.n9 td:first-child,.n12 td:first-child,.n14 td:first-child{width:23%}
    .n13 td:first-child{width:32%}
    .n7 img{margin-bottom:.5em}
    ol{padding-left:1.5em}
    li{margin:.47em 0}
    .n1 blockquote{font-size:1.06em}
    """
    css=base+paper.replace(' /     10',' /     '+str(len(parts)).zfill(2)).replace('RESEARCH DESIGN',role.upper())
    if brief:
        css+="""
        .n1 h1{font-size:2.44em}
        h2{font-size:1.62em;margin:.72em 0 .4em}
        .kicker+h2{margin-top:0}
        .n1 td:first-child{width:16%;color:#08716c}
        .n1 tr:last-child td{background:#e8f5f1}
        .n2 td:first-child{width:34%}
        .n3 blockquote{margin-bottom:0}
        .n3 blockquote+p{display:none}
        .n3 li{margin:.37em 0}
        """
    if review:
        css+="""
        .n1 h1{font-size:2.38em}
        .n1 td:first-child{width:13%;color:#08716c;font-weight:700}
        .n1 td:nth-child(2){width:49%}
        .n1 tr:last-child td,.n3 tr:nth-child(2) td,.n4 tr:nth-child(2) td,.n7 tr:first-child td{background:#e8f5f1}
        .n2 td:first-child{width:23%}
        .n2 td:nth-child(2){width:39%}
        .n3 td:first-child{width:11%}
        .n3 td:nth-child(2),.n3 td:nth-child(4){width:29%}
        .n4 td:first-child{width:66%}
        .n5 td:first-child{width:34%}
        .n7 table{font-size:.89em}
        .n7 td:first-child{width:29%}
        .n7>p:last-child{display:none}
        th,td{padding:.44em .5em}
        h2{font-size:1.95em}
        h3{margin-top:.86em}
        """
    sizes=[11,10.7,10.7] if brief else [11.25,10.75,11,10.9,10.85,10.9,10.55,10.95,10.85,10.8,11.0,10.8,10.75,10.85]
    if review:
        sizes=[11,11,11,11,10.9,10.9,10.9]
    for iteration in range(12):
        adjustments=''.join(f'.n{i+1}{{font-size:{v:.2f}pt}}' for i,v in enumerate(sizes))
        contents=('<!doctype html><html lang="en"><head><meta charset="utf-8">'
              f'<title>{escape(name)}</title><style>{css}{adjustments}</style></head><body>'+
              ''.join(html)+'</body></html>')
        d=HTML(string=contents).render()
        ratios=[[] for _ in parts]
        for pg in d.pages:
            b=pg._page_box
            for el in b.descendants():
                if el.element_tag=='section' and type(el).__name__=='BlockBox':
                    ix=int(el.element.attrib['class'][1:])-1
                    ratios[ix].append(el.margin_height()/b.height)
        assert all(ratios)
        if len(d.pages)==len(parts) and max(sum(r) for r in ratios)<1.001:
            break
        for j,r in enumerate(ratios):
            if len(r)>1 or sum(r)>1:
                sizes[j]-=max(.15,min(.72,(sum(r)-.98)*5))
    print(stem,[(i+1,round(s,2),round(sum(r),2)) for i,(s,r) in enumerate(zip(sizes,ratios))])
    assert len(d.pages)==len(parts) and min(sizes)>9.1
    for pg in d.pages:
        assert all(link[0]!='external' or link[1].startswith('https://') for link in pg.links)
    path=ROOT/(stem+'.pdf')
    d.write_pdf(path)
    check=pdfium.PdfDocument(path)
    for i,p in enumerate(check):
        txt=p.get_textpage().get_text_bounded()
        assert len(txt)>1000 and chr(65533) not in txt and chr(9632) not in txt, i+1

def build_proposals():
    make('Proposal_brief',['Economics PhD proposal','Research design','Predictions and implications'])
    make('Proposal_review',['Research priorities','Company strategy','The annual game','Historical evidence','Research design','Appendix A     /     Portfolio model','Appendix B     /     Value capture'])

if __name__=='__main__':
    build_pilot()
    build_proposals()
    make('Research_plan',['The proposal','Literature and contribution','Access to equipment','Contract evidence',
        'Economic model','Experiment protocol','Public data pilot','Design risks','Analysis plan','Power and budget',
        'Field alternative','AI and growth','Interpretation','Execution'])

