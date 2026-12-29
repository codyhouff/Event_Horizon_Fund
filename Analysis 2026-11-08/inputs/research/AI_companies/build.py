"""Regenerate the research package with Python, Markdown and WeasyPrint. No network."""
import csv
import json
import re
from html import escape
from pathlib import Path
from urllib.parse import unquote, urlsplit

import markdown
from weasyprint import HTML

BASE=Path(__file__).resolve().parent
DATA=BASE/'data'
FIG=BASE/'figures'
D=json.loads((DATA/'inputs.json').read_text(encoding='utf-8'))
FIG.mkdir(exist_ok=True)
T=D['tasks']
E=D['expenses']
A='#096b64'
O='#305f9b'
N='#17364c'
C='#bc5029'
M='#5e7182'


def save(name, fields, rows):
    with (DATA/(name+'.csv')).open('w',encoding='utf-8-sig',newline='') as f:
        wr=csv.writer(f,lineterminator='\n')
        wr.writerow(fields.split())
        for row in rows:
            assert len(row)==len(fields.split()), name
            wr.writerow([round(x,5) if isinstance(x,float) else x for x in row])


def shares(x):
    result=[100*v/sum(x) for v in x]
    assert abs(sum(result)-100)<1e-7 and min(result)>=0
    return result


def group(x):
    pos=0
    g=[]
    for n in T['counts']:
        g.append(sum(x[pos:pos+n]))
        pos+=n
    assert pos==len(x)==18
    return g


def scenario(row):
    name,tasks,work,eff,util,share,price=row
    capacity=tasks*work/eff/util
    return row+[capacity,capacity*share*price,eff*util/(work*share*price)]


def exports():
    save('sources','source description link',[[k,v['label'],v['url']] for k,v in D['sources'].items()])
    save('signals','lab period_2026 metric value unit scope source',D['selected_signals'])
    q=[]
    for i,period in enumerate(E['quarter']):
        lines=[E[x][i] for x in ('compute','personnel','commercial','administration','settlement')]
        tot=E['total'][i]
        rev=E['revenue'][i]
        assert sum(lines)==tot
        q.append([period,rev,*lines,tot,rev-tot,100*lines[0]/tot,100*lines[0]/rev,'A1'])
    assert sum(E['total'][-3:])==sum(D['functional']['2026 9M'])==34502
    assert sum(E['compute'][-3:])==18808 and sum(E['revenue'][-3:])==33242
    save('anthropic_quarters','quarter revenue_m compute_infra_m personnel_m sales_marketing_partners_m other_admin_m settlement_m total_cost_m operating_income_m compute_of_cost_pct compute_of_revenue_pct source',q)
    fnames=['Cost of revenue','R&D','Sales and marketing','Settlement','G&A']
    save('anthropic_functions','period function expense_usd_m share_pct source',
         ([period,f,v,s,'A1'] for period,vs in D['functional'].items() for f,v,s in zip(fnames,vs,shares(vs))))
    save('openai_compute','year_basis development_bn inference_bn sum_bn development_pct inference_pct source',
         ([period,*v,sum(v),*shares(v),'E1' if period[:4]<'2026' else 'F1'] for period,v in D['o_compute'].items()))
    rows=[]
    for k,name,unit,src in [('a_time','Anthropic','approx chart pixels','A2'),('o_time','OpenAI','relative chart units','O1')]:
        m=D[k]
        for date,values in list(m.items())[1:]:
            for area,v,p in zip(m['areas'],values,shares(values)):
                rows.append([name,date,area,unit,v,p,src])
    save('human_time','lab chart_period_2026 category chart_unit value normalized_pct source',rows)
    rows=[]
    groups=[]
    cats=[x for x,n in zip(T['areas'],T['counts']) for _ in range(n)]
    for k,src in [('output_tokens','O2'),('tasks_per_day','O1')]:
        for date,v in T[k].items():
            for cat,label,x,p in zip(cats,T['labels'],v,shares(v)):
                rows.append([date,k,cat,label,x,p,src])
            g=group(v)
            for cat,x,p in zip(T['areas'],g,shares(g)):
                groups.append([date,k,cat,x,p,src])
    columns='date chart_series group {}per_researcher_day share_pct source'
    save('openai_tasks',columns.format('activity '),rows)
    save('openai_groups',columns.format(''),groups)
    save('automation','category anthropic_al4plus_oct_pct openai_success_aug01_nov24_pct sources',
         ([c,a,o,'A2 / O1'] for c,a,o in zip(T['areas'],T['al4'],T['success'])))
    save('duration','human_time success_no_intervention_pct task_share_pct source',([k,*v,'O1'] for k,v in D['duration'].items()))
    save('agent_usage','date median_api_usd p90_api_usd median_blended_token_series p90_blended_token_series source',
         (x+['O1'] for x in D['agent_usage']))
    save('runtime','team jun30 sep30 oct18 nov24 sep_usage_to_nonequity_pay nov_usage_to_nonequity_pay source',
         ([name]+[r[i] for r in D['days'].values()]+[r[i] for r in D['pay_multiple'].values()]+['O1']
          for i,name in enumerate(D['teams'])))
    save('scenarios','scenario accepted_tasks work_per_task efficiency utilization share_retained price_retained capacity supplier_value break_even_tasks',map(scenario,D['scenarios']))


def panels(file,title,subtitle,items,axis=100,dy=34):
    height=97+dy*max(len(rows) for _,_,rows in items)
    parts=[f'<svg xmlns="http://www.w3.org/2000/svg" width="970" height="{height}" viewBox="0 0 970 {height}" role="img"><title>{escape(title)}</title><desc>{escape(subtitle)}</desc>',
           f'<rect width="970" height="{height}" rx="12" fill="#f3f7f7"/><g font-family="Segoe UI,Arial,sans-serif">']
    def txt(x,y,label,size=16,color=N,bold=400,anchor='start'):
        parts.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" font-weight="{bold}" text-anchor="{anchor}">{escape(label)}</text>')
    txt(21,28,title,21,N,700)
    txt(21,51,subtitle,15,M)
    for j,(header,color,rows) in enumerate(items):
        left=22+j*477
        txt(left,80,header,18,color,700)
        for i,(label,pct) in enumerate(rows):
            y=103+i*dy
            txt(left,y,label,16,N)
            for w,fill in [(195,'#dde7e9'),(195*pct/axis,color)]:
                parts.append(f'<rect x="{left+185}" y="{y-12}" width="{w:.2f}" height="13" rx="3" fill="{fill}"/>')
            txt(left+445,y,f'{pct:.1f}%',16,color,700,'end')
    parts.append('</g></svg>')
    (FIG/(file+'.svg')).write_text(''.join(parts),encoding='utf-8')


def plots():
    def paired(labels,values):
        return list(zip(labels,values))
    panels('budget','Two views of the same $34.502 billion','Anthropic  /  January–September 2026   ·   Each column totals 100% before rounding. Do not add across columns.',[
        ('By cost type',A,paired(['Compute & infra','Commercial','Other / admin','People'],shares([18808,5529,5302,4863]))),
        ('By purpose',O,paired(['R&D','Sales & marketing','Cost of revenue','G&A'],shares([19240,6619,4812,3831])))],60,28)
    periods=list(D['o_compute'])
    mix=list(map(shares,D['o_compute'].values()))
    panels('compute','Plans for development outpace plans for serving users','OpenAI  /  Percentage of each annual compute estimate   ·   Only 2025 is a retrospective estimate.',[
        ('Development / training',O,paired(periods,[v[0] for v in mix])),
        ('Serving users',C,paired(periods,[v[1] for v in mix]))],100,26)
    at=D['a_time']
    ot=D['o_time']
    panels('time','Where human effort went in the two research samples','Two different denominators  /  Read each panel separately. Anthropic values are approximate chart readings.',[
        ('Anthropic  ·  Sep–Oct, eight areas',A,paired(['Core training','Research tools','Training infra','Safety research','Agent monitoring','Misuse safeguards','Security','Preparedness'],shares(at['Sep–Oct']))),
        ('OpenAI  ·  Sep, research weeks',O,paired(ot['areas'][:1]+['Scale / infra','Safety & alignment','Pretraining','Other'],shares(ot['Sep 21'])))],32,29)
    panels('tasks','Which work consumes the most agent output?','OpenAI  /  Different dates and units. High-frequency questions can be shorter than individual coding tasks.',[
        ('Aug 15  ·  Output token mix',O,paired(T['areas'],shares(group(T['output_tokens']['2026-08-15'])))),
        ('Nov 24  ·  Task count mix',C,paired(T['areas'],shares(group(T['tasks_per_day']['2026-11-24']))))],55,31)
    panels('agency','Leading work and completing a delegated task are different tests','Anthropic  /  October 2026   ·   OpenAI  /  August 1–November 24, revised estimates   ·   Separate samples.',[
        ('Anthropic  ·  Agent leads or does more',A,paired(T['areas'],T['al4'])),
        ('OpenAI  ·  Success without intervention',O,paired(T['areas'],T['success']))],100,29)

CSS="""
@page{size:Letter;margin:.64in .66in .65in;
@top-left {content:'EVENT HORIZON FUND    /    RESEARCH';color:#096b64;font:bold 8pt 'Segoe UI';letter-spacing:1.5px}
@top-right {content:'28 DEC 2026';color:#526879;font:bold 8pt 'Segoe UI';letter-spacing:1px}
@bottom-left {content:'INSIDE ANTHROPIC AND OPENAI    /    LAB OPERATIONS';font:bold 7.4pt 'Segoe UI';color:#55707c;letter-spacing:1px}
@bottom-right {content:counter(page) '    /    ' counter(pages);font:bold 8pt 'Segoe UI';color:#096b64}}
*{box-sizing:border-box}
body{margin:0;font:10.35pt/1.37 'Segoe UI',sans-serif;color:#223b4d}
article{break-before:page;border-top:2.8pt solid #08746a}
article:first-of-type{break-before:auto}
h1,h2,h3{margin:0;color:#14384d;line-height:1.13}
h1{font: bold 27pt/1.2 'Segoe UI';letter-spacing:-.7pt;margin:14pt 0 5pt}
h2{font-size:21.2pt;letter-spacing:-.55pt;margin:11pt 0 12pt}
h3{font-size:13pt;margin:12pt 0 6pt;color:#00675f}
p,ol{margin:0 0 8pt}
ol{padding-left:15pt}
li{padding-left:3pt;margin:0 0 7pt}
strong{color:#16364b}
a{color:#00616b;text-underline-offset:1.6pt}
img{width:100%;height:auto}
blockquote{margin:12pt 0 13pt;padding:11pt 14pt;background:#e6f3ed;border-left:3pt solid #0d7366;color:#174846;font-size:12pt}
blockquote p{margin:0}
table{border-collapse:collapse;width:100%;margin:6pt 0 10pt;font-size:9.5pt;line-height:1.26;font-variant-numeric:tabular-nums}
th,td{text-align:left;padding:4.6pt 5pt;vertical-align:top;border-bottom:.45pt solid #d5e0e4}
th{background:#17384e;color:#fff;font-weight:600;vertical-align:middle}
tr:nth-child(even) td{background:#f1f6f6}
td:first-child{color:#164159;font-weight:600;width:23%}
#p1 td:first-child{width:19%}
#p2 td:first-child{width:28%}
#p3 td:first-child,#p5 td:first-child,#p7 td:first-child,#p13 td:first-child{width:37%}
#p6 td:first-child{width:25%}
#p8 td:first-child,#p10 td:first-child{width:17%}
#p9 td:first-child{width:45%}
#p11 td:first-child{width:9%}
#p12 td:first-child{width:21%}
#p2,#p3,#p6,#p12,#p13{font-size:10pt;line-height:1.32}
#p13 tr:nth-child(5) td,#p13 tr:nth-child(8) td{color:#07594f;background:#dcefe8;font-weight:bold}
"""


PROJECT_CSS="""
@page{@bottom-left{content:'AI COMPANIES    /    AGENT PROJECTS'}}
#p1{font-size:10pt;line-height:1.33}
#p1 td:first-child{width:35%}
#p1 td:nth-child(2),#p1 td:nth-child(3){width:18%}
#p2 td:first-child,#p3 td:first-child{width:20%}
#p2 td:nth-child(2),#p3 td:nth-child(2){width:39%}
#p2 table,#p3 table{font-size:9.3pt}
#p2{border-color:#305f9b}
#p2 small,#p3 small{color:#586d7a;font-size:8.1pt;font-weight:400}
#p2 td a{color:#305f9b}
#p4 td:first-child{width:36%}
tr{break-inside:avoid}
"""


def projects():
    md=(BASE/'Agent_projects.md').read_text(encoding='utf-8')
    links={v['url'] for v in D['sources'].values()}
    assert set(re.findall(r'\]\((https://[^)]+)\)',md)) <= links
    rows=[]
    # Each lab's table in the brief is also the source of its spreadsheet rows.
    for lab in ('OpenAI','Anthropic'):
        section=md.split('## '+lab+' · ',1)[1].split('\n## ',1)[0]
        cases=re.findall(r'^\| \[([^\]]+)\]\((https://[^)]+)\)<br><small>([^<]+)</small> \| ([^|]+) \| ([^|]+) \|$',section,re.M)
        assert len(cases)==section.count('<small>')==8,lab
        rows.extend([lab,name,area,work,result,url] for name,url,area,work,result in cases)
    save('agent_projects','lab project category assignment result_and_limits source_url',rows)


def report(source,output,pages,extra_css=''):
    md=(BASE/source).read_text(encoding='utf-8')
    parts=re.split(r'(?m)(?=^## )',md)
    articles=[]
    for i,section in enumerate(parts,1):
        if i==1:
            section=re.sub(r'\[Illustrated report\].*','**Offline** · Lab_explorer.html    /    data/README.md    /    data/sources.csv',section)
            section=re.sub(r'\[Four-page brief\].*','**Companion to Inside Anthropic and OpenAI** · data/agent_projects.csv',section)
        section=re.sub(r'(?<!!)\[([^\]]+)\]\((?!https?://)([^)]+)\)',
                       lambda m: m[2] if m[2].startswith('data/') else m[1],section)
        content=markdown.markdown(section,extensions=['tables','sane_lists'])
        articles.append(f'<article id="p{i}">{content}</article>')
    title=escape(md.splitlines()[0].lstrip('# '))
    html=f'<html lang="en"><meta charset="utf-8"><title>{title} | Event Horizon Fund</title>'
    doc=HTML(string=html+'<style>'+CSS+extra_css+'</style><body>'+''.join(articles)+'</body></html>',base_url=BASE.as_uri()+'/').render()
    print('Page starts', [list(x.anchors) for x in doc.pages])
    assert len(doc.pages)==len(parts)==pages, 'check chapter overflow'
    doc.write_pdf(BASE/output)


def run():
    exports()
    plots()
    projects()
    report('README.md','Inside_the_labs.pdf',13)
    report('Agent_projects.md','Agent_projects.pdf',4,PROJECT_CSS)
    template=(BASE/'explorer.in').read_text(encoding='utf-8')
    assert template.count('/*DATA*/null')==1
    html=template.replace('/*DATA*/null',json.dumps(D,ensure_ascii=False).replace('<',r'\u003c'))
    (BASE/'Lab_explorer.html').write_text(html,encoding='utf-8')
    for f in (BASE/'README.md',BASE/'Agent_projects.md',DATA/'README.md',BASE/'Lab_explorer.html'):
        body=f.read_text(encoding='utf-8')
        pattern=r'href="([^"]+)"' if f.suffix=='.html' else r'\]\(([^)]+)\)'
        for link in re.findall(pattern,body):
            if link.startswith(('https:','#',"'")):
                continue
            assert (f.parent/unquote(urlsplit(link).path)).is_file(),link
    print('Data, figures, local links and page count checked.')


if __name__=='__main__':
    run()
