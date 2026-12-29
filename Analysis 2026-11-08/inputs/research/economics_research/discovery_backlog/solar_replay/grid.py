"""Compute the dashboard choices. All scenarios use the same random draws."""
from itertools import product
import json
from replay import Case, simulate, test_auction, SEED, RUNS, BASE, HISTORY

def key(lead,outside,rivals,success,build,limit):
    return '-'.join(map(str,[lead,outside,rivals,success,build,limit]))

def main():
    test_auction()
    table={}
    annual_fields=['available','low','high']
    summary_fields=['early','mean_years_early','by2010','by2015','internal','outside','rival_slots',
        'cash','net_cash_per_outside','decision_payoff','mean_years_early_p05','mean_years_early_p95','total_slots_used']
    for lead,outside,rivals,success,build,limit in product([3,5,10,20],[0,4,8],[0,1,3],[25,60,100],[0,1],[0,1]):
        if not outside and (rivals or limit):
            continue
        code=key(lead,outside,rivals,success,build,limit)
        c=Case(code,lead=lead,outside=outside,rivals=rivals,feasible=success/100,
               add_year=2009 if build else 0,extra=4 if build else 0,rights_only=bool(limit))
        s,annual,_,_,_=simulate(c)
        result={k:round(s[k],6) if s[k] is not None else None for k in summary_fields}
        result.update({k:[round(a[k],3) for a in annual] for k in annual_fields})
        table[code]=result
        if len(table)%52==0:
            print('Processed',len(table),flush=True)
    assert len(table)==312
    with (BASE/'grid.json').open('w',encoding='utf8') as f:
        json.dump(dict(history=HISTORY.tolist(),count=RUNS,seed=SEED,results=table),f,separators=(',',':'),allow_nan=False)
if __name__=='__main__':
    main()
