"""Exploratory one-year historical prediction audit. No simulation is used here."""
from collections import defaultdict
from history import clean,save,START,END

def run():
    cells=clean('cells')
    records=defaultdict(dict)
    for row in cells:
        key=(row['group'],row['technology'])
        if key[1]=='(not on chart)':continue
        v=records[key]
        year=row['year']
        v[year]=max(v.get(year,0),row['efficiency_pct'])
    # On historical information, compute each year's type-specific gains.
    advances={}
    for key,d in records.items():
        best=0
        steps={}
        for y,e in sorted(d.items()):
            if e>best:
                steps[y]=round(min(e-best,2),5) if best else .5
                best=e
        advances[key]=steps
    out=[]
    for y in range(START,END+1):
        # Only tracks known before year y are selectable. No future-activity restriction.
        visible={key:{t:g for t,g in d.items() if t<y} for key,d in advances.items() if min(d)<y}
        target={k:int(y in advances[k]) for k in visible}
        rankers={'Uniform':{k:0 for k in visible},
                 'Previous gain':{k:(d[max(d)] if max(d)>=START else .5) for k,d in visible.items()},
                 'Recent frequency':{k:sum(t>=y-3 for t in d) for k,d in visible.items()}}
        for label,scores in rankers.items():
            # Expected hits of selecting three, with fractional weight at tied cutoff.
            cutoff=sorted(scores.values(),reverse=True)[2]
            partial=(3-sum(z>cutoff for z in scores.values()))/sum(z==cutoff for z in scores.values())
            weights={k:(1 if z>cutoff else partial if z==cutoff else 0) for k,z in scores.items()}
            assert abs(sum(weights.values())-3)<1.e-8
            hits=sum(w*target[k] for k,w in weights.items())
            out.append(dict(year=y,rule=label,eligible=len(visible),new_highs=sum(target.values()),
                            selections=3,expected_hits=hits))
    save('hindcast.csv',out)
    for label in rankers:
        for lo,hi in [(2006,2015),(2016,2025)]:
            print(label,lo,hi,round(sum(r['expected_hits'] for r in out if lo<=r['year']<=hi and r['rule']==label),4),'/30')
if __name__=='__main__':run()
