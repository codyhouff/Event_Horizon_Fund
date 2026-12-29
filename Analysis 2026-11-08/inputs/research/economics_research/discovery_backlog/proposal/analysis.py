"""Rebuild the EIA replay, descriptive sources and experimental planning files.
Run with Python 3.10+ and the standard library. No network or participant data."""
import csv
import math
from datetime import datetime, timedelta
from pathlib import Path
from random import Random
from statistics import mean, NormalDist, variance
from collections import defaultdict

BASE = Path(__file__).resolve().parent
SOURCE = BASE.parents[2] / "datacenter_100GW/model/eia_hourly.csv"
RULES = [1,2,3,7,14,28]

def read(p):
    with p.open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))

def save(name,rows):
    with (BASE/name).open("w",encoding="utf-8",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator="\n")
        w.writeheader()
        for row in rows:
            w.writerow({k:round(x,8) if isinstance(x,float) else x for k,x in row.items()})

def replay(minimum=168):
    by_area=defaultdict(list)
    raw=read(SOURCE)
    for row in raw:
        by_area[row['region']].append(row)
    assert len(raw)==35040 and sorted(by_area)==['ERCO','MISO','PJM','SWPP']
    results, choices=[],[]
    missing=0
    for area,data in sorted(by_area.items()):
        times=[datetime.fromisoformat(r['utc_end'].replace('Z','+00:00')) for r in data]
        assert len(times)==8760 and all(b-a==timedelta(hours=1) for a,b in zip(times,times[1:]))
        y=[float(r['solar_mw'])+float(r['wind_mw']) if r['solar_mw'] and r['wind_mw'] else None
           for r in data]
        missing+=y.count(None)
        for b in range(16):
            windows=[]
            for week in range(3):
                start=28*24+(3*b+week)*168
                errors={d:[] for d in RULES}
                actual=[]
                for t in range(start,start+168):
                    lag=[y[t-24*j] for j in range(1,29)]
                    if y[t] is None or None in lag:
                        continue
                    actual.append(abs(y[t]))
                    for d in RULES:
                        errors[d].append(abs(y[t]-sum(lag[:d])/d))
                if len(actual)<minimum:
                    break
                assert sum(actual)>0
                windows.append((len(actual),{d:100*sum(errors[d])/sum(actual) for d in RULES},
                                data[start]['utc_end']))
            if len(windows)<3:
                continue
            (na,a,ta),(nb,bb,tb),(nc,c,tc)=windows
            order=sorted(RULES,key=lambda d:(a[d],d))
            for d in RULES:
                results.append(dict(area=area,block=b+1,A_start_utc_end=ta,B_start_utc_end=tb,
                                    C_start_utc_end=tc,n_A=na,n_B=nb,n_C=nc,
                                    lookback_days=d,screen_A=a[d],review_B=bb[d],audit_C=c[d]))
            for k in range(1,7):
                pool=order[:k]
                pick=min(pool,key=lambda d:(bb[d],d))
                best=min(pool,key=lambda d:(c[d],d))
                choices.append(dict(area=area,block=b+1,k=k,chosen_days=pick,hindsight_days=best,
                        chosen_loss=c[pick],hindsight_loss=c[best],initial_loss=c[order[0]],
                        total_audit_hours=nc,changed=int(pick!=order[0])))
    if minimum==168:
        save('weekly_scores.csv',results)
        save('selection_replay.csv',choices)
    summary=[]
    for area in ['Overall',*sorted(by_area)]:
        for k in range(1,7):
            sub=[r for r in choices if (area=='Overall' or r['area']==area) and r['k']==k]
            summary.append(dict(area=area,k=k,blocks=len(sub),selected=mean(r['chosen_loss'] for r in sub),
                hindsight=mean(r['hindsight_loss'] for r in sub),
                changed=sum(r['changed'] for r in sub),
                better=sum(r['chosen_loss']<r['initial_loss'] for r in sub),
                worse=sum(r['chosen_loss']>r['initial_loss'] for r in sub)))
    save('replay_summary.csv' if minimum==168 else 'partial_weeks.csv',summary)
    print('Missing raw hours',missing,'of',len(raw),'minimum matched hours in one week',
          min(r[f'n_{k}'] for r in results for k in 'ABC'))
    print('Audit hours',sum(r['total_audit_hours'] for r in choices if r['k']==1))
    for r in summary:
        if r['area']=='Overall' or r['k'] in (1,6):
            print(r['area'],r['k'],round(r['selected'],4),round(r['hindsight'],4),
                  r['changed'],r['better'],r['worse'])
    assert len(results)==len(choices) and len(results)%6==0
    assert all(choices[i]['hindsight_loss']<=choices[i]['chosen_loss']+1e-12 for i in range(len(choices)))
    assert all(choices[i]['hindsight_loss']<=choices[i-1]['hindsight_loss']+1e-12
               for i in range(1,len(choices)) if i%6)
    for k in [1,6]:
        part=[r for r in choices if r['k']==k]
        print('Hour weighted',k,sum(r['chosen_loss']*r['total_audit_hours'] for r in part)/
              sum(r['total_audit_hours'] for r in part))
    # Sensitivity to a second screening rule, combining two equal-weight weeks.
    groups=defaultdict(list)
    for r in results:
        groups[(r['area'],r['block'])].append(r)
    combined=[]
    for k in range(1,7):
        ac,pts,bpts=[],[],[]
        for values in groups.values():
            pool=sorted(values,key=lambda r:(r['screen_A'],r['lookback_days']))[:k]
            winner=min(pool,key=lambda r:(r['screen_A']+r['review_B'],r['lookback_days']))
            latest=min(pool,key=lambda r:(r['review_B'],r['lookback_days']))
            lo=min(r['audit_C'] for r in values)
            hi=max(r['audit_C'] for r in values)
            assert hi>lo
            ac.append(winner['audit_C'])
            pts.append(12*(hi-winner['audit_C'])/(hi-lo))
            bpts.append(12*(hi-latest['audit_C'])/(hi-lo))
        combined.append(dict(k=k,combined_loss=mean(ac),combined_points=mean(pts),
                             review_only_points=mean(bpts)))
    if minimum==168:
        save('combined_review.csv',combined)
        print('A+B selection sensitivity',combined)

def institutions():
    rows=read(BASE/'facilities.csv')
    for r in rows:
        req=int(r['requested'])
        award=int(r['allocated'])
        r.update(gap=req-award,share=round(100*award/req,4))
        print(r['facility'],r['period'],r['share'])
    save('allocations.csv',rows)
    print('Pressure ratio, Diamond',round((26211/15972)/(24252/16478)-1,4))

def power():
    # One independent owner, 8 rounds, permanent arm, endpoint averaged within owner.
    z=NormalDist().inv_cdf(.975)+NormalDist().inv_cdf(.80)
    grid=[]
    for rho in [.05,.2,.4]:
        for delta in [.05,.1,.15]:
            v=.25*(1+7*rho)/8
            per_arm=math.ceil(2*v*z*z/delta**2)
            assigned=math.ceil(per_arm/.9)*4
            grid.append(dict(icc=rho,effect_pp=delta*100,completers_per_arm=per_arm,
                          complete_total=4*per_arm,invite_total=assigned,
                          expected_cost_usd=assigned*30,
                          interaction_mde_pp=100*z*math.sqrt(4*v/per_arm)))
            print(grid[-1])
    save('power.csv',grid)
    # Beta-binomial check. Normal critical value and unpooled arm variance.
    rng=Random(28122026)
    n=next(r['completers_per_arm'] for r in grid if r['icc']==.2 and r['effect_pp']==10)
    trials=2500
    # Exact beta-binomial mass, then sample each participant's count directly.
    def count_law(p):
        a,b=p*4,(1-p)*4
        weights=[math.comb(8,k)*math.gamma(k+a)*math.gamma(8-k+b) for k in range(9)]
        return weights
    mc=[]
    for p in [.40,.50]:
        hits=0
        weights=[count_law(.4),count_law(p)]
        for _ in range(trials):
            x,y=[rng.choices(range(9),w,k=n) for w in weights]
            stat=(mean(y)-mean(x))/math.sqrt((variance(x)+variance(y))/n)
            hits+=abs(stat)>1.959964
        mc.append(dict(seed=28122026,trials=trials,per_arm=n,icc=.2,
                       p_fast=.4,p_slow=p,reject_fraction=hits/trials))
    print(mc)
    save('power_check.csv',mc)

def game():
    rows=[]
    for wait,w in [('early',4.5),('late',1.5)]:
        for alt in (0,1.5):
            # Payoffs in experimental points, signed cash relative to the lab.
            def payoff(f):
                p=min(1.,max(0.,(3-alt-f)/10))
                return (6+f-w)*p-.1
            best=max([i/4 for i in range(-16,13)],key=payoff)
            sent=payoff(best)>0
            p=(3-alt-best)/10 if sent else 0
            rows.append(dict(internal=wait,W=w,alternative=alt,
                        fee_to_lab=best if sent else None,offer=int(sent),
                        acceptance_per_assigned=p,lab_sponsors_per_assigned=p if best<0 and sent else 0,
                        lab_gain_over_fallback=max(0,payoff(best))))
    print(rows)
    save('model_cells.csv',rows)

if __name__=='__main__':
    replay()
    replay(84)
    institutions()
    power()
    game()

