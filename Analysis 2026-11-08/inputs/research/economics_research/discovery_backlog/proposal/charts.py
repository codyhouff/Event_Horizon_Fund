"""SVG figures. The replay and institutional plots describe historical data.
The contract and sample plots visualize assumptions."""
import sys
from pathlib import Path
from analysis import BASE, read, save
sys.path.insert(0,str(BASE.parent))
from figures import start, label, point, line, GREY, TEAL, RUST, NAVY, GRID


def box(x,y,w,h,c):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}"/>'

def finish(name,a):
    (BASE/f'{name}.svg').write_text('\n'.join(a+['</svg>']),encoding='utf-8')

def heading(h,tag,title):
    return start(h,title)+[label(10,24,tag,15,TEAL,700),label(10,60,title,25,NAVY,700)]

def replay_plot():
    a=heading(388,'HISTORICAL REPLAY    /    56 THREE-WEEK CASES','The best option improves. The chosen option can get worse.')
    r=read(BASE/'replay_summary.csv')[:6]
    ab=read(BASE/'combined_review.csv')
    x=lambda i:75+123*i
    y=lambda z:317-(z-26)*33
    for v in range(26,33,2):
        a+=[line(74,y(v),710,y(v)),label(60,y(v)+5,str(v)+'%',16,GREY,500,'end')]
    a.append(label(12,91,'Mean error on the third week, lower is better',16,GREY,500))
    for j,(rs,key,c,legend) in enumerate([(r,'hindsight',GREY,'Hindsight'),(ab,'combined_loss',TEAL,'Both weeks'),(r,'selected',RUST,'Week B only')]):
        vals=[float(d[key]) for d in rs]
        for i in range(5):
            a.append(line(x(i),y(vals[i]),x(i+1),y(vals[i+1]),c,3.6,'7 5' if j==0 else ''))
        for i,z in enumerate(vals):
            a.append(point(x(i),y(z),c,5.5))
        a += [label(720,y(vals[-1])-3,legend,17,c,700),label(720,y(vals[-1])+18,f'{vals[-1]:.2f}%',17,c,600)]
    for i in range(6):
        a.append(label(x(i),343,str(i+1),17,NAVY,600,'middle'))
    a+=[label(383,375,'Number of finalists after the first week',17,GREY,600,'middle')]
    finish('selection',a)

def allocation_plot():
    a=heading(321,'OBSERVED    /    PUBLIC FACILITY REPORTS','Equipment time awarded per 100 shifts requested')
    rows=read(BASE/'allocations.csv')
    for i,row in enumerate(rows):
        y=99+42*i
        v=float(row['share'])
        a+=[label(11,y+6,row['facility']+'  '+row['period'],18,NAVY,600),
            box(201,y-10,446,20,'#ebf1f4'),box(201,y-10,4.46*v,20,TEAL if i<3 else '#456580'),
            label(665,y+6,f'{v:.1f}%',19,NAVY,700),
            label(865,y+6,f"{int(row['allocated']):,} / {int(row['requested']):,}",16,GREY,500,'end')]
    a.append(label(11,311,'Periods, equipment and user eligibility differ. Each row has its own denominator.',16,GREY))
    finish('allocation',a)

def contract_plot():
    a=heading(324,'MODEL    /    ILLUSTRATIVE POINTS','A worse fallback can turn a licensing fee into sponsorship')
    a+=[label(11,93,'Lab’s own report',16,GREY,600),label(334,93,'Lab pays',16,RUST,600,'end'),
        label(438,93,'Partner pays',16,TEAL,600),label(864,93,'Deal rate',16,GREY,600,'end')]
    cells=read(BASE/'model_cells.csv')
    a+=[line(386,106,386,275,NAVY,1.5)]
    for j,i in enumerate([0,2,1,3]):
        y=127+42*j
        r=cells[i]
        fee=float(r['fee_to_lab'])
        color=TEAL if fee>0 else RUST
        a+=[label(11,y+6,('Early' if r['internal']=='early' else 'Late')+
                  ('  ·  available tester' if i%2==0 else '  ·  busy tester'),16,NAVY,600),
            label(864,y+6,f"{float(r['acceptance_per_assigned'])*100:.1f}%",18,NAVY,700,'end')]
        if fee:
            a+=[box(386+min(0,fee)*75,y-9,abs(fee)*75,18,color),
                label(386+fee*75+(10 if fee>0 else -10),y+6,f'{fee:+.2f}'.replace('-','−'),17,color,700,'start' if fee>0 else 'end')]
        else:
            a+=[point(386,y,GREY,5),label(402,y+5,'Free',16,GREY,600)]
        a+=[box(586,y-9,180,18,'#e8eff1'),box(586,y-9,float(r['acceptance_per_assigned'])*450,18,NAVY)]
    a+=[line(10,190,864,190),label(10,306,'Fixed-value benchmark only. Actual choices and delivery rates remain unobserved.',16,GREY)]
    finish('payment',a)

def power_plot():
    a=heading(311,'DESIGN    /    80% POWER AT A TWO-SIDED 5% LEVEL','Small effects change the budget dramatically')
    r=[row for row in read(BASE/'power.csv') if row['icc']=='0.2']
    a += [label(10,100,'Effect size',16,GREY,600),label(185,100,'Participants budgeted across all four groups',16,GREY,600),
          label(861,100,'Direct cost',16,GREY,600,'end')]
    for i,row in enumerate(r):
        n=int(row['invite_total'])
        y=136+52*i
        a += [label(10,y+6,f"{float(row['effect_pp']):.0f} points",18,NAVY,600),box(185,y-13,n*.212,26,TEAL if i==1 else '#496a80'),
              label(196+n*.212,y+6,f'{n:,}',17,NAVY,700),
              label(861,y+6,'$'+format(int(row['expected_cost_usd']),','),18,NAVY,700,'end')]
    a += [label(10,291,'One planned two-group contrast. Eight decisions per person, correlation 0.20 and 10% attrition allowance.',16,GREY)]
    finish('power',a)

def strategy_plot():
    """Separate illustrations for one candidate and a fixed cohort, both hypothetical."""
    quotes=[r for r in read(BASE.parent/'figure_1.csv')
            if r['case']=='independent' and 5<=float(r['delay'])<=20]
    marks={int(float(r['delay'])):float(r['fee']) for r in quotes
           if float(r['delay']) in (5,10,15,20)}
    assert marks=={5:1.5,10:0,15:-.75,20:-.75}
    rows=[]
    for case,tests,slots in [('Current capacity',100,20),('More tests',400,20),('More of both',400,80)]:
        # Begin with projects that still need testing. Allow same-year launch.
        waiting=2000
        passed=used=0
        for yr in range(1,6):
            tested=min(waiting,tests)
            waiting-=tested
            passed+=tested*.2
            used+=min(passed-used,slots)
            rows.append(dict(case=case,year=yr,annual_tests=tests,annual_launch_slots=slots,
                             assumed_pass_rate=.2,untested=waiting,cumulative_passes=passed,
                             cumulative_first_uses=used,validated_awaiting_use=passed-used))
    save('deployment.csv',rows)
    outcomes=[r for r in rows if r['year']==5]
    assert [r['cumulative_first_uses'] for r in outcomes]==[100,100,400]
    a=start(390,'Illustrative scenarios for payment direction and commercial use of a fixed stock of 2,000 proposals.')
    a += [label(9,22,'A    ONE CANDIDATE',16,TEAL,700),
          label(445,22,'B    A BACKLOG OF 2,000 CANDIDATES',16,TEAL,700),
          label(9,55,'Who pays for the test?',22,NAVY,700),
          label(445,55,'Which designs reach first use?',22,NAVY,700),
          label(9,82,'Net payment to the AI lab, in model units',16,GREY),
          label(445,82,'Cumulative counts after five years',16,GREY),
          line(420,8,420,367,GRID)]
    X=lambda t:64+20*(t-5)
    Y=lambda f:232-77*f
    a += [box(64,101,300,131,'#e7f6f2'),box(64,232,300,87,'#fdf1ea')]
    for fee in (1.5,0,-.75):
        a += [line(64,Y(fee),364,Y(fee),GREY if fee==0 else GRID),
              label(55,Y(fee)+5,{1.5:'+1.50',0:'0',-.75:'−0.75'}[fee],15,GREY,500,'end')]
    coords=' '.join(f"{X(float(r['delay'])):.2f},{Y(float(r['fee'])):.2f}" for r in quotes)
    a.append(f'<polyline fill="none" stroke="{NAVY}" stroke-width="3.5" points="{coords}"/>')
    for t,fee in marks.items():
        a += [point(X(t),Y(fee),NAVY,5.5),label(X(t),344,str(t),16,GREY,600,'middle')]
    a += [label(189,143,'Partner pays lab',17,TEAL,600),label(78,272,'Lab pays partner',16,RUST,600),
          label(214,374,'Internal wait for a test (years)',16,GREY,600,'middle'),
          box(445,103,15,15,'#95bbcf'),label(468,116,'Passed testing',16,GREY,600),
          box(648,103,15,15,TEAL),label(671,116,'Reached first use',16,GREY,600)]
    for i,row in enumerate(outcomes):
        y=148+i*83
        a.append(label(445,y,f"{row['annual_tests']} tests and {row['annual_launch_slots']} launches per year",16,NAVY,600))
        for j,(key,color) in enumerate([('cumulative_passes','#95bbcf'),('cumulative_first_uses',TEAL)]):
            n=int(row[key])
            a += [box(445,y+10+20*j,n*.88,15,color),
                  label(454+n*.88,y+23+20*j,str(n),16,NAVY,700)]
    finish('strategy',a)


def pipeline_plot():
    """Same portfolio, pricing and launches as pipeline.py."""
    curve = [r for r in read(BASE/'pipeline_curve.csv') if 5<=float(r['workload_years'])<=20]
    at = {float(r['workload_years']):float(r['fee_to_lab']) for r in curve}
    y5 = {(r['case'],int(r['launch_slots_per_year'])):r
          for r in read(BASE/'pipeline_use.csv') if r['year']=='5'}
    def extra(key,slots=40):
        return round(float(y5['Baseline',slots][key])-float(y5['No cash sponsorship',slots][key]))
    changes=[extra('tested_by_year'),extra('cumulative_passes'),
             extra('first_uses'),extra('first_uses',60)]
    assert changes==[102,20,0,20]
    a = start(368,'Illustrative model. Cash changes direction at 14.3 years of initial workload. '
                  'At 20 years, allowing sponsorship adds 102 early tests and 20 passes, '
                  'but zero or 20 first uses depending on launch capacity.')
    a += [label(8,22,'A    PRICING THE PORTFOLIO',16,TEAL,700),
          label(453,22,'B    2,000 DESIGNS · 100 INTERNAL TESTS / YEAR',15,TEAL,700),
          label(8,55,'Who pays for outside testing?',22,NAVY,700),
          label(453,55,'What does sponsorship add?',22,NAVY,700),
          label(8,82,'Cash per accepted deal, in model units',16,GREY),
          label(453,82,'Extra outcomes by year five vs. rights alone',16,GREY),
          line(430,8,430,355,GRID)]
    X = lambda t:57+(t-5)*22
    Y = lambda f:240-f*72
    a += [box(57,99,330,141,'#e7f6f2'),box(57,240,330,60,'#fdf1ea')]
    for f in (1.5,1,.5,0,-.5):
        a += [line(57,Y(f),387,Y(f),GRID if f else NAVY),
              label(48,Y(f)+5,('+' if f>0 else '')+str(f).replace('-','−'),15,GREY,500,'end')]
    coords=' '.join(f'{X(t):.2f},{Y(f):.2f}' for t,f in at.items())
    a.append(f'<polyline fill="none" stroke="{NAVY}" stroke-width="3.5" points="{coords}"/>')
    for t in (5,10,15,20):
        a.append(label(X(t),323,str(t),16,GREY,600,'middle'))
    a += [label(202,126,'Partner pays lab',17,TEAL,700),
          label(70,279,'Lab pays partner',17,RUST,700),
          point(X(10),Y(at[10]),NAVY,5.5),label(X(10)+8,Y(at[10])-13,'+0.59',16,NAVY,700),
          point(X(20),Y(at[20]),NAVY,5.5),label(X(20)-7,Y(at[20])+19,'−0.51',16,NAVY,700,'end'),
          point(X(100/7),Y(0),TEAL,6),label(X(100/7)+8,226,'14.3 years',16,TEAL,700),
          label(222,353,'Initial workload in years',17,GREY,600,'middle')]
    for i,(txt,n) in enumerate(zip(['Tests completed','Tests passed','First uses at 40 launch slots per year',
                                    'First uses at 60 launch slots per year'],changes)):
        y=117+i*66
        a.append(label(453,y,txt,16,NAVY,600))
        if n:
            a += [box(453,y+10,n*3.37,16,NAVY if i<2 else TEAL),
                  label(462+n*3.37,y+24,'+'+str(n),17,NAVY,700)]
        else:
            a += [point(457,y+18,RUST,5),label(469,y+24,'0',17,RUST,700)]
    finish('pipeline',a)


if __name__=='__main__':
    replay_plot()
    allocation_plot()
    contract_plot()
    power_plot()
    strategy_plot()
    pipeline_plot()

