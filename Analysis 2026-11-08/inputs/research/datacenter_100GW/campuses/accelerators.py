"""Build the campus accelerator audit from the frozen archive next to build.py.
Run python -B -X utf8 accelerators.py from this directory. No network access needed.
"""
from collections import Counter, defaultdict
from html import escape as esc
from zipfile import ZipFile
import build as b

# Site-level evidence supplements the original file. Keep the raw rankings intact.
EPOCH='https://epoch.ai/data/ai-data-centers'
METHOD='https://epoch.ai/data/data-centers-documentation/methodology'
RAIN='https://www.aboutamazon.com/news/aws/aws-project-rainier-ai-trainium-chips-compute-cluster'
MILAM='https://www.datacenterdynamics.com/en/news/openai-in-talks-with-sb-energy-for-300mw-jalape%C3%B1o-chip-deployment-at-freebird-data-center-in-texas-report/'
META='https://engineering.fb.com/2026/10/19/data-center-engineering/inside-prometheus-meta-gigawatt-scale-supercluster/'
OHIO='https://openai.com/index/openai-joins-ports-pike-project/'
TRAIN='https://www.anthropic.com/news/anthropic-amazon-compute'
TPU='https://www.anthropic.com/news/series-h'
MAIA='https://blogs.microsoft.com/blog/2026/10/12/microsoft-to-expand-azure-maia-system-to-multi-gigawatt-deployments/'
SOAR='https://ir.soarai.com/news-events/press-releases/detail/166/soar-ais-ohio-ai-compute-campus-on-track-for-december-31-in-service-date-with-contracted-revenue-expected-to-begin-january-2027'
IN_SITU={
'Colossus 2':('SpaceX filing','SpaceX identifies GB200 and GB300 clusters.','https://www.sec.gov/Archives/edgar/data/1181412/000162828026036936/spaceexplorationtechnologi.htm'),
'Anthropic-Amazon New Carlisle':('AWS confirmation','AWS confirms New Carlisle participates in Rainier. AWS identifies Trainium2 across that network. No site chip count inferred.','https://www.insideindianabusiness.com/articles/aws-launches-major-ai-compute-cluster-includes-indiana-location'),
'Meta Prometheus':('Meta','Meta identifies GB200 and GB300 systems at Prometheus.',META),
'OpenAI Stargate Abilene':('OpenAI','OpenAI confirms GB200 and GPT-5.5 training at Abilene. B300 is an Epoch estimate.','https://openai.com/index/building-the-compute-infrastructure-for-the-intelligence-age/'),
'Microsoft Fairwater Atlanta':('Microsoft','Microsoft describes GB200 racks at Fairwater Atlanta.','https://news.microsoft.com/source/features/ai/from-wisconsin-to-atlanta-microsoft-connects-datacenters-to-build-its-first-ai-superfactory/'),
'Microsoft Fairwater Wisconsin':('Microsoft','Microsoft identifies GB200 at Fairwater in Wisconsin.','https://blogs.microsoft.com/blog/2025/09/18/inside-the-worlds-most-powerful-ai-datacenter/'),
'Colossus 1':('Anthropic','Anthropic confirms access to NVIDIA GPUs at Colossus 1. See Epoch for the individual chips.','https://www.anthropic.com/news/higher-limits-spacex'),
}
FUTURE={
'OpenAI Stargate Milam':('Reported talks','About 300 MW of OpenAI Jalapeño discussed for Freebird. No confirmed order found. Epoch leaves the chip field blank.',MILAM),
'Meta Hyperion':('Meta','Meta announced 5 GW. Only 2,064 MW has dates here. The R200 label is an estimate. No specific allocation of Meta’s AMD deal is assumed.','https://datacenters.atmeta.com/2026/07/deepening-our-investment-in-richland-parish-louisiana/'),
'Meta Prometheus':('Meta','Meta plans Vera Rubin systems. Exact chip counts and timing remain estimates.',META),
'Anthropic-Amazon New Carlisle':('AWS','The Rainier link supports the current chip family. No specific accelerator is assigned to the remaining 888 MW.',RAIN),
'Microsoft Fairwater Wisconsin':('Microsoft','GB200 is documented for the original facility. The R200 expansion is an Epoch estimate.','https://blogs.microsoft.com/blog/2025/09/18/inside-the-worlds-most-powerful-ai-datacenter/'),
'OpenAI Stargate UAE':('G42','G42 named GB300 for the project. The later R200 line is an Epoch estimate.','https://www.g42.ai/resources/news/global-tech-alliance-launches-stargate-uae'),
'Anthropic River Bend':('Lease','The lease establishes the 245 MW phase. TPU v7 is an Epoch estimate. Google financing alone cannot establish the chip supplier.','https://www.prnewswire.com/news-releases/hut-8-signs-15-year-245-mw-ai-data-center-lease-at-river-bend-campus-with-total-contract-value-of-usd7-0-billion-302644600.html'),
}
# These are evidence entries with different boundaries. Never sum them or feed them into the Epoch rankings.
PROJECTS=[
('Live network','AWS · Project Rainier','Trainium2','New Carlisle is one of several locations. Anthropic uses the network for Claude. AWS’s chip totals span locations.',RAIN),
('Live service','HUMAIN · Saudi Arabia','AMD MI355X','AMD and Cisco say these systems serve customers. The announcement does not establish a gigawatt of live AMD capacity.','https://newsroom.amd.com/news/amd-cisco-humain-expand-saudi-arabia-ai-infrastructure/'),
('Production and plan','Microsoft · Azure','Maia 200 / 300','Maia 200 serves Copilot. Microsoft plans multiple GW of Maia deployments starting in 2027. No allocation to Fairwater assumed.',MAIA),
('Named site plan','OpenAI · PORTS-Pike, OH','NVIDIA exclusive','About 8 GW IT planned. OpenAI specifies NVIDIA compute, with initial credit support covering 4.25 GW. Separate from the 101 sites.',OHIO),
('Named site orders','SOAR · Chillicothe, OH','AMD MI355X / MI455X','The company plans 4,096 MI355X and 4,032 MI455X under two orders. Separate, smaller campus from PORTS-Pike. No confirmation of service assumed.',SOAR),
('Reported talks','OpenAI · Milam County, TX','Jalapeño','Roughly 300 MW discussed for Freebird. This report covers part of the project. The chip selection remains unconfirmed.',MILAM),
('Signed · multiple sites','OpenAI · TensorWave','AMD MI455X','457 MW across US sites. First capacity targeted for H1 2027 and completion by early 2028. Overlap with the wider AMD plan is unclear.','https://tensorwave.com/blog/tensorwave-to-provide-openai-with-457-megawatts-of-amd-powered-ai-infrastructure'),
('Fleet agreement','OpenAI · AMD','AMD Instinct','6 GW agreement over several generations, initially MI450 series. Deliveries and locations need separate confirmation.','https://openai.com/index/openai-amd-strategic-partnership/'),
('Fleet commitment','OpenAI · AWS','Trainium3 / 4','Approximately 2 GW of Trainium through AWS. No individual campus allocation.','https://openai.com/index/amazon-partnership/'),
('Fleet collaboration','OpenAI · Broadcom','OpenAI accelerators','10 GW program across OpenAI and partner facilities. The announcement targets completion by the end of 2029.','https://openai.com/index/openai-and-broadcom-announce-strategic-collaboration/'),
('Fleet partnership','OpenAI · Cerebras','Wafer-scale systems','750 MW announced for low-latency inference across multiple phases.','https://openai.com/index/cerebras-partnership/'),
('Fleet agreement','Anthropic · Google / Broadcom','Google TPUs','Anthropic puts the agreement at 5 GW. Its start is planned for 2027. Individual sites have separate evidence.',TPU),
('Fleet agreement','Anthropic · AWS','Trainium2–4 and Graviton','Up to 5 GW of new capacity. The deal includes CPUs, so the total cannot all be credited to accelerators.',TRAIN),
('Fleet agreement','Meta · AMD','Custom AMD Instinct','Up to 6 GW across generations. The agreement does not establish which campus will receive the systems.','https://newsroom.amd.com/news/amd-and-meta-announce-expanded-strategic-partnersh/'),
]


def collect():
    records=defaultdict(list)
    with ZipFile(b.D/'epoch_data_centers.zip') as z:
        chips={v['Name']:v['Designer'].replace('Nvidia','NVIDIA') for v in b.read(z,'chip_types.csv')}
        raw=b.read(z,'data_center_chip_quantities.csv')
    assert len(raw)==276
    for item in raw:
        n=item['Data center']
        assert n in b.SITES and item['Chip type'] in chips and item['Date']<=b.LAST
        records[n,item['Date']>b.NOW].append(item)
    def labels(n,later):
        return sorted({t['Chip type'] for t in records[n,later]})
    def split(s):
        return set(filter(None,s.split(',')))
    for n,m in b.META.items():
        assert set(labels(n,False))==split(m['Current chip types'])
        assert set(labels(n,False)+labels(n,True))==split(m['All chip types'])
    # These are capacities of entire campuses or additions. No per-chip MW attribution.
    rows=[]
    for future in [False,True]:
        sizes={n:b.END[n]-b.LIVE[n] if future else b.LIVE[n] for n in b.TOP}
        order=sorted((n for n in sizes if sizes[n]>0),key=lambda n:(-sizes[n],n))
        for rank,n in enumerate(order,1):
            types=labels(n,future)
            firms=sorted({chips[t] for t in types})
            group='Mixed' if len(firms)>1 else firms[0] if firms else 'Unassigned'
            sources={r['Chip type source'] for r in records[n,future]}
            status=('No dated chip' if not sources else 'Estimate' if sources=={'Estimate'} else
                    'Disclosure + estimate' if len(sources)>1 else 'Disclosure')
            note=(FUTURE if future else IN_SITU).get(n,('','',''))
            rows.append(dict(view='Remaining' if future else 'Online',rank=rank,campus=n,
                        country=b.META[n]['Country'],IT_MW=round(sizes[n],6),
                        through=b.finish(n) if future else b.NOW,group=group,
                        designers=', '.join(firms),chips=', '.join(types),epoch_evidence=status,
                        disclosure_chips=', '.join(sorted({r['Chip type'] for r in records[n,future]
                                                         if r['Chip type source']=='Company disclosure'})),
                        chip_dates=', '.join(sorted({r['Date'] for r in records[n,future]})),
                        review_source=note[0],review_note=note[1],review_url=note[2],
                        epoch_sheet=b.META[n]['Calculations sheet']))
    return rows


def validate(rows):
    live=[r for r in rows if r['view']=='Online']
    future=[r for r in rows if r['view']=='Remaining']
    assert (len(live),len(future))==(81,56) and len(set(r['campus'] for r in rows))==101
    assert Counter(r['group'] for r in live[:10])=={'NVIDIA':8,'Amazon':1,'Google':1}
    assert Counter(r['group'] for r in future[:10])=={'NVIDIA':4,'Unassigned':6}
    assert sum(r['IT_MW'] for r in future[:10] if not r['chips'])==6785
    assert sum(r['IT_MW'] for r in future[:10])==12966
    assert abs(sum(r['IT_MW'] for r in rows)-sum(b.END.values()))<.001
    assert all(r['review_url'].startswith('https://') for r in rows if r['review_note'])
    assert all(p[-1].startswith('https://') for p in PROJECTS)
    return live,future


COLORS={'NVIDIA':'#007669','Google':'#2556ae','Amazon':'#aa4b1b','Unassigned':'#62788a','Huawei':'#9d4054','Mixed':'#7157a3'}
SHORT={'Anthropic-Amazon New Carlisle':'AWS New Carlisle','OpenAI Stargate Milam':'Stargate Milam',
       'OpenAI Stargate Michigan':'Stargate Michigan','OpenAI Stargate New Mexico':'Stargate New Mexico',
       'OpenAI Stargate Wisconsin':'Stargate Wisconsin','OpenAI Stargate Shackelford':'Stargate Shackelford',
       'OpenAI Stargate Abilene':'Stargate Abilene','Microsoft Fairwater Wisconsin':'Fairwater Wisconsin',
       'Microsoft Fairwater Atlanta':'Fairwater Atlanta','Google Pryor (North)':'Google Pryor North'}


def chart(live,future):
    from weasyprint import HTML
    import pypdfium2 as pdf
    a=b.Chart(1,'Campus hardware','Which chips power the largest AI campuses?',
              'Ranked by MW of IT capacity. Each chip label comes from a dated Epoch entry for the period shown.')
    a.a=[s.replace('21 DEC 2026      •      01 / 05','22 DEC 2026     /     ACCELERATORS') for s in a.a]
    for x,group,head,caption in [(46,live,'Largest online today','8 NVIDIA   ·   1 Amazon   ·   1 Google'),
                                 (603,future,'Largest remaining additions','4 NVIDIA estimates   ·   6 unassigned')]:
        a.box(x,158,510,82,b.PAPER,6)
        a.label(x+12,190,head,22,b.NAVY,700)
        a.label(x+12,218,caption,17,b.MUTED,500)
        for off,txt,align in [(11,'CAMPUS','start'),(286,'MW','end'),(310,'ACCELERATOR','start')]:
            a.label(x+off,267,txt,14,b.MUTED,700,align)
        for i,r in enumerate(group[:10]):
            yy=300+i*40
            name=SHORT.get(r['campus'],r['campus'])
            color=COLORS[r['group']]
            label=r['chips'].replace('TPU v5e, TPU v5p','TPU v5e / v5p') or 'Unassigned'
            if r['epoch_evidence']=='Estimate':label+=' *'
            elif r['epoch_evidence']=='Disclosure + estimate':label+=' †'
            a.label(x+11,yy,name,17,b.NAVY,600)
            a.label(x+286,yy,f"{r['IT_MW']:,.0f}",17,b.NAVY,600,'end')
            a.box(x+309,yy-13,5,15,color,1)
            a.label(x+323,yy,label,16,color,600)
            a.line(x+11,yy+14,x+497,yy+14,b.GRID,1)
            a.box(x+11,yy+12,270*r['IT_MW']/2100,3,color,1)
    a.call(698,'New Carlisle runs Trainium2 today. Its next 888 MW has no dated chip entry.',
           'The right column counts additional capacity only. Site MW includes more than chips and cannot measure supplier market share.')
    a.line(46,794,1114,794)
    a.label(46,818,'Epoch chip evidence     *  Estimate only      †  Disclosure and estimate      Unmarked chip names use company disclosures.',15,b.MUTED,500)
    a.label(46,841,'Online as of 14 Dec 2026. Additions through Mar 2030. PORTS-Pike and multi-site agreements sit outside these rankings.',15,b.MUTED)
    a.label(46,863,'Source    Epoch AI  /  AI data centers  ·  CC BY 4.0     |     Event Horizon Fund calculations     |     See the tracker for operator updates.',14,b.MUTED)
    svg='\n'.join(a.a+['</svg>'])
    (b.D/'campus_chips.svg').write_text(svg,encoding='utf-8')
    html='<style>@page{size:1160px 880px;margin:0}body{margin:0}svg{display:block}</style>'+svg
    doc=HTML(string=html).render()
    assert len(doc.pages)==1
    with pdf.PdfDocument(doc.write_pdf()) as pages:
        pages[0].render(scale=8/3).to_pil().save(b.D/'campus_chips.png')
    return svg


def render_row(r):
    tag=r['group']
    color=COLORS[tag]
    desc=esc(r['chips'] or 'Unassigned')
    status=esc(r['epoch_evidence'])
    if r['disclosure_chips']:
        status+=' · Disclosed type: '+esc(r['disclosure_chips'])
    name=esc(r['designers'] or 'Unassigned')
    review=''
    if r['review_url']:
        review=f'<a href="{esc(r["review_url"])}">{esc(r["review_source"])}</a> · {esc(r["review_note"])} '
    if r['epoch_sheet'].startswith('https://'):
        review+=f'<small><a href="{esc(r["epoch_sheet"])}">Epoch workbook</a></small>'
    else:
        review+='<small><a href="epoch_data_centers.zip">Epoch archive</a></small>'
    attrs=dict(period=r['view'],group=tag,makers=r['designers'],source=r['epoch_evidence'],mw=r['IT_MW'])
    data=' '.join(f'data-{k}="{esc(str(v))}"' for k,v in attrs.items())
    return (f'<tr {data}><td>{r["rank"]}</td><td>{esc(r["campus"])}<small>{esc(r["country"])} · {r["view"]}</small></td>'
            f'<td class="n">{r["IT_MW"]:,.1f}<small>{r["through"]}</small></td>'
            f'<td><b style="color:{color}">{name}</b><br>{desc if r["chips"] else ""}<small>{status}</small></td><td>{review}</td></tr>')


def main():
    rows=collect()
    live,future=validate(rows)
    assert Counter(r['group'] for r in live)=={'NVIDIA':48,'Amazon':4,'Google':17,'Huawei':5,'Mixed':2,'Unassigned':5}
    assert Counter(r['group'] for r in future)=={'NVIDIA':21,'Amazon':3,'Google':4,'Huawei':5,'Unassigned':23}
    assert sum(r['IT_MW'] for r in future if r['group']=='Unassigned')==10961
    b.write('campus_chips.csv',rows)
    b.write('accelerator_deals.csv',[dict(zip(('scope','customer','accelerator','evidence','url'),p)) for p in PROJECTS])
    deals=''.join(f'<tr><td><a href="{esc(url)}">{esc(n)}</a><small>{esc(s)}</small></td><td>{esc(chip)}</td><td>{esc(note)}</td></tr>'
                  for s,n,chip,note,url in PROJECTS)
    page=(b.D/'accelerators.in').read_text(encoding='utf8')
    page=page.replace('@GRAPH@',chart(live,future)).replace('@ROWS@','\n'.join(map(render_row,rows))).replace('@DEALS@',deals)
    (b.D/'campus_chips.html').write_text(page,encoding='utf8')
    print(len(live),'online sites,',len(future),'additions,',len(PROJECTS),'evidence entries')


if __name__=='__main__':
    main()
