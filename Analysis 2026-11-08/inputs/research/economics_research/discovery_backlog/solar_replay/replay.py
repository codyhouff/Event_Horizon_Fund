"""Counterfactual solar roadmap replay. All prices, capacity and behavior are assumptions.
Rebuild with Python 3.10+, NumPy. See README.md for information sets and scope.
"""
import csv
from dataclasses import dataclass,asdict,replace
from itertools import combinations
import numpy as np
from history import BASE, save, START, END

SEED,RUNS=282006,1000
RESERVE=.25
RIGHTS,RETAIN=.40,.50
T=END-START+1

@dataclass(frozen=True)
class Case:
    name:str
    internal:int=3
    outside:int=4
    rivals:int=1
    feasible:float=.60
    lead:int=20
    rights_only:bool=False
    score:str='previous'
    add_year:int=0
    extra:int=0
    seed_gate:bool=False

CASES=[
    Case('Historical dates',internal=0,outside=0,rivals=0,lead=0),
    Case('In-house only',outside=0,rivals=0),
    Case('Sole bidder',rivals=0),
    Case('One rival'),
    Case('Three rivals',rivals=3),
    Case('Rights only',rights_only=True),
    Case('More outside slots',outside=8),
    Case('New in-house line',add_year=2009,extra=4),
    Case('Three-year limit',lead=3),
    Case('Three years and more slots',lead=3,outside=8),
    Case('Five-year limit',lead=5),
    Case('Ten-year limit',lead=10),
    Case('Slow replication',feasible=.25),
    Case('Perfect replication',feasible=1.),
    Case('Known step sizes',score='next'),
    Case('Equal scores',score='equal'),
    Case('Wait for first example',seed_gate=True),
    Case('Upper bound',internal=25,outside=0,rivals=0,feasible=1.),
]

def roadmap():
    with (BASE/'milestones.csv').open(encoding='utf-8') as f:
        records=list(csv.DictReader(f))
    labels=sorted(set((r['group'],r['technology']) for r in records))
    F=len(labels)
    J=max(int(r['step']) for r in records)
    shape=(F,J+1)
    year=np.full(shape,9999,int)
    gain=np.full(shape,.5)
    row=np.zeros(shape,int)
    new=np.zeros(F,bool)
    for r in records:
        i,j=labels.index((r['group'],r['technology'])),int(r['step'])-1
        year[i,j]=int(r['year'])
        row[i,j]=int(r['row'])
        if r['delta_pp']:
            gain[i,j]=min(2,float(r['delta_pp']))
        else:
            assert j==0
            new[i]=True
    assert F==25 and (year<9999).sum()==155 and np.all(np.diff(year,axis=1)>=0)
    return year,gain,row,new,labels

YEAR,GAIN,ROW,NEW,LABELS=roadmap()
F=YEAR.shape[0]
HISTORY=np.array([(YEAR<=t).sum() for t in range(START,END+1)])
TOTAL=int(HISTORY[-1])
PREV=np.roll(GAIN,1,axis=1)
PREV[:,0]=.5
INDEX=np.arange(F)[None,:]

def auction(bid,other,slots):
    """Ordered marginal bids, VCG payment as opportunity cost of displaced rival bids.
    'other' includes reserve bids. Ties favor rivals. Aggregate payments by bidder.
    """
    baseline=np.sort(other,axis=1)[:,::-1][:,:slots]
    won=(bid[:,:slots]>baseline[:,::-1]).sum(axis=1)
    price=(baseline*(np.arange(slots)[None,:]>=slots-won[:,None])).sum(axis=1)
    return won,price,baseline

def test_auction():
    rng=np.random.default_rng(55)
    for cap in [1,2,3,4,8]:
        a=np.sort(rng.random((24,cap)),axis=1)[:,::-1]
        b=np.c_[rng.random((24,5)),np.full((24,cap),RESERVE)]
        q,paid,other=auction(a,b,cap)
        for i in range(24):
            values=[a[i,:j].sum()+other[i,:cap-j].sum() for j in range(cap+1)]
            assert np.isclose(values[q[i]],max(values))
            assert np.isclose(a[i,:q[i]].sum()-paid[i],max(values)-values[0])
    # Verify that internal-first sorting attains the one-round optimum.
    v=np.array([.2, .8, 1.1, .4, 1.6, 1.2])
    choices=range(len(v))
    for k in range(3):
        for z in range(4):
            actual=max(v[list(a)].sum()+.9*v[list(b)].sum()
                       for a in combinations(choices,k)
                       for b in combinations(set(choices)-set(a),z))
            ordered=np.sort(v)[::-1]
            assert np.isclose(actual,ordered[:k].sum()+.9*ordered[k:k+z].sum())

def simulate(c,runs=RUNS,trace=False):
    assert c.internal+c.extra+c.outside<=F
    # Fixed random streams for all cases, including cases with no outside access.
    rng=np.random.default_rng(SEED)
    nxt=np.zeros((runs,F),int)
    cumul=np.zeros((runs,T),int)
    counters={k:np.zeros(runs) for k in ['internal','outside','early','cash','rights','gross_price',
                 'decision_payoff','paid_rounds','contract_rounds','rival_slots','total_slots_used']}
    timeline=[]
    actions=[]
    bytype=np.zeros((runs,F),int)
    step_years=np.zeros(runs,int)
    for t,y in enumerate(range(START,END+1)):
        # Passive availability at the yearly checkpoint. No charge or proprietary prize.
        prior=(YEAR<=y).sum(axis=1)
        nxt=np.maximum(nxt,prior[None,:])
        year=YEAR[INDEX,nxt]
        eligible=(year<=y+c.lead)
        if c.seed_gate:
            eligible &= ~(NEW[None,:] & (nxt==0))
        assert (year>y).all()
        if c.score=='previous':
            benefit=1+PREV[INDEX,nxt]
        elif c.score=='next':
            benefit=1+GAIN[INDEX,nxt]
        else:
            assert c.score=='equal'
            benefit=np.full(nxt.shape,1.5)
        val=np.where(eligible,c.feasible*benefit,0.)
        noise=rng.random(nxt.shape)
        draw=rng.random(nxt.shape)
        bids=rng.uniform(.1,1.2,(runs,12))
        rank=np.argsort(-(val+noise*1e-8),axis=1)
        place=np.argsort(rank,axis=1)
        k=c.internal+(c.extra if y>=c.add_year else 0)
        inside=(place<k)&eligible
        extval=np.take_along_axis(val,rank,axis=1)[:,k:k+c.outside]
        offer=extval*(RIGHTS+(0 if c.rights_only else RETAIN))
        other=np.c_[bids[:,:4*c.rivals],np.full((runs,c.outside),RESERVE)]
        won,price,market=auction(offer,other,c.outside)
        outside=(place>=k)&(place<k+won[:,None])&eligible
        assert np.array_equal(outside.sum(axis=1),won)
        assigned=inside|outside
        success=assigned&(draw<c.feasible)
        rights=RIGHTS*(val*outside).sum(axis=1)
        cash=rights-price
        lab=(val*inside).sum(axis=1)+RETAIN*(val*outside).sum(axis=1)+cash
        assert (lab+1.e-8>=(val*inside).sum(axis=1)).all()
        if c.rights_only:assert np.min(cash)>-1.e-8
        rival=((market>RESERVE)&(np.arange(c.outside)[None,:]<c.outside-won[:,None])).sum(axis=1)
        if trace:
            for f in np.flatnonzero(eligible[0]):
                j=nxt[0,f]
                actions.append(dict(scenario=c.name,run=1,year=y,group=LABELS[f][0],technology=LABELS[f][1],
                                    workbook_row=int(ROW[f,j]),original_year=int(year[0,f]),
                                    score=float(val[0,f]),choice='internal' if inside[0,f] else
                                    'partner' if outside[0,f] else 'wait',
                                    early_success=int(success[0,f])))
        count=success.sum(axis=1)
        step_years+=np.sum((year-y)*success,axis=1)
        bytype+=success
        nxt+=success
        cumul[:,t]=nxt.sum(axis=1)
        add=dict(internal=inside.sum(axis=1),outside=won,early=count,cash=cash,rights=rights,
                 gross_price=price,decision_payoff=lab/(1.05**t),paid_rounds=(cash< -1.e-9),
                 contract_rounds=(won>0),rival_slots=rival,total_slots_used=won+rival)
        for key,v in add.items():counters[key]+=v
        timeline.append(dict(case=c.name,year=y,history=int(HISTORY[t]),available=cumul[:,t].mean(),
                             low=np.quantile(cumul[:,t],.05),high=np.quantile(cumul[:,t],.95),
                             in_house=add['internal'].mean(),external=won.mean(),cash_to_lab=cash.mean(),
                             early_successes=count.mean(),rival_attempts=rival.mean()))
    assert (cumul>=HISTORY).all() and (cumul[:,-1]==TOTAL).all() and np.all(np.diff(cumul,axis=1)>=0)
    assert np.array_equal(step_years,(cumul-HISTORY).sum(axis=1))
    assert np.all(counters['early']<=TOTAL-HISTORY[0])
    metrics=dict(**counters,by2010=cumul[:,4],by2015=cumul[:,9],
                 mean_years_early=(cumul-HISTORY).sum(axis=1)/TOTAL,
                 half_year=START+np.argmax(cumul>=TOTAL/2,axis=1))
    means={k:float(np.mean(v)) for k,v in metrics.items()}
    out=dict(case=c.name,**means,**{k+'_'+q:float(np.quantile(metrics[k],p))
                 for k in ('by2010','mean_years_early','cash') for q,p in [('p05',.05),('p95',.95)]},
                 net_cash_per_outside=means['cash']/means['outside'] if means['outside'] else None)
    return out,timeline,actions,metrics,bytype.mean(axis=0)

def main():
    test_auction()
    data=[];timelines=[];actions=[];paths={};tech=[]
    for c in CASES:
        out,series,a,m,ty=simulate(c,trace=True)
        data.append(out)
        timelines.extend(series)
        actions.extend(a)
        paths[c.name]=m
        for (g,f),z in zip(LABELS,ty):
            tech.append(dict(case=c.name,group=g,technology=f,mean_early_successes=z))
        print(c.name,*[round(out[k],3) if out[k] is not None else '-' for k in
                        ('by2010','early','mean_years_early','outside','cash','net_cash_per_outside','decision_payoff')],flush=True)
    base=paths['One rival']
    assert np.all(paths['Historical dates']['mean_years_early']==0)
    assert np.all(paths['Three-year limit']['mean_years_early']<=3)
    assert np.all(paths['Upper bound']['mean_years_early']>=base['mean_years_early'])
    paired=[]
    for name,m in paths.items():
        for k in ('by2010','outside','cash','mean_years_early','decision_payoff'):
            d=m[k]-base[k]
            paired.append(dict(case=name,relative_to='One rival',outcome=k,mean=d.mean(),
                          p05=np.quantile(d,.05),p95=np.quantile(d,.95),simulation_se=d.std(ddof=1)/np.sqrt(RUNS)))
    save('settings.csv',[asdict(c) for c in CASES])
    save('scenarios.csv',data)
    save('annual.csv',timelines)
    save('first_run_choices.csv',actions)
    save('technology.csv',tech)
    save('paired.csv',paired)
    print('Optimization, payment, feasibility and accounting checks passed.')

if __name__=='__main__':
    main()
