"""Render a local, self-contained web edition and a paginated research note."""
import csv
import json
import re
from html import escape
from pathlib import Path
from urllib.parse import unquote

import markdown
from weasyprint import HTML

BASE = Path(__file__).resolve().parent
title = 'The discovery backlog | Ten economics papers on AI, invention and growth'
src = (BASE / 'README.md').read_text(encoding='utf-8')
sections = [markdown.markdown(s, extensions=['tables', 'toc']) for s in src.split('\n\n---\n\n')]
assert len(sections) == 16
ids = re.findall(r'<h[12] id="(.*?)"', ''.join(sections))
assert len(ids) == 16 and len(set(ids)) == 16
for href in re.findall(r'href="([^"]+)"', ''.join(sections)):
    if href.startswith('#'):
        assert href[1:] in ids, href
    elif not href.startswith(('https://', 'Discovery_backlog.')):
        assert (BASE / unquote(href.split('#')[0])).is_file(), href

def data(name):
    with (BASE / name).open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))

papers = data('ranking.csv')
timing = [r for r in data('timing.csv') if r['start_score'] == '220']
assert all(p['title'] in sections[0] and p['title'] in sections[int(p['rank'])+2+(int(p['rank'])>1)]
           for p in papers)
assert [int(n) for n in re.findall(r'<strong>(\d+)</strong>',sections[0])] == [
    *[int(p['points']) for p in papers],100]
labels = ['Research agenda', 'Field notes', 'Scenario analysis', 'Paper 01   /   Innovation',
          'Paper 01   /   Pilot', 'Paper 02   /   Measurement', 'Paper 03   /   Labor',
          'Paper 04   /   Energy', 'Paper 05   /   Forecasts', 'Paper 06   /   Productivity',
          'Paper 07   /   Growth', 'Paper 08   /   Organizations', 'Paper 09   /   Demand',
          'Paper 10   /   Licensing', 'Priority weights', 'Research plan']
style = """
*{box-sizing:border-box}
html{color:#172c43;font-family:'Segoe UI', sans-serif}
body,h1,h2,h3,p,blockquote{margin:0}
h1,h2{font-family:Georgia,serif;color:#0b2942;font-weight:normal;letter-spacing:-.026em;line-height:1.1}
h1{font-size:3.12em;margin-bottom:.23em}
h2{font-size:2.12em;margin-bottom:.48em}
h3{color:#096b68;font-size:1.16em;margin:1.15em 0 .4em;line-height:1.25}
p{margin-bottom:.75em}
strong{color:#0d2941;font-weight:700}
a{color:#006763;text-underline-offset:.15em;text-decoration-thickness:1px}
blockquote{background:#e9f5f0;border-left:3pt solid #008577;padding:.86em 1.02em;margin:.9em 0;line-height:1.42}
blockquote p{margin:0}
table{width:100%;border-collapse:collapse;margin:1em 0 1.1em;font-size:.91em;line-height:1.36;font-variant-numeric:tabular-nums}
tr{break-inside:avoid}
th{background:#113852;color:white;font-weight:600}
th,td{padding:.52em .75em;text-align:left;vertical-align:top}
td{border-bottom:1px solid #d1e1e6}
tr:nth-child(even) td{background:#f2f6f8}
.s1 tbody tr:last-child td,.s15 table:first-of-type tbody tr:last-child td{background:#d9eee8}
.s1 td:first-child{color:#137368;font-weight:bold}
.s1 td:nth-child(2){width:38%;font-weight:600}
.s1 td:nth-child(3){width:46%}
.s1 td:last-child{font-size:1.08em}
.s1 h1+p,.paper h2+p{color:#226761;font-weight:600}
.paper h2+p strong{color:#226761}
.kicker{text-transform:uppercase;font-weight:700;font-size:.75em;color:#09746a;letter-spacing:.15em;
border-top:2px solid #0a6a64;padding-top:.62em;margin-bottom:1.4em}
code{font-size:.95em}
"""
printcss = """
@page{size:letter;margin:.67in .74in .69in;
@top-left{content:'EVENT HORIZON FUND     /     ECONOMICS';font:700 8pt 'Segoe UI';color:#163850;letter-spacing:1.1pt}
@top-right{content:'28 DEC 2026';font:600 8pt 'Segoe UI';color:#456176;letter-spacing:.9pt}
@bottom-left{content:'THE DISCOVERY BACKLOG';font:600 8pt 'Segoe UI';color:#426174;letter-spacing:1.1pt}
@bottom-right{content:counter(page,decimal-leading-zero) '     /     16';font:700 8pt 'Segoe UI';color:#107367}}
section{break-before:page;line-height:1.43;font-size:10.5pt}
section:first-child{break-before:auto}
a{color:#006763;text-decoration:none;border-bottom:.45pt solid #71b6a9}
h3{bookmark-level:none}
table{font-size:.905em}
.s1 table,.s15 table{font-size:.89em}
.s1 th,.s1 td,.s15 th,.s15 td{padding:.41em .61em}
.s1 h1{font-size:3.15em}
.s2 table td:first-child{width:53%}
.s15 h3{margin-top:.75em}
"""
def wrap(i, body):
    paper = ' paper' if i in (3,*range(5,14)) else ''
    return f'<section class="s{i+1}{paper}"><div class="kicker">{labels[i]}</div>{body}</section>'

def doc(body, css, js=''):
    return ('<!doctype html><html lang="en"><head><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width, initial-scale=1">'
            f'<title>{escape(title)}</title><style>{style}{css}</style></head><body>'
            f'{body}{js}</body></html>')

def render_pdf():
    content = []
    for i, s in enumerate(sections):
        # Keep headings, internal navigation and external sources. Avoid absolute file URLs.
        if i == 0:
            s = s[:s.index('<p><a href="Discovery_backlog.pdf"')]
        s = re.sub(r'<a href="(?!https://|#)[^"]+">(.+?)</a>', r'\1', s)
        content.append(wrap(i,s))
    sizes = [10.65] * len(content)
    for trial in range(10):
        css = printcss + ''.join(f'.s{i+1}{{font-size:{size:.2f}pt}}' for i,size in enumerate(sizes))
        pdf = HTML(string=doc(''.join(content),css)).render()
        pages = [[] for _ in sizes]
        for page in pdf.pages:
            box = page._page_box
            for block in box.descendants():
                if block.element_tag == 'section' and type(block).__name__ == 'BlockBox':
                    i = int(block.element.attrib['class'].split()[0][1:])-1
                    pages[i].append(block.margin_height()/box.height)
        assert all(pages)
        if len(pdf.pages)==len(content) and max(sum(x) for x in pages)<1.001:
            break
        for i, frac in enumerate(pages):
            if len(frac)>1 or sum(frac)>1:
                sizes[i] -= max(.15, min(.65,(sum(frac)-.99)*4.6))
    assert len(pdf.pages) == len(content) and min(sizes)>8.65, sizes
    for page in pdf.pages:
        assert all(link[0]!='external' or link[1].startswith('https://') for link in page.links)
    print('PDF page number, pt, occupancy, links')
    for i,p in enumerate(pdf.pages):
        print(i+1,round(sizes[i],2),round(sum(pages[i]),2),len(p.links))
    pdf.write_pdf(BASE / 'Discovery_backlog.pdf')


webcss = """
body{background:#f2f5f6;font:17px/1.6 'Segoe UI',sans-serif}
nav{display:flex;position:sticky;top:0;background:#102e45;padding:.8rem max(.8rem,calc((100vw - 810px)/2));z-index:2;gap:1.2rem;font-size:.88em;align-items:center}
nav a{color:#fff;text-decoration:none;white-space:nowrap}
nav b{margin-right:auto;color:#9de5ce;letter-spacing:.1em;font-size:.8em}
nav a:hover{text-decoration:underline}
main{max-width:950px;margin:auto}
section{background:white;padding:clamp(1.1rem,5vw,4.1rem);margin:1.4rem auto;box-shadow:0 .25rem 1.25rem #16354f0b;border-radius:6px}
h2,h1,aside{scroll-margin-top:5rem}
table{min-width:575px} .tablebox{overflow:auto}
aside{background:#eff8f6;padding:1.35em;border:1px solid #cce0dd;border-radius:8px;margin-top:1.6em;font-size:.93em}
aside h3{margin-top:0;color:#0c3744}
button{background:white;color:#155357;border:1px solid #a8c7c3;font:600 .87em 'Segoe UI',sans-serif;padding:.52em .82em;border-radius:5px;cursor:pointer}
button:hover,button:focus{background:#d9eee8}
.buttons{display:flex;flex-wrap:wrap;gap:.42em;margin:1em 0}
.inputs{display:grid;grid-template-columns:repeat(auto-fit,minmax(175px,1fr));gap:1.2em;margin:.9em 0}
label{display:block;font-size:.9em;font-weight:600}output{float:right;color:#00665c;font-variant-numeric:tabular-nums}
input[type=range]{width:100%;margin:1em 0 .2em;accent-color:#027569}
.results{background:white;border-radius:6px;padding:1em;margin-top:.7em;font-variant-numeric:tabular-nums}
.results strong{font:normal 1.8em Georgia,serif;display:block}
.results p{margin:0}
.metric{display:grid;grid-template-columns:1fr 1fr;gap:.8em;margin-bottom:1em;font-size:.9em}
.ranked{display:grid;grid-template-columns:minmax(12em,2fr) 1fr 3em;align-items:center;gap:.6em;font-size:.92em;padding:.35em 0}
.ranked b{text-align:right;color:#11364e}
.track{display:flex;height:.7em;background:#e9f0f3;border-radius:4px;overflow:hidden}
.track i{display:block} .track i:nth-child(1),.c1{background:#117f76}
.track i:nth-child(2),.c2{background:#193f63}
.track i:nth-child(3),.c3{background:#d99b45}
.key{font-size:.85em}.key span{display:inline-block;width:.9em;height:.9em;border-radius:2px;margin:0 .3em 0 .6em}
.key span:first-child{margin-left:0}
small{display:block;margin-top:1em;line-height:1.4;color:#49616b}
figcaption{font-size:.87em;margin-top:.4em}
figure{margin:.85em 0 .3em}svg{width:100%;max-height:220px}
@media(max-width:700px){
 body{font-size:16px}section{margin:.5em 0}
 h1{font-size:2.25em}h2{font-size:1.7em}nav{gap:.8rem;font-size:.83em;justify-content:space-between}nav b{display:none}
 .ranked{grid-template-columns:1fr 3em;gap:.2em}.track{grid-row:2;grid-column:1/3}
 .metric{display:block}.metric div+div{margin-top:.85em}aside{padding:1em}.results{padding:.8em}
}
@media print{body{font-size:11pt;background:white}nav,aside{display:none}section{break-before:page;box-shadow:none;padding:0}}
"""
def sliders(items):
    return ''.join(f'<label>{label}<output id="{key}Out" for="{key}"></output>'
                   f'<input type="range" id="{key}" min="{lo}" max="{hi}" step="{step}" value="{value}"></label>'
                   for key,label,lo,hi,step,value in items)

def render_web():
    weights = sliders([('reach','Citation reach',0,100,1,45),('job','Hiring signal',0,100,1,35),
                       ('ready','Feasibility',0,100,1,20)])
    flow = sliders([('delay','Expansion delay (months)',0,120,.1,11.3),
                    ('inflow','Projects per year',0,1000,25,500),
                    ('early','Initial tests per year',0,1000,25,100),
                    ('late','Later tests per year',0,1500,25,600)])
    chooser = f"""
<aside id="chooser"><h3>Change the hiring and citation priorities</h3>
<p>Choose a starting point or set your own relative weights. The bars show how each paper earns its points. The original ranking above stays fixed.</p>
<div class="buttons"><button data-w="45,35,20">Balanced</button><button data-w="75,15,10">Citations</button>
<button data-w="20,65,15">Hiring</button><button data-w="15,15,70">Fast start</button></div>
<div class="inputs">{weights}</div>
<div class="key"><span class="c1"></span>Reach <span class="c2"></span>Hiring <span class="c3"></span>Feasibility</div>
<div class="results" id="order" aria-live="polite"></div>
<small>Weights are rescaled to 100. Each paper retains its share within each category. Scores are rounded for display. Ties follow the original order.</small></aside>
"""
    delays = ''.join(f"""<button data-months="{r['median_months']}">{r['family'].capitalize()} · {float(r['median_months']):.1f} mo</button>""" for r in timing)
    backlog = f"""
<aside id="queue"><h3>What happens when testing catches up?</h3>
<p>Try a median 220–300 interval or assume a fixed construction delay. Arrivals continue at the same rate. Each project needs one test and none expires.</p>
<div class="buttons">{delays}<button data-months="60">Five years</button><button id="restore">Reset all</button></div>
<div class="inputs">{flow}</div>
<div class="results" aria-live="polite">
<div class="metric"><div>Waiting when capacity changes<strong id="stock"></strong></div>
<div>Time to clear after expansion<strong id="drain"></strong></div></div>
<p id="verdict"></p>
<figure><svg id="curve" viewBox="0 0 560 165" role="img" aria-label="Projects waiting over time"></svg>
<figcaption>Projects waiting from the start of the surge through ten years after capacity changes. The vertical line marks the change.</figcaption></figure>
</div><small>Continuous flows, starting empty. The presets use unrounded median intervals from timing.csv, displayed to one decimal place. These are conditional scenarios.</small></aside>
"""
    body = ('<nav><b>EVENT HORIZON FUND</b><a href="#'+ids[0]+'">Top ten</a>'
            '<a href="#queue">Backlog</a><a href="#chooser">Rerank</a>'
            '<a href="#'+ids[-1]+'">Plan</a><a href="Discovery_backlog.pdf">PDF</a></nav><main>')
    for i, s in enumerate(sections):
        s = s.replace('<table>','<div class="tablebox"><table>').replace('</table>', '</table></div>')
        if i==0:
            s = s.replace('<a href="Discovery_backlog.html">Offline reader and calculators</a>',
                          '<a href="#queue">Try a scenario</a> · <a href="#chooser">Change weights</a>')
        if i==2:
            s += backlog
        if i==14:
            s += chooser
        body += wrap(i,s)
    body += '</main>'
    info = [[p['title'], ids[n+2+(n>1)], *[int(p[k]) for k in
             ('citation_reach','job_market_signal','feasibility')]] for n,p in enumerate(papers,1)]
    script = '<script>const papers=' + json.dumps(info) + ', defaultMonths='+ next(
        r['median_months'] for r in timing if r['family']=='pooled') + ';\n' + js + '</script>'
    (BASE / 'Discovery_backlog.html').write_text(doc(body,webcss,script),encoding='utf-8')


js = r"""
const element=id=>document.getElementById(id);
const keys=['reach','job','ready'], flows=['delay','inflow','early','late'];
function calculate(w) {
  const sum=w.reduce((a,b)=>a+b);
  if(!sum) return [];
  return papers.map(([title,id,...p],i)=>{
    const parts=p.map((v,j)=>100*w[j]/sum*v/[45,35,20][j]);
    return {title,id,i,parts,score:parts.reduce((a,b)=>a+b)};
  }).sort((a,b)=>Math.abs(b.score-a.score)<1e-9?a.i-b.i:b.score-a.score);
}
function rerank(){
  const w=keys.map(k=>+element(k).value);
  keys.forEach((k,i)=>element(k+'Out').textContent=w[i]);
  const rows=calculate(w);
  element('order').innerHTML=rows.length ? rows.map((r,i)=>
    '<div class="ranked"><a href="#'+r.id+'">'+(i+1)+'. '+r.title+'</a><div class="track">'+
    r.parts.map(v=>'<i style="width:'+v/rows[0].score*100+'%"></i>').join('')+
    '</div><b>'+r.score.toFixed(1)+'</b></div>').join(''):'Give at least one priority a positive weight.';
}
function assign(names,values){names.forEach((k,i)=>element(k).value=values[i])}
keys.forEach(k=>element(k).oninput=rerank);
document.querySelectorAll('[data-w]').forEach(b=>b.onclick=()=>{assign(keys,b.dataset.w.split(','));rerank()});
rerank();
function simulate(months,inflow,early,late){
  const years=months/12,stock=Math.max(0,inflow-early)*years,net=late-inflow;
  const drain=stock===0?0:net>0?stock/net:Infinity;
  return {years,stock,net,drain,end:Math.max(0,stock-10*net)};
}
let preset=defaultMonths;
const fmt=n=>n.toLocaleString('en-US',{maximumFractionDigits:1});
function update(){
  const values=flows.map(k=>+element(k).value);
  if(preset!==null)values[0]=preset;
  flows.forEach((k,i)=>element(k+'Out').textContent=fmt(values[i]));
  const {years,stock,net,drain,end}=simulate(...values);
  element('stock').textContent=fmt(stock);
  element('drain').textContent=!stock?'No initial queue':isFinite(drain)?drain.toFixed(2)+' years':'Never';
  element('verdict').textContent=net<0?'The queue grows by '+fmt(-net)+' projects per year after the change.':
    net===0?'Capacity covers new arrivals exactly. Any existing queue stays in place.':
    'There are '+fmt(net)+' slots per year left to work through waiting projects.';
  const peak=Math.max(1,stock,end),x=t=>50+t*493/(years+10),y=q=>125-q*108/peak;
  const path='M50,125 L'+x(years)+','+y(stock)+' L'+x(years+Math.min(10,stock?drain:10))+','+y(end)+' L543,'+y(end);
  element('curve').innerHTML='<path d="M50 17H543 M50 125H543" stroke="#c4d6da"/>'+
    '<path d="'+path+' V125 H50 Z" fill="#daf1e9"/><path d="'+path+'" fill="none" stroke="#08796d" stroke-width="3"/>'+
    '<path d="M'+x(years)+' 8V125" stroke="#b77118" stroke-width="2" stroke-dasharray="5 4"/>'+
    '<g font-size="13" fill="#163850"><text x="46" y="22" text-anchor="end">'+fmt(peak)+'</text>'+
    '<text x="46" y="129" text-anchor="end">0</text><text x="50" y="148">Start</text>'+
    '<text x="543" y="148" text-anchor="end">Year '+fmt(years+10)+'</text></g>';
}
flows.forEach(k=>element(k).oninput=()=>{if(k==='delay')preset=null;update()});
document.querySelectorAll('[data-months]').forEach(b=>b.onclick=()=>{preset=+b.dataset.months;
  element('delay').value=preset.toFixed(1);update()});
element('restore').onclick=()=>{preset=defaultMonths;assign(flows,[preset.toFixed(1),500,100,600]);update()};
update();
"""

if __name__ == '__main__':
    render_web()
    render_pdf()
