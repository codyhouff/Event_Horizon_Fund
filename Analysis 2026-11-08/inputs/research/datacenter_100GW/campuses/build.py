"""Build the offline campus tracker from the dated Epoch archive and SB Energy filing."""
import csv
from collections import defaultdict
from datetime import date
from html import escape
import io
import json
from math import log2
from statistics import median
from pathlib import Path
from zipfile import ZipFile

D=Path(__file__).resolve().parent
NOW="2026-12-14"
PIKE="PORTS-Pike · Ohio"
# Illustrative cumulative buildings, not guidance for the intervening years.
RAMP={2028:1,2029:3,2030:6,2031:9,2032:17}
PLACES={"Colossus 2":"TN / MS","Anthropic-Amazon New Carlisle":"IN","Meta Prometheus":"OH",
        "OpenAI Stargate Abilene":"TX","Microsoft Fairwater Atlanta":"GA","DayOne Nusajaya":"Malaysia",
        "DayOne Kempas":"Malaysia","Microsoft Fairwater Wisconsin":"WI","Google Pryor (North)":"OK",
        "Colossus 1":"TN","Meta Hyperion":"LA","OpenAI Stargate New Mexico":"NM",
        "OpenAI Stargate Shackelford":"TX","QTS Cedar Rapids":"IA","Goodnight":"TX",
        "OpenAI Stargate UAE":"UAE","OpenAI Stargate Michigan":"MI","OpenAI Stargate Wisconsin":"WI"}
SHORT={'Anthropic-Amazon New Carlisle':'Amazon · New Carlisle','Microsoft Fairwater Wisconsin':'Fairwater Wisconsin',
       'OpenAI Stargate Abilene':'Stargate Abilene','OpenAI Stargate New Mexico':'Stargate New Mexico',
       'Microsoft Fairwater Atlanta':'Fairwater Atlanta','OpenAI Stargate Shackelford':'Stargate Shackelford',
       'Microsoft Project Osmium':'Project Osmium','OpenAI Stargate UAE':'Stargate UAE'}
def short(n):
    return SHORT.get(n,n)


def read(z,f):
    return list(csv.DictReader(io.TextIOWrapper(z.open(f),encoding="utf-8-sig")))


def write(f,rows):
    with (D/f).open("w",encoding="utf-8-sig",newline="") as handle:
        w=csv.DictWriter(handle,list(rows[0]))
        w.writeheader()
        for row in rows:
            w.writerow({k:round(v,6) if isinstance(v,float) else v for k,v in row.items()})


def load():
    with ZipFile(D/'epoch_data_centers.zip') as z:
        raw=read(z,"data_centers.csv")
        rows=read(z,"data_center_timelines.csv")
    meta={r["Name"]:r for r in raw}
    sites=defaultdict(list)
    for r in sorted(rows,key=lambda r:r['Date']):
        sites[r['Data center']].append((r['Date'],float(r['IT power (MW)']),float(r['Power (MW)'])))
    assert len(rows)==625 and len(meta)==101 and set(sites)==set(meta)
    assert all(len(a)==len(set(r[0] for r in a)) for a in sites.values())
    return meta,sites


META,SITES=load()
def phase(n,day):
    return next((r for r in reversed(SITES[n]) if r[0]<=day),('',0.,0.))


LIVE={n:phase(n,NOW)[1] for n in SITES}
assert all(abs(float(META[n]['Current power (MW)'])-v)<.001 for n,v in LIVE.items())
assert abs(sum(LIVE.values())-16442.031374)<.01 and sum(v>0 for v in LIVE.values())==81
assert not any('pike' in n.lower() for n in SITES)
END={n:a[-1][1] for n,a in SITES.items()}
assert all(END[n]>=LIVE[n] for n in LIVE)
LAST=max(r[0] for a in SITES.values() for r in a)
assert LAST=='2030-03-30'
TOP=sorted(SITES,key=LIVE.get,reverse=True)
PLAN=sorted(SITES,key=END.get,reverse=True)
def finish(n):
    a=SITES[n]
    return a[1+max((i for i,r in enumerate(a) if r[1]!=END[n]),default=-1)][0]


def history():
    rows=[]
    for n in TOP:
        rows.append(dict(campus=n,country=META[n]['Country'],status='capacity online' if LIVE[n] else 'first capacity pending',
                         online_IT_MW=LIVE[n],online_site_MW=phase(n,NOW)[2],
                         last_IT_MW=END[n],additional_IT_MW=END[n]-LIVE[n],
                         last_site_MW=SITES[n][-1][2],first_date_of_last_level=finish(n),
                         latest_milestone_by_snapshot=phase(n,NOW)[0]))
    write('campuses.csv',rows)
    write('phases.csv',[dict(campus=n,date=d,IT_MW=m,facility_MW=f,
                  type='historical estimate' if d<=NOW else 'Epoch projection')
                  for n in TOP for d,m,f in SITES[n]])


def snapshot(day,delay=0,ohio=False):
    # Slip only future events. Online capacity is never removed for a delay.
    when=day if day<=NOW else max(NOW,str(int(day[:4])-delay)+day[4:])
    caps={n:phase(n,when)[1] for n in TOP}
    ohio_mw=472*max([0]+[v for y,v in RAMP.items() if when>=str(y)+'-12-31']) if ohio else 0
    existing=sum(v for n,v in caps.items() if LIVE[n]>0)
    pending=sum(v for n,v in caps.items() if not LIVE[n])
    if ohio_mw: caps[PIKE]=ohio_mw
    best=max(caps,key=caps.get)
    return dict(date=day,case='Epoch plus Ohio' if ohio else 'Epoch only',delay_years=delay,
                basis='historical estimate' if day<=NOW else 'projected',
                largest_campus=best,largest_IT_MW=caps[best],all_IT_MW=sum(caps.values()),
                snapshot_live_group_MW=existing,snapshot_pending_group_MW=pending,
                Ohio_IT_MW=ohio_mw,sites_online=sum(v>0 for v in caps.values()),
                sites_1GW_or_more=sum(v>=1000 for v in caps.values()))


def data():
    history()
    dates=sorted([NOW]+[f'{yr}-{q}' for yr in range(2023,2033) for q in ['03-31','06-30','09-30','12-31']])
    write('quarterly.csv',[snapshot(d,delay,oh) for d in dates for oh in (False,True)
                            for delay in (0,1,2) if d>NOW or (not delay and not oh)])
    events=sorted({r[0] for a in SITES.values() for r in a if r[0]>='2023-01-01'}|{'2023-01-01',NOW,'2030-12-31'})
    path=[]
    for day in events:
        row=snapshot(day)
        if not path or row['largest_IT_MW']!=path[-1]['largest_IT_MW'] or day in [NOW,'2030-12-31']:
            path.append(row)
    write('largest_steps.csv',[{k:r[k] for k in ('date','basis','largest_campus','largest_IT_MW')} for r in path])
    write('ohio_scenario.csv',[dict(year=y,buildings=v,IT_MW=v*472,
          status='modeled phasing' if y<2031 else 'contracted group completion target') for y,v in RAMP.items()])
    return path


NAVY='#102f43'
GREEN='#007968'
BLUE='#3062ad'
LIGHT='#e5f2ef'
RUST='#ab4a21'
MUTED='#526a7a'
GRID='#d6e2e6'
PAPER='#f2f6f8'
ORANGE='#fff1e4'
W=1160
H=880


class Chart:
    def __init__(self,k,topic,title,sub):
        self.k=k
        self.a=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="title{k}" font-family="Segoe UI, Arial, sans-serif"><title id="title{k}">{escape(title)}</title>']
        self.box(0,0,W,H,'#ffffff')
        self.box(0,0,W,8,GREEN)
        self.label(46,45,'EVENT HORIZON FUND    /    '+topic.upper(),15,GREEN,700)
        self.label(1114,45,f'21 DEC 2026      •      0{k} / 05',15,MUTED,600,'end')
        self.label(45,97,title,38,NAVY,700)
        self.label(46,133,sub,19,MUTED)
    def box(self,x,y,w,h,c,r=0):
        self.a.append(f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" rx="{r}" fill="{c}"/>')
    def line(self,x,y,xx,yy,c=GRID,w=1,dash='none'):
        self.a.append(f'<line x1="{x:.2f}" x2="{xx:.2f}" y1="{y:.2f}" y2="{yy:.2f}" stroke="{c}" stroke-width="{w}" stroke-dasharray="{dash}"/>')
    def dot(self,x,y,c,r=5):
        self.a.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r}" fill="{c}" stroke="white" stroke-width="2"/>')
    def label(self,x,y,txt,size=17,c=NAVY,b=400,align='start'):
        self.a.append(f'<text x="{x:.2f}" y="{y:.2f}" font-size="{size}" fill="{c}" font-weight="{b}" text-anchor="{align}">{escape(str(txt))}</text>')
    def call(self,yy,head,sub):
        self.box(46,yy,1068,78,LIGHT,6)
        self.box(46,yy,5,78,GREEN)
        self.label(64,yy+30,head,19,NAVY,700)
        self.label(64,yy+58,sub,16,MUTED)
    def done(self,name,note):
        self.line(46,805,1114,805)
        self.label(46,831,note,15,MUTED)
        self.label(46,856,'Epoch AI  /  AI data centers  ·  14 Dec 2026 snapshot  ·  CC BY 4.0     |     Event Horizon Fund calculations',15,MUTED)
        self.a.append('</svg>')
        out='\n'.join(self.a)
        (D/(name+'.svg')).write_text(out,encoding='utf-8')
        return out


def dec(d):
    v=date.fromisoformat(d)
    return v.year+((v-date(v.year,1,1)).days+1)/(date(v.year+1,1,1)-date(v.year,1,1)).days


def annual():
    """Reconstruct year-end leaders in the two samples, then model future years."""
    with (D/'announcements.csv').open(encoding='utf-8-sig') as f:
        plans=sorted(csv.DictReader(f),key=lambda v:v['event_date'])
    assert all(date.fromisoformat(p['event_date'])<=date.fromisoformat(NOW) for p in plans)
    rows=[]
    for year in range(2023,2033):
        day=NOW if year==2026 else f'{year}-12-31'
        cases=[snapshot(day,delay,oh) for delay,oh in [(0,True),(1,True),(2,True),(0,False)]]
        if day<=NOW:
            # Revisions supersede prior targets for the same site.
            targets={p['campus']:int(p['planned_IT_MW']) for p in plans if p['event_date']<=day}
            project=max(targets,key=targets.get)
            planned=targets[project]
        else:
            project='Hypothetical future target'
            planned=rows[-1]['planned_IT_MW']+step
        rows.append(dict(year=year,as_of=day,period='history' if day<=NOW else 'scenario',
                         active_campus=cases[0]['largest_campus'],active_IT_MW=cases[0]['largest_IT_MW'],
                         planned_campus=project,planned_IT_MW=planned,
                         active_1yr_late_MW=cases[1]['largest_IT_MW'],active_2yr_late_MW=cases[2]['largest_IT_MW'],
                         active_excluding_Ohio_MW=cases[3]['largest_IT_MW']))
        if day==NOW:
            step=median(b['planned_IT_MW']-a['planned_IT_MW'] for a,b in zip(rows,rows[1:]))
    assert step==1700 and rows[-1]['active_IT_MW']==8024 and rows[-1]['planned_IT_MW']==18224
    write('active_vs_planned.csv',rows)
    return rows,step


def comparison(rows,step):
    a=Chart(1,'Campus scale','Largest active vs. planned data center campus',
            'GW of IT capacity at one campus   /   Log scale · each grid step doubles capacity   /   Selected sites, 2023–2032')
    def x(i): return 125+102*i
    def y(mw): return 226+50*log2(32000/mw)
    def tag(key):
        a.a[-1]=a.a[-1].replace('<text ',f'<text id="{key}" ',1)
    for pos,color,label in [(48,GREEN,'Active capacity'),(278,RUST,'Planned full buildout')]:
        a.line(pos,175,pos+36,175,color,4)
        a.dot(pos+18,175,color,6)
        a.label(pos+47,181,label,18,color,700)
    a.line(619,175,660,175,NAVY,3.5)
    a.label(671,181,'History',17,NAVY,600)
    for j in range(5):
        a.a.append(f'<circle cx="{811+j*10}" cy="175" r="2.5" fill="{NAVY}"/>')
    a.label(862,181,'Forecast scenarios',17,NAVY,600)
    a.box(x(3),201,1114-x(3),461,'#f1f6fa',5)
    for j in range(9):
        gw=32/2**j
        yy=y(gw*1000)
        a.line(102,yy,1114,yy,GRID)
        a.label(88,yy+6,f'{gw:g}',16,MUTED,500,'end')
    for i,row in enumerate(rows):
        a.label(x(i),687,str(row['year']),17,NAVY,700 if i==3 else 500,'middle')
        a.line(x(i),660,x(i),667,MUTED,1.3)
    a.line(x(3),203,x(3),660,'#7895a5',1.6,'4 5')
    a.label(x(3)-12,218,'14 DEC 2026',14,MUTED,700,'end')
    a.label(x(3)+13,218,'FORECAST',14,MUTED,700)
    for key,color in [('planned',RUST),('active',GREEN)]:
        values=[r[key+'_IT_MW'] for r in rows]
        for period,idx in [('History',range(4)),('Future',range(3,10))]:
            path='M'+' L'.join(f'{x(i)} {y(values[i]):.2f}' for i in idx)
            dash=' stroke-dasharray="0.8 10"' if period=='Future' else ''
            a.a.append(f'<path id="{key}{period}" d="{path}" stroke="{color}" fill="none" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"{dash}/>')
        for i,v in enumerate(values):
            a.a.append(f'<circle id="{key}Point{i}" cx="{x(i)}" cy="{y(v):.2f}" r="{6 if i<4 or i==9 else 4.5}" fill="{color if i<4 else "white"}" stroke="{color if i>3 else "white"}" stroke-width="2.6"><title>{rows[i]["year"]} · {key} · {v/1000:.3f} GW</title></circle>')
        for i in (7,9):
            a.label(x(i),y(values[i])+(-15 if key=='planned' else (43 if i==9 else 33)),f'{values[i]/1000:.2f} GW',
                    20 if i==9 else 17,color,700,'middle')
            tag(key+str(i))
    a.label(x(0)+12,y(300)+6,'≈0.30',17,RUST,700)
    a.label(x(1)+51,y(2000)-16,'Hyperion  ≈2.00',17,RUST,700,'middle')
    a.label(x(3)-12,y(8024)-14,'PORTS-Pike  8.024',18,RUST,700,'end')
    for i,off in enumerate([(46,8),(4,30),(3,31),(42,32)]):
        v=rows[i]['active_IT_MW']
        a.label(x(i)+off[0],y(v)+off[1],f'{v/1000:.3f}',17,GREEN,700,'middle')
    a.label(x(3)+78,y(1246)+32,'Colossus 2',16,GREEN,500)
    a.call(708,'Active follows the tracked schedule plus assumed Ohio phases. Planned adds 1.7 GW per year.',
           'The planned trend uses just three annual changes. Future targets are hypothetical. Active capacity measures available power.')
    a.a[-2]=a.a[-2].replace('<text ','<text id="compareAssumption" ',1)
    return a.done('active_vs_planned','Selected plans include Yondr, Meta and PORTS-Pike. Early targets are approximate. Neither sample covers every campus.')


def record(path):
    a=Chart(2,'Largest AI campus','How large is the biggest AI campus?',
            'Peak IT capacity at one site, in GW. Each step marks a new leader or a larger phase at the leading campus.')
    x=lambda t:104+(t-2023)*122
    y=lambda v:640-v*.164
    split=x(dec(NOW))
    a.box(split,201,x(2031)-split,439,'#f0f5fb')
    for t in range(2023,2031):
        a.line(x(t),201,x(t),640)
        a.label(x(t+.5),669,t,17,MUTED,500,'middle')
    for g in range(0,2501,500):
        a.line(104,y(g),x(2031),y(g))
        a.label(90,y(g)+6,f'{g/1000:.1f}',16,MUTED,500,'end')
    a.line(split,194,split,640,MUTED,1.5,'5 6')
    a.line(104,172,135,172,GREEN,5)
    a.label(146,178,'Estimated online capacity',17,GREEN,600)
    a.line(split+18,172,split+49,172,BLUE,5)
    a.label(split+60,178,'Scheduled phases in the 101-site dataset',17,BLUE,600)
    for prev,r in zip(path,path[1:]):
        x1,x2=x(dec(prev['date'])),x(dec(r['date']))
        y1,y2=y(prev['largest_IT_MW']),y(r['largest_IT_MW'])
        c=GREEN if r['date']<=NOW else BLUE
        a.line(x1,y1,x2,y1,c,4)
        a.line(x2,y1,x2,y2,c,4)
    for r in path:
        if r['date']!='2030-12-31':
            a.dot(x(dec(r['date'])),y(r['largest_IT_MW']),GREEN if r['date']<=NOW else BLUE,5 if r['date']!=NOW else 8)
    for v,xx,yy,name,nx,col in [
        (95,135,563,'Project Osmium',203.0,GREEN),
        (237,292,521,'Google Papillion',331,GREEN),
        (626,349,449,'New Carlisle',467,GREEN),
        (1246,466,329,'Colossus 2',571,GREEN),
        (1776,634,410,'Colossus 2',650,BLUE),
        (1925,731,246,'New Carlisle',751,BLUE),
        (2064,856,355,'Meta Hyperion',958,BLUE),
        (2347,993,320,'Fairwater WI',1030,BLUE)]:
        a.line(split-3 if v==1246 else nx,y(v)+(-6 if yy<y(v) else 6),nx,yy+31 if yy<y(v) else yy-19,col,1.3)
        a.label(xx,yy,name,16,col,600)
        a.label(xx,yy+22,f'{v/1000:.3f} GW',17,NAVY,700)
    a.call(705,'The largest tracked site rises from 1.246 GW online to 2.347 GW on the 2030 schedule.',
           'The lead changes three times after 2026. Page 4 adds a separate 8.024 GW Ohio contract outside this dataset.')
    return a.done('largest_campus','Capacity excludes cooling. Only dated phases count. Gaps between milestones hold the previous estimate constant.')


def ranking():
    a=Chart(3,'Sites side by side','Which campuses are online or expanding?',
            'Ranked by final tracked IT capacity. Green shows capacity already online. Blue shows only the additional buildout.')
    a.box(47,165,22,13,GREEN,2)
    a.label(78,178,'Online · 14 Dec 2026',16,GREEN,600)
    a.box(310,165,22,13,BLUE,2)
    a.label(341,178,'Future phases',16,BLUE,600)
    a.label(1113,178,'All figures in GW of IT capacity',16,MUTED,500,'end')
    for x1,name,align in [(46,'Campus','start'),(304,'Place','start'),(846,'Online','end'),(948,'Final','end'),(1112,'At final level','end')]:
        a.label(x1,217,name,16,MUTED,600,align)
    x=lambda v:403+v*.144
    for v in [0,1000,2000]:
        a.label(x(v),217,v//1000,15,MUTED,600,'middle')
    rows=sorted(set(PLAN[:10]+TOP[:5]),key=END.get,reverse=True)
    assert len(rows)==12
    for i,n in enumerate(rows):
        top=229+38*i
        if i%2==0: a.box(42,top,1075,38,PAPER)
        a.label(47,top+25,short(n),16,NAVY,600)
        a.label(304,top+25,PLACES[n],15,MUTED)
        a.box(x(0),top+11,x(END[n])-x(0),16,BLUE,2)
        if LIVE[n]: a.box(x(0),top+11,x(LIVE[n])-x(0),16,GREEN,2)
        for v in (0,1000,2000):a.line(x(v),top,x(v),top+38,GRID,1)
        a.label(846,top+25,f'{LIVE[n]/1000:.3f}' if LIVE[n] else '—',17,GREEN,600,'end')
        a.label(948,top+25,f'{END[n]/1000:.3f}',17,NAVY,700,'end')
        day=finish(n)
        q='Q'+str((int(day[5:7])-1)//3+1)+' '+day[:4]
        a.label(1112,top+25,q if END[n]>LIVE[n] else 'Online',16,MUTED,500,'end')
    a.call(705,'Fairwater Wisconsin has 369 MW online. Its remaining 1,978 MW is scheduled in stages.',
           'The final column gives the quarter of the last modeled capacity increase. A dash means no online IT capacity yet.')
    return a.done('campus_ranking','Includes the ten largest scheduled endpoints and the five largest sites online. Endpoints already include online capacity.')


def scenario_plot():
    a=Chart(4,'Contracted capacity outside the tracker','How much could one Ohio campus change?',
            'Largest single campus at year-end, in GW of IT capacity. The Ohio cases add PORTS-Pike to the same 101 sites.')
    x=lambda t:115+(t-2026)*148
    y=lambda v:543-v*.042
    cases=[(False,0,BLUE,'Epoch schedule'),(True,0,GREEN,'With Ohio · illustrative phases'),(True,1,RUST,'All future phases one year late')]
    for pos,(_,_,color,title) in zip((70,359,749),cases):
        a.line(pos,172,pos+34,172,color,4,'7 4' if color==RUST else 'none')
        a.label(pos+45,178,title,16,color,600)
    for v in range(0,9000,2000):
        a.line(115,y(v),1003,y(v))
        a.label(96,y(v)+6,v//1000,16,MUTED,500,'end')
    for t in range(2026,2033):
        a.line(x(t),204,x(t),543)
        a.label(x(t),568,str(t) if t>2026 else 'Dec 2026',16,MUTED,500,'middle')
    for inc,delay,col,title in cases:
        vals=[snapshot(NOW if t==2026 else f'{t}-12-31',delay,inc)['largest_IT_MW'] for t in range(2026,2033)]
        for i,(v,prior) in enumerate(zip(vals[1:],vals),1):
            if inc and not delay and i<4: continue
            a.line(x(2025+i),y(prior),x(2026+i),y(v),col,3.6,'8 6' if delay else 'none')
        for i,v in enumerate(vals):
            if inc and i==0 or (inc and not delay and i<4):continue
            a.dot(x(2026+i),y(v),col,5.8)
        a.label(1018,y(vals[-1])+6,f'{vals[-1]/1000:.3f}',18,col,700)
    a.label(681,389,'2.832 GW',17,GREEN,700,'end')
    a.line(687,391,x(2030)-3,y(2832)-5,GREEN,1)
    a.label(115,610,'PORTS-Pike buildout',19,NAVY,700)
    a.label(115,640,'Modeled through 2030',16,MUTED,500)
    a.label(115,664,'Contract targets in 2031–32',16,MUTED,500)
    for t,v in RAMP.items():
        center=493+(t-2028)*129
        co=GREEN if t>=2031 else NAVY
        a.box(center-60,596,120,84,LIGHT if t>=2031 else PAPER,4)
        a.label(center,618,t,15,co,600,'middle')
        a.label(center,643,f'{v*0.472:.3f} GW',17,co,700,'middle')
        a.label(center,665,f'{v} building'+('s' if v>1 else ''),15,MUTED,400,'middle')
    a.call(705,'8.024 GW of IT and about 10 GW of gross power describe the same Ohio project.',
           'SB Energy lists 17 buildings of 472 MW each. Contracts and target dates do not establish that power will be delivered.')
    return a.done('ohio_cases','Ohio targets follow the SB Energy S-1/A. The blue and green paths coincide through 2029. No later sites are assumed.')


def pipeline():
    a=Chart(5,'All tracked campuses','Where could another 25 GW come from?',
            'Combined IT capacity of the 101 campuses in the December snapshot. PORTS-Pike is excluded from this view.')
    for xx,col,title in [(55,GREEN,'IT capacity online'),(365,BLUE,'Expansions at operating sites'),(762,RUST,'Sites awaiting first service')]:
        a.box(xx,166,22,14,col,2)
        a.label(xx+32,179,title,16,col,600)
    x=lambda i:150+i*128
    y=lambda v:590-v*.008
    for v in range(0,41000,10000):
        a.line(86,y(v),1110,y(v))
        a.label(76,y(v)+5,str(v//1000),16,MUTED,500,'end')
    a.label(85,222,'GW',16,MUTED,600)
    a.line(598,210,598,626,MUTED,1.4,'5 5')
    a.label(580,224,'Historical estimates',16,GREEN,600,'end')
    a.label(618,224,'Scheduled delivery',16,BLUE,600)
    for i,t in enumerate(range(2023,2031)):
        r=snapshot(NOW if t==2026 else f'{t}-12-31')
        current=min(r['snapshot_live_group_MW'],sum(LIVE.values()))
        h=0
        for add,c in [(current,GREEN),(r['snapshot_live_group_MW']-current,BLUE),(r['snapshot_pending_group_MW'],RUST)]:
            a.box(x(i)-39,y(h+add),78,add*.008,c)
            if add>5600:a.label(x(i),y(h+add*.5)+6,f'{add/1000:.1f}',16,'white',600,'middle')
            h+=add
        a.label(x(i),y(h)-11,f'{h/1000:.2f}',17,NAVY,700,'middle')
        a.label(x(i),619,t if t!=2026 else 'Dec 2026',16,NAVY,600,'middle')
        a.label(x(i),648,str(r['sites_online'])+' sites',15,MUTED,400,'middle')
    a.call(696,'36 operating campuses add 11.82 GW. Another 20 sites add 13.30 GW from zero.',
           'In this schedule the number of campuses at or above 1 GW rises from two to ten. No campus reaches 100 GW.')
    return a.done('tracked_capacity','Year-end values except 14 Dec 2026. This fixed set omits future announcements, so the slowdown is partly a coverage effect.')


def build():
    path=data()
    years,step=annual()
    charts=[comparison(years,step),record(path),ranking(),scenario_plot(),pipeline()]
    names=['active_vs_planned','largest_campus','campus_ranking','ohio_cases','tracked_capacity']
    payload=dict(now=NOW,sites=[dict(name=n,place=PLACES.get(n,META[n]['Country']),
                   history=[[d,v] for d,v,f in SITES[n]],final=END[n],online=LIVE[n]) for n in TOP],
                 ramp=RAMP,ohio=PIKE,comparison=years,step=step)
    src=(D/'dashboard.in').read_text(encoding='utf-8')
    for i,chart in enumerate(charts):
        src=src.replace('@CHART'+str(i+1)+'@',chart)
    src=src.replace('@DATA@',json.dumps(payload,ensure_ascii=False).replace('</','<\\/'))
    (D/'campuses.html').write_text(src,encoding='utf-8')
    from weasyprint import HTML
    import pypdfium2 as pdf
    doc=HTML(string=src,base_url=D.as_uri()+'/').render()
    assert len(doc.pages)==5,len(doc.pages)
    doc.write_pdf(D/'campuses.pdf')
    with pdf.PdfDocument(str(D/'campuses.pdf')) as pages:
        for label,page in zip(names,pages):
            page.render(scale=8/3).to_pil().save(D/(label+'.png'))
    print('Site records',len(SITES),'timeline entries',sum(map(len,SITES.values())),'pages',len(doc.pages))


if __name__=='__main__':
    build()
