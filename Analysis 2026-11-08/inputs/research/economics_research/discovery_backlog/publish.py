"""Generate PDF, offline HTML and PNG copies of the original SVG figures."""
from pathlib import Path
import re
import base64
import markdown
import pypdfium2 as pdfium
from weasyprint import HTML

BASE = Path(__file__).resolve().parent
STEM = 'Who_pays_to_prove_an_idea'
TITLE = 'Who pays to prove an idea? | The discovery backlog and the market for validation'
parts = [markdown.markdown(p,extensions=['tables','toc']) for p in
         (BASE / 'README.md').read_text(encoding='utf-8').split('\n\n---\n\n')]
tags = ['The research question','Company strategy','Main prediction','The game','Economic mechanism',
        'Rival labs','The 20-year exercise','Observed data','Research design','Contribution and evidence']
assert len(tags)==len(parts)
ids = [re.search(r'<h[12] id="([^"]+)"',p)[1] for p in parts]
styles = """
*{box-sizing:border-box}
body{font-family:"Segoe UI",sans-serif;color:#17334b;margin:0}
section{line-height:1.45}
h1,h2{font:normal 2.13em/1.11 Georgia,serif;color:#112d47;margin:0 0 .44em;letter-spacing:-.026em}
h1{font-size:2.95em;margin-bottom:.25em}
h3{font-size:1.18em;color:#006f68;margin:1.03em 0 .38em;line-height:1.25}
.kicker{font-size:.78em;font-weight:700;letter-spacing:.14em;color:#007267;text-transform:uppercase;
  border-top:2.5px solid #138479;margin:0 0 1.36em;padding-top:.62em}
p{margin:0 0 .78em}
strong{color:#0f2e47}
h1+p,h1+p strong{color:#067267}
a{color:#006d67;text-decoration:underline;text-decoration-thickness:1px;text-underline-offset:.13em}
blockquote{margin:1em 0;padding:.95em 1.05em;background:#e8f5f1;border-left:3pt solid #05877d}
blockquote p{margin:0}
table{border-collapse:collapse;font-size:.92em;width:100%;line-height:1.36;margin:.9em 0 1.05em;font-variant-numeric:tabular-nums}
td,th{padding:.53em .64em;text-align:left;vertical-align:top}
th{background:#163750;color:white;font-weight:600}
td{border-bottom:1px solid #d9e2e6}
tr:nth-child(even){background:#f1f6f8}
.s1 td:first-child{width:35%;font-weight:600}
.s2 td:first-child{width:27%}
.s2 td:nth-child(2){width:39%}
.s5 td{width:33%}
.s6 td,.s6 th{padding:.35em .6em}
.s6 tr:nth-child(7) td{background:#e0f2eb}
.s7 td:first-child{width:26%}
.s7 tr:first-child td{background:#e0f2eb;font-weight:600}
.s7 table{font-size:.87em}
.s9 td:first-child{width:24%}
img{display:block;width:100%;height:auto}
code{font-size:.94em}
ul{padding-left:1.3em;margin:.5em 0 .85em}
li{margin:.45em 0}
"""
paper = """
@page{size:letter;margin:.66in .72in .67in;
 @top-left{content:'EVENT HORIZON FUND     /     ECONOMICS';font:700 8pt 'Segoe UI';color:#12304b;letter-spacing:1.05pt}
 @top-right{content:'28 DEC 2026';font:600 8pt 'Segoe UI';color:#496177;letter-spacing:1pt}
 @bottom-left{content:'THE DISCOVERY BACKLOG     /     RESEARCH DESIGN';font:600 8pt 'Segoe UI';color:#426174;letter-spacing:.91pt}
 @bottom-right{content:counter(page,decimal-leading-zero) '     /     10';font:700 8pt 'Segoe UI';color:#00776e}}
section{break-before:page}
section:first-child{break-before:auto}
h3{bookmark-level:none}
a{text-decoration:none;border-bottom:.5pt solid #7fbab5}
"""
web = """
body{background:#eff4f6;font-size:17px}
nav{background:#112d47;position:sticky;top:0;display:flex;gap:1.5em;z-index:3;justify-content:center;
    font-weight:600;font-size:15px;padding:.85em 1em;flex-wrap:wrap}
nav a{color:white;text-decoration:none}
nav a:hover{text-decoration:underline}
nav span{color:#88decc;font-weight:bold}
section{max-width:930px;margin:1.5em auto;background:white;padding:clamp(1.25em,5.5vw,3.6em);line-height:1.63;
    box-shadow:0 5px 20px #0f2d470a;border-radius:8px}
h1,h2,aside{scroll-margin-top:6rem}.table{overflow:auto}
table{min-width:540px}.s7 table{min-width:680px}
aside{padding:1.45em;background:#eef8f4;border-radius:7px;border:1px solid #d3e9df;margin:1.4em 0 0}
aside h3{margin:0 0 .5em}
.controls,.results{display:grid;grid-template-columns:1fr 1fr;gap:1.1em;font-size:.93em}
label{font-weight:600}output{color:#006e66;float:right}
input{display:block;margin:1em 0 .3em;width:100%;accent-color:#00776e}
button{background:#fff;color:#116357;font:600 .87em 'Segoe UI';padding:.5em .9em;cursor:pointer;border:1px solid #abcac0;
       border-radius:5px;margin:.3em .4em .5em 0}
button:hover{background:#dbede6}
.results{margin:1em 0 .6em;grid-template-columns:1.25fr .9fr .9fr;gap:.8em}
.results div{padding:1em;background:#fff;border-radius:5px;font-size:.91em}
.results b{display:block;margin-top:.25em;font-size:1.35em;color:#113b55;font-weight:600}
small{display:block;color:#40596c}
@media(max-width:650px){
 nav{font-size:13px;gap:1em}nav span{display:none}
 body{font-size:16px}section{margin:.55em auto}h1{font-size:2.25em}h2{font-size:1.8em}
 .results,.controls{grid-template-columns:1fr}.results div{padding:.7em}
 aside{padding:1em}.chart{overflow:auto}.chart img{min-width:650px}
}
@media print{body{background:white;font-size:11pt}section{box-shadow:none;margin:0;padding:0;break-before:page}nav,aside{display:none}}
"""

def to_png(filename):
    blob=(BASE/(filename+'.svg')).read_bytes()
    w,h=map(int,re.search(rb'width="(\d+)" height="(\d+)"',blob).groups())
    data='data:image/svg+xml;base64,'+base64.b64encode(blob).decode()
    page=HTML(string=f'<style>@page{{size:{w}px {h}px;margin:0}}body{{margin:0}}img{{display:block}}</style><img src="{data}">')
    pdf = pdfium.PdfDocument(page.write_pdf())
    assert len(pdf)==1
    pdf[0].render(scale=8/3).to_pil().save(BASE/(filename+'.png'))
    return data

def document(content,css,script=''):
    return ('<!doctype html><html lang="en"><head><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width, initial-scale=1">'
            f'<title>{TITLE}</title><style>{styles}{css}</style></head><body>{content}{script}</body></html>')

def make():
    graphics={name:to_png(name) for name in ('who_pays','equipment_time')}
    digital,printable=[],[]
    for i,s in enumerate(parts):
        for name,uri in graphics.items():
            s=s.replace('src="'+name+'.svg"', f'src="{uri}"')
        for link in re.findall('href="(.+?)"',s):
            if link.startswith(('https://',STEM)):
                continue
            assert (BASE / link.split('#')[0]).exists(),link
        printed = s.split('<p><a href="Who_pays_to_prove_an_idea.pdf">')[0]
        printed = re.sub(r'<a href="(?!https://)[^"]+">(.+?)</a>',r'\1',printed)
        online=s.replace('<table>','<div class="table"><table>').replace('</table>','</table></div>')
        online=online.replace(STEM+'.html','#calculator')
        for name in graphics:
            online=re.sub(r'<p>(<img [^>]*?src="'+re.escape(graphics[name])+r'"[^>]*?>)</p>',
                          r'<div class="chart"><a href="'+name+r'.png">\1</a></div>',online)
        if i==2:
            online+=calculator
        head=f'<section class="s{i+1}"><div class="kicker">{tags[i]}</div>'
        printable.append(head+printed+'</section>')
        digital.append(head+online+'</section>')
    nav=('<nav><span>EVENT HORIZON FUND</span>'+''.join(f'<a href="#{target}">{caption}</a>'
          for target,caption in [(ids[0],'Thesis'),(ids[2],'Figure 1'),('calculator','Model'),
                                 (ids[5],'Rivals'),(ids[6],'20 years'),(ids[7],'Data')])+f'<a href="{STEM}.pdf">PDF</a></nav>')
    (BASE/(STEM+'.html')).write_text(document(nav+''.join(digital),web,script),encoding='utf-8')
    sizes=[10.95,10.8,10.7,10.9,10.9,10.45,10.85,10.8,10.65,10.9]
    for _ in range(10):
        rules=''.join(f'.s{i+1}{{font-size:{s:.2f}pt}}' for i,s in enumerate(sizes))
        doc=HTML(string=document(''.join(printable),paper+rules)).render()
        occupancy=[[] for s in sizes]
        for page in doc.pages:
            box=page._page_box
            for b in box.descendants():
                if b.element_tag=='section' and type(b).__name__=='BlockBox':
                    idx=int(b.element.attrib['class'][1:])-1
                    occupancy[idx].append(b.margin_height()/box.height)
        assert all(occupancy)
        if len(doc.pages)==len(parts) and max(sum(x) for x in occupancy)<1.001:
            break
        for i,o in enumerate(occupancy):
            if len(o)>1 or sum(o)>1:
                sizes[i]-=max(.16,min(.7,(sum(o)-.98)*5))
    assert len(doc.pages)==len(parts) and min(sizes)>9.0,sizes
    print([(i+1,round(sizes[i],2),round(sum(a),3)) for i,a in enumerate(occupancy)])
    for p in doc.pages:
        assert all(link[0]!='external' or link[1].startswith('https://') for link in p.links)
    path=BASE/(STEM+'.pdf')
    doc.write_pdf(path)
    verify=pdfium.PdfDocument(path)
    for i,page in enumerate(verify):
        txt=page.get_textpage().get_text_bounded()
        assert len(txt)>800 and chr(65533) not in txt and chr(9632) not in txt, i+1

calculator = """
<aside id="calculator"><h3>Try a contract for one candidate</h3>
<p>Change the wait or the payoff from early evidence. This calculator uses the same game as Figure 1. The curves above stay fixed.</p>
<p><button data-set="5,6,3,0,5">Shorter wait</button><button data-set="20,6,3,0,5">20 years</button>
<button data-set="20,2,3,0,5">Low learning value</button><button data-set="20,6,3,6,5">Shared bottleneck</button></p>
<div class="controls">
<label>Internal delay (years)<output for="t" id="tOut"></output><input type="range" id="t" min="0" max="25" value="15" step=".1"></label>
<label>Lab benefit R<output for="r" id="rOut"></output><input type="range" id="r" min="0" max="12" value="6" step=".1"></label>
<label>Partner rights V<output for="v" id="vOut"></output><input type="range" id="v" min="0" max="10" value="3" step=".1"></label>
<label>Outside opportunity cost λ<output for="l" id="lOut"></output><input type="range" id="l" min="0" max="8" value="0" step=".1"></label>
<label>Internal half-life (years)<output for="h" id="hOut"></output><input type="range" id="h" min="1" max="12" value="5" step=".5"></label>
</div>
<div class="results" aria-live="polite"><div>Optimal terms<b id="fee"></b></div><div>Contract rate<b id="accept"></b></div><div>Lab gain over fallback<b id="gain"></b></div></div>
<p id="reason"></p>
<small>Every value except time and percentages is in illustrative payoff units. A no-offer decision differs from offering a free contract. Outside opportunity cost is set independently here.</small>
</aside>
"""
script="""
<script>
const ids=['t','r','v','l','h'],el=id=>document.getElementById(id);
function outcome(t,r,v,l,h){
  const internal=12*Math.pow(2,-t/h),w=Math.max(internal,1.5);
  const d=r+v-l-w,cutoff=Math.max(0,Math.min(10,d/2));
  const gain=(d-cutoff)*cutoff/10-.1,active=gain>1e-12;
  return {fee:active?v-l-cutoff:null,p:active?cutoff/10:0,gain:active?gain:0,w,internal};
}
function show(){
  const inputs=ids.map(k=>+el(k).value);
  ids.forEach((k,i)=>el(k+'Out').textContent=inputs[i].toFixed(1));
  const a=outcome(...inputs),f=a.fee;
  el('fee').textContent=f===null?'No offer':Math.abs(f)<1e-9?'Zero fee':(f>0?'Partner pays ':'Lab pays ')+Math.abs(f).toFixed(2);
  el('accept').textContent=(a.p*100).toFixed(1)+'%';
  el('gain').textContent=a.gain.toFixed(2);
  el('reason').textContent=(f===null?'The best offer cannot improve on the fallback after setup costs. ':'If the partner declines, ')+
    (f===null?'The lab ':'the lab ')+(a.internal>1.5?'keeps the project in its own queue':'releases the candidate publicly')+
    ' for a fallback value of '+a.w.toFixed(2)+'.';
}
ids.forEach(k=>el(k).oninput=show);
document.querySelectorAll('button[data-set]').forEach(b=>b.onclick=()=>{
  const a=b.dataset.set.split(','); ids.forEach((k,i)=>el(k).value=a[i]);show()});
show();
</script>
"""

if __name__=='__main__':
    make()
