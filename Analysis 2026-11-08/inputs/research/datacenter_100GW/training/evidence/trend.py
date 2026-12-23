"""Rebuild the empirical section of AECI_training from frozen Epoch downloads."""
from pathlib import Path
from datetime import date
import csv
import json
from math import exp, log, isclose
from statistics import linear_regression
from html import escape

D = Path(__file__).resolve().parent
GRAPH = D.parents[2] / 'AECI_data_graph'
F = 'Training compute (FLOP)'
W = 'Training power draw (W)'
H = 'Training time (hours)'
X = 'Publication date'
C = 'Model'
PATHS = ('combined', 'moderate', 'linear')


def read(path):
    with path.open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))


def write(file, rows):
    with (D/file).open('w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        for row in rows:
            w.writerow({k:format(v,'.10g') if isinstance(v,float) else v for k,v in row.items()})


def year(d):
    a = date.fromisoformat(d)
    start = date(a.year,1,1)
    return a.year + (a-start).days/(date(a.year+1,1,1)-start).days


def quarter(q):
    return int(q[-4:])+int(q[1])/4


def fit(points):
    # The coefficient on the actual release date estimates continuously compounded growth.
    b, a = linear_regression([x-2020 for x,y,k in points], [log(y) for x,y,k in points])
    return exp(b), lambda t: exp(a + b*(t-2020))


def peaks(a):
    return [max((r for r in a if int(r[0]) == y), key=lambda r:r[1])
            for y in sorted(set(int(r[0]) for r in a))]


def history():
    rows = sorted([r for r in read(D/'epoch_frontier.csv') if '2020' <= r[X] <= '2026-12-21'
                   and 'Language' in r['Domain'] and not r['Base model']], key=lambda r:r[X])
    full = [r for r in rows if all(r[k] for k in (F,W,H))]
    def points(field, rs):
        return [(year(r[X]),float(r[field]),r[C]) for r in rs if r[field]]
    def proxy(r):
        return float(r[F])/(float(r[H])*3600*float(r[W]))
    eff = [(year(r[X]),proxy(r),r[C]) for r in full]
    power, compute = points(W,rows),points(F,rows)
    annual = peaks(power)
    assert (len(rows),len(power),len(compute),len(full),len(annual)) == (38,17,32,14,7)
    write('sample.csv', [dict(model=r[C],published=r[X],FLOP=r[F],peak_site_W=r[W],
          duration_h=r[H],hardware=r['Training hardware'],chips=r['Hardware quantity'],
          confidence_as_listed=r['Confidence'],FLOP_per_peak_W_s=proxy(r) if r in full else '',
          annual_peak_site_W='yes' if r[C] in {k for x,y,k in annual} else 'no',source=r['Link']) for r in rows])
    series = {'annual_peak_W':annual, 'all_W':power, 'all_FLOP':compute, 'annual_max_FLOP':peaks(compute),
              'complete_W':points(W,full), 'complete_FLOP':points(F,full), 'complete_hours':points(H,full),
              'complete_throughput':eff, 'peak_W_since_2021':annual[1:], 'peak_W_since_2022':annual[2:],
              'peak_W_excl_speculative':peaks(points(W,[r for r in rows if r['Confidence']!='Speculative']))}
    stats = []
    for name, a in series.items():
        rate, pred = fit(a)
        stats.append(dict(series=name,N=len(a),first_year=int(a[0][0]),last_year=int(a[-1][0]),
                          annual_multiple=rate,fit_2020=pred(2020),fit_end_2030=pred(2031)))
    write('fits.csv',stats)
    mult = {r['series']:r['annual_multiple'] for r in stats}
    assert isclose(mult['complete_W'],mult['complete_FLOP']/mult['complete_hours']/mult['complete_throughput'])
    back = []
    for i in range(4,len(annual)):
        x,y,k = annual[i]
        rate, pred = fit(annual[:i])
        forecast = pred(x)
        back.append(dict(held_out_year=int(x),model=k,N_train=i,growth=rate,
                         predicted_MW=forecast/1e6,Epoch_MW=y/1e6,actual_over_fit=y/forecast))
    write('backtest.csv',back)
    return series,mult,back


def match_scores():
    models = {r[C]:r for r in read(D/'epoch_notable.csv')}
    chart = {r['label']:r for r in read(GRAPH/'data/figure2.csv')}
    paired = []
    for r in read(D.parent/'runs.csv'):
        if not r['Figure2_label']:
            continue
        m, a = models[r[C]],chart[r['Figure2_label']]
        assert isclose(float(r['FLOP']),float(m[F]),rel_tol=.002)
        paired.append(dict(model=m[C],chart_name=a['label'],AECI=float(a['y']),chart_year=float(a['x']),
                           pub_date=m[X],FLOP=float(m[F]),peak_site_W=m[W],hours=m[H]))
    assert len(paired)==6 and sum(bool(r['peak_site_W']) for r in paired)==2
    write('paired_models.csv',paired)
    return next(r for r in paired if r['model']=='GPT-6 Astra')


def projections(series,mult,anchor):
    _, pfit = fit(series['annual_peak_W'])
    t0 = year(anchor['pub_date'])
    p0 = float(anchor['peak_site_W'])/1e9
    assert isclose(p0, .23266878,rel_tol=1e-6) and anchor['AECI']==173.6
    g,h = mult['all_FLOP'],mult['complete_throughput']
    params = dict(t0=t0,p0=p0,score=anchor['AECI'],g=g,h=h)
    timeline = []
    for r in read(GRAPH/'AECI_quarterly.csv'):
        q=r['Quarter']
        t=quarter(q)
        dt=t-t0
        def bottom(days=120,eff=h):
            return p0*(g/eff)**dt*90/days
        timeline.append(dict(quarter=q,quarter_end=r['Quarter_end'],combined=float(r['Combined']),
            moderate=float(r['Moderate']),linear=float(r['Linear']),direct_peak_site_GW=pfit(t)/1e9,
            projected_training_FLOP=anchor['FLOP']*g**dt,compute_peak_site_GW=bottom(),
            compute_90d_GW=bottom(90),compute_180d_GW=bottom(180),compute_134pct_120d_GW=bottom(120,1.34)))
    write('quarterly.csv',timeline)
    links,tests = [],[]
    for d in read(GRAPH/'AECI_crossings.csv'):
        score=float(d['AECI'])
        if score<=186.3: continue
        for p in PATHS:
            q = d[p+'_first_month_or_quarter']
            hit = next((r for r in timeline if r[p]>=score),None)
            assert q==(hit['quarter'] if hit else 'Not by 2030')
            row = dict(AECI=score,reference=d['Reference'],path=p,quarter=q,
                       direct_peak_site_GW='',compute_peak_site_GW='',projected_training_FLOP='',
                       extra_above_300='yes' if score>300 else 'no')
            if hit:
                for field in ('direct_peak_site_GW','compute_peak_site_GW','projected_training_FLOP'):
                    row[field]=hit[field]
                dt = quarter(q)-t0
                for method,gw in [('power_fit',hit['direct_peak_site_GW']),('compute_fit',hit['compute_peak_site_GW']),
                                  ('100_GW_facility',100),('100_GW_IT_at_1.15',115)]:
                    compute_ratio = gw/p0*120/90*h**dt
                    if method=='compute_fit':
                        assert isclose(compute_ratio,g**dt)
                    for b in (4,5,6):
                        required = exp(((score-anchor['AECI'])/b-log(compute_ratio))/dt)
                        assert isclose(anchor['AECI']+b*(log(compute_ratio)+dt*log(required)),score)
                        for software in (2**1.5,10,50):
                            implied = anchor['AECI']+b*(log(compute_ratio)+dt*log(software))
                            tests.append(dict(target=score,path=p,quarter=q,case=method,peak_site_GW=gw,
                                slope=b,software_multiple=software,score_test=implied,
                                score_gap=score-implied,required_annual_residual=required))
            links.append(row)
    assert len(links)==36 and len(tests)==1080
    write('at_milestones.csv',links)
    write('score_tests.csv',tests)
    return params,timeline,links,tests


NAVY, GREEN, RUST, MUTED = '#12394c','#006e61','#a24518','#476477'


class Drawing:
    def __init__(self,name,height,title):
        self.name=name
        self.parts=[f'<svg xmlns="http://www.w3.org/2000/svg" width="900" height="{height}" viewBox="0 0 900 {height}" font-family="Segoe UI, Arial, sans-serif" role="img" aria-labelledby="{name}-title"><title id="{name}-title">{escape(title)}</title><rect width="100%" height="100%" fill="white"/>']
    def line(self,x,y,u,v,c='#d9e4e6',w=1,dash='none'):
        self.parts.append(f'<line x1="{x:.2f}" x2="{u:.2f}" y1="{y:.2f}" y2="{v:.2f}" stroke="{c}" stroke-width="{w}" stroke-dasharray="{dash}"/>')
    def dot(self,x,y,c,r=4):
        self.parts.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r}" fill="{c}" stroke="white" stroke-width="1.4"/>')
    def text(self,x,y,s,c=NAVY,a='start',size=15,b=400):
        self.parts.append(f'<text x="{x:.2f}" y="{y:.2f}" font-size="{size}" fill="{c}" font-weight="{b}" text-anchor="{a}">{escape(str(s))}</text>')
    def done(self):
        body='\n'.join(self.parts+['</svg>'])
        (D/(self.name+'.svg')).write_text(body,encoding='utf-8')
        return body


def power_plot(series,timeline):
    a=Drawing('training_power',449,'Estimated peak power for one run, 2020–2030. Fitting annual highs gives 4.35 GW by end-2030. The compute projection gives 15.93 GW.')
    x=lambda t:94+62*(t-2020)
    y=lambda gw: 402-66*log(gw/.0005,10)
    a.parts.append(f'<rect x="{x(2027)}" y="42" width="248" height="360" fill="#f1f6f6"/>')
    for i,(c,s) in enumerate(((MUTED,'Epoch model estimates'),(GREEN,'Annual peak trend'),(RUST,'Compute and 120 days'))):
        xx=94+241*i
        if i==0: a.dot(xx+9,17,c,5)
        else: a.line(xx,17,xx+23,17,c,4)
        a.text(xx+30,22,s,c,b=600)
    for t in range(2020,2032):
        a.line(x(t),42,x(t),402)
        if t<2031: a.text(x(t+.5),426,t,MUTED,'middle')
    for gw,unit in [(100,'100 GW'),(10,'10 GW'),(1,'1 GW'),(.1,'100 MW'),(.01,'10 MW'),(.001,'1 MW')]:
        a.line(x(2020),y(gw),x(2031),y(gw),NAVY if gw==100 else '#d9e4e6',1.5 if gw==100 else 1,'6 4' if gw==100 else 'none')
        a.text(x(2020)-10,y(gw)+5,unit,NAVY,'end',15,600)
    a.text(x(2031)+10,y(100)+5,'One run?',MUTED,size=15)
    a.text(x(2027)+12,384,'Projection  /  2027–30',MUTED,size=15,b=600)
    _,pred=fit(series['annual_peak_W'])
    for left,right,dash in [(2020,2027,'none'),(2027,2031,'7 4')]:
        a.line(x(left),y(pred(left)/1e9),x(right),y(pred(right)/1e9),GREEN,3,dash)
    bottom=lambda row:row['compute_peak_site_GW']
    a.line(x(quarter(timeline[0]['quarter'])),y(bottom(timeline[0])),x(2031),y(bottom(timeline[-1])),RUST,3,'7 4')
    for c,field in [(GREEN,'direct_peak_site_GW'),(RUST,'compute_peak_site_GW')]:
        for row in timeline:
            if row['quarter'].startswith('Q4'):
                a.dot(x(quarter(row['quarter'])),y(row[field]),c,5)
        val=timeline[-1][field]
        a.text(x(2031)+10,y(val)+5,f'{val:.2f} GW',c,b=700)
    for t,v,k in series['all_W']:
        a.dot(x(t),y(v/1e9),'#96adba',4.7)
    names=[('GPT-3',-9,-16,'start'),('Gopher',-10,23,'end'),('PaLM',10,21,'start'),
           ('Gemini Ultra',-6,-16,'end'),('Llama 3.1',13,19,'start'),('Grok 3',-10,-13,'end'),('GPT-6 Astra',-9,-16,'end')]
    for (t,v,k),(name,dx,dy,anch) in zip(series['annual_peak_W'],names):
        a.dot(x(t),y(v/1e9),NAVY,6)
        a.text(x(t)+dx,y(v/1e9)+dy,name,NAVY,anch,15,600)
    return a.done()


def components(series):
    a=Drawing('growth_drivers',277,'Annual factors for the same 14 runs. Compute grew 4.41x, duration 1.38x and operations per peak watt-second 1.58x.')
    options=[('complete_FLOP','Training operations',1e22,1e27,'FLOP'),
             ('complete_hours','Run duration',10,320,' days'),
             ('complete_throughput','Throughput per peak watt',.01,1,'')]
    for i,(key,title,lo,hi,unit) in enumerate(options):
        x=lambda t: 65+300*i+(t-2020)*36
        y=lambda v:227-148*log(v/lo)/log(hi/lo)
        a.text(300*i+154,23,title,NAVY,'middle',16,700)
        rate,f=fit(series[key])
        a.text(300*i+154,53,f'{rate:.2f}× / yr',GREEN,'middle',22,700)
        scale=(1,24,1e12)[i]
        for v in [[1e22,1e24,1e26],[10,40,160],[.01,.1,1]][i]:
            a.line(x(2020),y(v),x(2026),y(v))
            label=f'1e{int(log(v,10)+.1)}' if i==0 else f'{v:g}'
            a.text(x(2020)-7,y(v)+5,label,MUTED,'end',14)
        for t in (2020,2023,2026):
            a.line(x(t),79,x(t),227)
            a.text(x(t),249,t,MUTED,'middle',14)
        a.line(x(2020),y(f(2020)/scale),x(2025.2),y(f(2025.2)/scale),GREEN,2.7)
        for t,v,k in series[key]:
            a.dot(x(t),y(v/scale),NAVY,4.8)
        a.text(300*i+154,272,('FLOP','Days','TFLOP/s per peak site watt')[i],MUTED,'middle',14)
    return a.done()


def gw(v):
    return f'{v:.2f} GW' if v>=1 else f'{v*1000:.0f} MW'


def tr(vals,tag=''):
    return f'<tr class="{tag}">'+''.join(f'<td>{v}</td>' for v in vals)+'</tr>'


def build_section():
    series,mult,back=history()
    params,timeline,links,tests=projections(series,mult,match_scores())
    years=''.join(tr([r['quarter'],gw(r['direct_peak_site_GW']),gw(r['compute_peak_site_GW']),
                      gw(r['compute_90d_GW']),gw(r['compute_180d_GW'])]) for r in timeline[3::4])
    held=''.join(tr([r['held_out_year'],r['model'],f'{r["predicted_MW"]:.1f} MW',
                   f'{r["Epoch_MW"]:.1f} MW',f'{r["actual_over_fit"]:.2f}×']) for r in back)
    table=''
    for d in links[::3]:
        cells=[]
        for r in [v for v in links if v['AECI']==d['AECI']]:
            if r['quarter'].startswith('Q'):
                cells.append(f'<b>{r["quarter"]}</b><small>{r["direct_peak_site_GW"]:.2f} / {r["compute_peak_site_GW"]:.2f}</small>')
            else:
                cells.append('<span class="miss">Not by 2030</span>')
        table+=tr([f'{d["AECI"]:g}',escape(d['reference'])]+cells,
                  'extension' if d['AECI']>300 else 'anchor' if d['AECI']==300 else '')
    check=''
    for target in (250,300,450):
        group=[t for t in tests if t['target']==target and t['path']=='combined' and t['slope']==5]
        scored=[r for r in group if r['case']=='compute_fit' or (r['case']=='100_GW_IT_at_1.15' and r['software_multiple']==10)]
        assert len(scored)==4
        check+=tr([target,group[0]['quarter']]+[f'{r["score_test"]:.1f}' for r in scored])
    # Freeze the units and numeric claims in the accompanying narrative.
    assert round(timeline[-1]['direct_peak_site_GW'],2)==4.35 and round(timeline[-1]['compute_peak_site_GW'],2)==15.93
    assert round(mult['complete_throughput'],2)==1.58
    html=(D/'pages.in').read_text(encoding='utf-8')
    for key,val in [('RUNPLOT',power_plot(series,timeline)),('SPLIT',components(series)),('YEARLY',years),
                    ('HELD',held),('BYSCORE',table),('SCORETEST',check)]:
        html=html.replace('@'+key+'@',val)
    return html,json.dumps(dict(params=params,quarters={r['quarter']:r['direct_peak_site_GW'] for r in timeline}))
