"""Render charts, offline explorer and research note. Run after grid.py and hindcast.py."""
import json,sys,csv,re
from history import BASE
sys.path[:0]=[str(BASE.parent/'proposal'),str(BASE.parent)]
from figures import start,point,label,line,TEAL,NAVY,GREY,GRID,RUST
from render import art,styles,paper,markdown,HTML,pdfium

def display():
    raw=(BASE/'grid.json').read_text(encoding='utf8')
    vals=json.loads(raw)['results']
    template=(BASE/'explorer.in').read_text(encoding='utf8')
    assert len(vals)==312 and template.count('__JSON__')==1
    (BASE/'Solar_explorer.html').write_text(template.replace('__JSON__',raw),encoding='utf8')
    a=start(376,'Gains from earlier access to solar designs and effects of rival bidders on transfers.')
    a += [label(8,23,'A    HOW EARLY CAN THE LAB START?',15,TEAL,700),
          label(514,23,'B    WHO PAYS FOR A TEST?',15,TEAL,700),
          label(8,56,'Mean years gained per milestone',21,NAVY,700),
          label(514,56,'Net cash to the AI lab',21,NAVY,700),
          label(8,82,'One rival, three internal attempts per year',16,GREY),
          label(514,82,'Model units per outside attempt',16,GREY),
          line(490,5,490,371,GRID)]
    x=lambda t:47+(t-3)*23.8
    y=lambda v:292-v*80
    for v in (0,.5,1,1.5,2):
        a +=[line(47,y(v),454,y(v)),label(37,y(v)+5,str(v),15,GREY,500,'end')]
    for t in (3,5,10,20):
        a.append(label(x(t),316,str(t),16,NAVY,600,'middle'))
    for k,color in [(4,NAVY),(8,TEAL)]:
        prev=None
        for t in (3,5,10,20):
            v=vals[f'{t}-{k}-1-60-0-0']['mean_years_early']
            if prev:a.append(line(*prev,x(t),y(v),color,3.8))
            a.append(point(x(t),y(v),color,5.4))
            if t in (3,20):
                a.append(label(x(t)+(14 if t==3 else 0),y(v)+(-21 if k==8 else 24),f'{v:.2f}',16,color,700,'middle'))
            prev=(x(t),y(v))
    a += [label(223,113,'8 outside slots / year',16,TEAL,700),
          label(233,194,'4 outside slots / year',16,NAVY,700),
          label(245,349,'Maximum head start in years',17,GREY,600,'middle'),
          label(687,115,'Lab pays',15,RUST,600,'end'),label(734,115,'Lab receives',15,TEAL,600),
          line(712,125,712,300,GREY,1.5)]
    for n,yy in [(0,147),(1,211),(3,275)]:
        fee=vals[f'20-4-{n}-60-0-0']['net_cash_per_outside']
        color=RUST if fee<0 else TEAL
        end=712+fee*319
        a+= [label(515,yy-13,['No rival','One rival','','Three rivals'][n],16,NAVY,600),
             f'<rect x="{min(712,end)}" y="{yy-4}" width="{abs(fee)*319}" height="18" fill="{color}"/>',
             label(end+(7 if fee>0 else -7),yy+11,f'{fee:+.3f}'.replace('-','−'),16,color,700,'start' if fee>0 else 'end')]
    a += [label(514,325,'Full roadmap and four outside slots',16,GREY),
          label(514,349,'per year. Rights are included in each bid.',16,GREY)]
    (BASE/'head_start.svg').write_text('\n'.join(a+['</svg>']),encoding='utf8')

def render_note():
    sections=(BASE/'README.md').read_text(encoding='utf8').split('\n\n---\n\n')
    tags=['The counterfactual','Evidence and limitations','Strategy and competition','Tests of the model']
    assert len(tags)==len(sections)
    pages=[]
    for tag,src in zip(tags,sections):
        page=markdown.markdown(src,extensions=['tables','toc','sane_lists'])
        for img in re.findall('src="([^"]+)"',page):
            page=page.replace('src="'+img+'"','src="'+art(BASE/img)+'"')
        for a in re.findall('href="([^"]+)"',page):
            assert a.startswith('https://') or (BASE/a).exists(),a
        page=re.sub(r'<a href="(?!https://)[^"]+">(.+?)</a>',r'\1',page)
        pages.append('<section class="p'+str(len(pages))+'"><div class="kicker">'+tag+'</div>'+page+'</section>')
    css=styles.split('.s1 td')[0]+paper.replace(' /     10',' /     04').replace('RESEARCH DESIGN','SOLAR REPLAY')+"""
    h1{font-size:2.33em}h2{font-size:2.06em}h3{margin-top:.75em}
    img{width:100%;display:block;height:auto}
    table{font-size:.92em}th,td{padding:.45em .52em}
    .p2 td:first-child{width:31%}
    .p3 td:first-child{width:28%}
    .p2 tr:nth-child(3) td,.p1 tr:nth-child(2) td{background:#e3f5f0}
    ol,ul{padding-left:1.4em}li{margin:.37em 0}
    blockquote{margin:.76em 0}
    .p0>p:last-child{display:none}
    """
    sizes=[11,11,11,11]
    for _ in range(14):
        changes=''.join(f'.p{i}{{font-size:{sz:.2f}pt}}' for i,sz in enumerate(sizes))
        content='<!doctype html><html lang="en"><meta charset="utf-8"><title>Twenty years of solar designs | The Discovery Backlog</title><style>'+css+changes+'</style>'+''.join(pages)+'</html>'
        doc=HTML(string=content).render()
        heights=[0]*4
        for page in doc.pages:
            parent=page._page_box
            for b in parent.descendants():
                if b.element_tag=='section' and type(b).__name__=='BlockBox':
                    n=int(b.element.attrib['class'][1:])
                    heights[n]+=b.margin_height()/parent.height
        if len(doc.pages)==4 and max(heights)<1.001:break
        sizes=[sz-max(.16,min(.65,(r-.98)*4.8)) if r>1 else sz for sz,r in zip(sizes,heights)]
    print('Page type sizes and coverage',sizes,heights)
    assert len(doc.pages)==4 and min(sizes)>=9.1
    dest=BASE/'Solar_replay.pdf'
    doc.write_pdf(dest)
    parsed=pdfium.PdfDocument(dest)
    for p in parsed:
        txt=p.get_textpage().get_text_bounded()
        assert len(txt)>950 and chr(65533) not in txt and chr(9632) not in txt

if __name__=='__main__':
    display()
    render_note()
