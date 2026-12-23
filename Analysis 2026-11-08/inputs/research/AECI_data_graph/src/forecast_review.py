"""Refit the December 2026 Jones et al. grid to the 18 dots in Figure 2.

Run with Python 3.10+ and NumPy. All outputs are independent approximations.
The two published medians and colored envelopes stay in anthropic_figure2.json.
"""
import csv
import json
import numpy as np
from pathlib import Path
from itertools import product
D=Path(__file__).resolve().parents[1]
paper=json.loads((D/'data/anthropic_figure2.json').read_text())
pts=np.array(paper["dots"])
X,Y=pts.T
tc=2026+110/365
# Use midpoint quadrature for lambda. c=0 marks constant elasticity.
C=np.array([*product(.1+.9*(np.arange(36)+.5)/36,[.5,.75,.9],[0]),*product(.1+.9*(np.arange(12)+.5)/12,[.5,.75,.9],[4,6,8])])
la,s,c=C.T
rho=1-1/1.1
dl=np.log(5/2)
a=la*(np.log(2)+s*dl)
scale=np.where(c==0,1e15,c)
alpha=np.where(c==0,0,la/rho)

# Equations 10 and 25, with the constant and linear terms taken out of log research
# productivity. u is the score gain since the reference date, t is elapsed years.
def adj(t,u):
    z=rho*(u/scale+dl*t)
    return alpha*(np.log1p(s*np.expm1(np.clip(z,-65,65)))-s*z)

def calc(X,lv,b,hmax=.08):
    def rate(t,u):
        return np.exp(np.clip(lv+a*t+b*u+adj(t,u),-7,7))
    r=np.empty((len(X),)+np.shape(lv))
    for ids in [np.flatnonzero(X<=tc)[::-1],np.flatnonzero(X>tc)]:
        t=0;u=0
        for i in ids:
            d=X[i]-tc-t
            n=max(1,int(np.ceil(abs(d)/hmax)))
            h=d/n
            for j in range(n):
                k1=rate(t,u)
                k2=rate(t+h/2,u+k1*h/2)
                k3=rate(t+h/2,u+k2*h/2)
                k4=rate(t+h,u+k3*h)
                u=u+h*(k1+2*k2+2*k3+k4)/6
                t+=h
            r[i]=u
    return r

def fit(X,Y):
    # Damped Gauss-Newton with the intercept profiled out at each step.
    # All 216 cases are independent along the last axis. Bounds on trial rates
    # prevent overflow when an optimizer step runs into a singularity.
    t=(X-tc)[:,None]
    # Initial guess from a fitted exponential slope.
    rates=np.linspace(.001,1.3,1200)
    u=np.expm1(t*rates)/rates
    uavg=u.mean(0)
    m=((Y-Y.mean())@(u-uavg))/((u-uavg)**2).sum(0)
    i=(((u-uavg)*m-(Y-Y.mean())[:,None])**2).sum(0).argmin()
    u=u[:,[i]]*m[i]
    l=np.log(m[i])+t*(rates[i]-a)-adj(t,u)
    b=((u-u.mean())*l).sum(0)/np.sum((u-u.mean())**2)
    lv=l.mean(0)-b*u.mean()
    damping=np.full_like(a,.001)
    for j in range(26):
        fit=calc(X,lv+np.array([[0],[1e-5],[0]]),b+np.array([[0],[0],[1e-6]]))
        fit-=fit.mean(0)
        f=fit[:,0]
        res=(Y-Y.mean())[:,None]-f
        p=(fit[:,1]-f)*1e5;q=(fit[:,2]-f)*1e6
        A=(p*p).sum(0)*(1+damping)
        B=(p*q).sum(0)
        G=(q*q).sum(0)*(1+damping)
        P=(p*res).sum(0);Q=(q*res).sum(0)
        det=np.maximum(A*G-B*B,1e-14)
        d1=np.clip((G*P-B*Q)/det,-.25,.25)
        d2=np.clip((A*Q-B*P)/det,-.01,.01)
        y=calc(X,lv+d1,b+d2)
        rss=((y-y.mean(0)-(Y-Y.mean())[:,None])**2).sum(0)
        better=rss<(res*res).sum(0)
        lv+=d1*better;b+=d2*better
        damping=np.clip(damping*np.where(better,.3,8),1e-10,1e6)
    r=calc(X,lv,b)
    intercept=Y.mean()-r.mean(0)
    rmse=np.mean((Y[:,None]-intercept-r)**2,axis=0)**.5
    return lv,b,intercept,rmse

def times(lv,b,inter,scores):
    # Integrate date as a function of the target score to avoid blowing up in fast cases.
    def inverse(t,x):
        u=x-inter
        return np.exp(np.clip(-lv-a*t-b*u-adj(t,u),-50,5))
    t=np.zeros_like(inter)
    x=inter.copy()
    out=[]
    for goal in scores:
        n=max(1,int(np.ceil(np.abs(goal-x).max()/.5)))
        h=(goal-x)/n
        for i in range(n):
            k1=inverse(t,x)
            k2=inverse(t+h*k1/2,x+h/2)
            k3=inverse(t+h*k2/2,x+h/2)
            k4=inverse(t+h*k3,x+h)
            t+=h*(k1+2*k2+2*k3+k4)/6
            x+=h
        out.append(tc+t)
    return np.array(out)

def empirical(x,y):
    # Re-select the knot or growth rate on each training window.
    t=x-x[-1]
    base=np.column_stack([np.ones_like(t),t])
    knots=np.linspace(t[2],t[-3],1801)
    hinge=np.maximum(0,t[:,None]-knots)
    # Project hinges off the intercept and linear trend before searching.
    Q=np.linalg.qr(base)[0]
    h=hinge-Q@(Q.T@hinge)
    knot=knots[np.argmax((y@h)**2/(h*h).sum(0))]
    M=np.column_stack([base,np.maximum(0,t-knot)])
    A,B,C=np.linalg.lstsq(M,y,rcond=None)[0]
    rates=np.linspace(-1,2,3001)
    curves=np.expm1(t[:,None]*rates)
    curves[:,1000]=t
    z=curves-curves.mean(0)
    i=np.argmax((y@z)**2/(z*z).sum(0))
    k=rates[i]
    scale=y@z[:,i]/(z[:,i]@z[:,i])
    def two_slope(u):
        w=u-x[-1]
        return A+B*w+C*np.maximum(0,w-knot)
    def accelerating(u):
        w=u-x[-1]
        val=w if k==0 else np.expm1(w*k)
        return y.mean()+scale*(val-curves[:,i].mean())
    return {'two_slope':two_slope, 'exp_slope':accelerating}, (x[-1]+knot,B,B+C,k)


def reciprocal(x,y):
    # Restrict the pole to after the training sample. Refit intercept and scale
    # by least squares for each possible pole, using only the training window.
    dist=np.geomspace(.03,1000,6001)
    f=1/(dist-(x-x[-1])[:,None])
    z=f-f.mean(0)
    i=np.argmax((y@z)**2/(z*z).sum(0))
    slope=(y@z[:,i])/(z[:,i]@z[:,i])
    pole=x[-1]+dist[i]
    level=y.mean()-slope*f[:,i].mean()
    return level,slope,pole

def sample_checks():
    # The article and working paper have different sets of model snapshots.
    with (D/'data/figure2.csv').open(encoding='utf-8-sig') as stream:
        data=sorted(csv.DictReader(stream),key=lambda r:(float(r['x']),float(r['y'])))
    frontier=[]
    for row in data:
        if row['series']=='oai':
            continue
        pt=[float(row['x']),float(row['y'])]
        if not frontier or pt[1]>frontier[-1][1]:
            frontier.append(pt)
    datasets={'Paper':pts,'Paper excluding final dot':pts[:-1],
              'Article from Claude 3 Opus':np.array(frontier[1:]),'Article from Claude 2':np.array(frontier)}
    output=[]
    for label,points in datasets.items():
        x,y=points.T
        lv,b,inter,_=fit(x,y)
        dates=times(lv,b,inter,[300])[0]
        models,_=empirical(x,y)
        level,slope,pole=reciprocal(x,y)
        t=np.linspace(x[-1],2035,10001)
        output.append(dict(sample=label,n=len(x),first=x[0],last=x[-1],rising=np.median(dates[108:]),
                           pooled=np.median(dates),constant=np.median(dates[:108]),
                           hyperbola=pole-slope/(300-level),
                           **{k:np.interp(300,f(t),t) for k,f in models.items()}))
    return output

def backtest():
    rows=[]
    for n in range(8,len(X)):
        # Translate dates to keep the same offset to the reference point at each origin.
        shift=X[-1]-X[n-1]
        lv,b,inter,_=fit(X[:n]+shift,Y[:n])
        ys=np.arange(Y[n-1]-15,300.25,.25)
        dates=times(lv,b,inter,ys)-shift
        models,_=empirical(X[:n],Y[:n])
        level,slope,pole=reciprocal(X[:n],Y[:n])
        for wait in [0,90,180]:
            m=max(n,np.searchsorted(X,X[n-1]+wait/365))
            if m>=len(X):
                continue
            pred={key:f(X[m]) for key,f in models.items()}
            assert X[m]<pole
            pred['hyperbola']=level+slope/(pole-X[m])
            for key,arr in [('constant',dates[:,:108]),('pooled',dates),('rising',dates[:,108:])]:
                med=np.median(arr,axis=1)
                assert med[0]<=X[m]<med[-1]
                pred[key]=np.interp(X[m],med,ys)
            rows.append(dict(wait=wait,n=n,start=X[n-1],target=X[m],days=round((X[m]-X[n-1])*365),actual=Y[m],**pred))
    return rows

def save_csv(filename,rows):
    with (D/filename).open('w', newline='', encoding='utf-8-sig') as stream:
        writer=csv.DictWriter(stream,fieldnames=list(rows[0]))
        writer.writeheader()
        for row in rows:
            writer.writerow({k:round(v,7) if isinstance(v,float) else v for k,v in row.items()})


def sensitivity(dates):
    # Equal weight within each family. At an exact tie, take the midpoint of the two dates.
    order=np.argsort(dates)
    result=[]
    for rising in [0,25,50,75,100]:
        weights=np.where(order>=108,rising,100-rising)
        nonzero=weights>0
        times=dates[order][nonzero]
        cumulative=weights[nonzero].cumsum()
        half=cumulative[-1]//2
        i=np.searchsorted(cumulative,half)
        mid=(times[i]+times[i+1])/2 if cumulative[i]==half else times[i]
        result.append((rising,round(float(mid),6)))
    return result


def continuations(lv,b,inter,pooled):
    """Continue the same fitted cases in score space, never past a time singularity."""
    # The first extra vertex preserves the observed tangent at the join. Taper
    # the small digitization adjustment away over the first ten points.
    scores=np.r_[300.,300.25, np.arange(301.,651.)]
    dates=times(lv,b,inter,scores)
    groups={'rising':(slice(108,None),paper['rising']['median']),
            'pooled':(slice(None),pooled),
            'constant':(slice(108),paper['constant']['median'])}
    result={}
    for name,(part,curve) in groups.items():
        median=np.median(dates[:,part],axis=1)
        (t0,v0),(start,score)=curve[-2:]
        assert score==300
        years_per_point=(start-t0)/(score-v0)
        # Match the published 300 date. The shift is less than one day for both families.
        assert abs(median[0]-start)<1/365
        median+=start-median[0]
        d=scores-score
        taper=np.maximum(0,1-d/10)**2
        adjust=(years_per_point-(median[1]-start)/d[1])/taper[1]
        correction=adjust*d*taper
        assert np.max(abs(correction))<.5/365
        median+=correction
        assert np.all(np.diff(median)>0) and np.all(np.isfinite(median))
        assert abs((median[1]-start)/d[1]-years_per_point)<1e-9
        result[name]=np.column_stack((median,scores)).round(10).tolist()
        print(name,'450, 650:',np.interp([450,650],scores,median))
    return result


def main():
    assert len(X)==18 and np.all(np.diff(X)>0)
    lv,b,inter,rmse=fit(X,Y)
    scores=np.arange(185,300.01,.25)
    dates=times(lv,b,inter,scores)
    assert np.isfinite(dates).all() and (np.diff(dates,axis=0)>0).all()
    assert [sum(dates[-1,parts]<2029) for parts in [slice(108),slice(108,None)]]==[47,101]
    for name,part in [('constant',dates[:,:108]),('rising',dates[:,108:])]:
        x,y=np.array(paper[name]['median']).T
        delta=np.interp(x,np.median(part,axis=1),scores)-y
        assert np.max(abs(delta))<.7
        print(name,'max median discrepancy in plotted AECI',max(abs(delta)))
    mid=np.median(dates,axis=1)
    keep=np.flatnonzero(mid>=X[-1])
    pooled=np.column_stack([np.r_[X[-1],mid[keep]],np.r_[np.interp(X[-1],mid,scores),scores[keep]]])
    models,params=empirical(X,Y)
    level,slope,pole=reciprocal(X,Y)
    print('Hyperbola RMSE and Dec 2027',np.mean((level+slope/(pole-X)-Y)**2)**.5,level+slope/(pole-2028))
    print('Knot, slopes, exponential growth rate',params)
    for name,f in models.items():
        print(name,'RMSE',np.sqrt(np.mean((f(X)-Y)**2)),'Dec 2027',f(2028))
    # Invert a dense time grid to locate 300 on the exponential-slope fit.
    f=models['exp_slope']
    t=np.linspace(X[-1],2031,10001)
    tt=np.linspace(X[-1],np.interp(300,f(t),t),121)
    smooth=np.column_stack([tt,f(tt)])
    smooth[-1,1]=300
    weights=sensitivity(dates[-1])
    print('Family weights',weights)
    print('Quartiles at 300',np.percentile(dates[-1],[25,50,75]))
    print('Reconstruction vs end-2027',np.interp(2028,mid,scores))
    print('Exponential-slope date at 300',tt[-1])
    print('Within-sample RMSE ranges',[(min(r),max(r)) for r in np.split(rmse,2)])
    cases=[]
    for i,(lam,start,cap) in enumerate(C):
        cases.append(dict(family='rising' if cap else 'constant',lambda_value=lam,initial_elasticity=start,
                          c=cap or '',reference_score=inter[i],reference_slope=np.exp(lv[i]),b=b[i],rmse=rmse[i],
                          **{'year_at_'+str(v):dates[np.searchsorted(scores,v),i] for v in [195,220,250,275,300]}))
    rows=backtest()
    for wait in [0,90,180]:
        sample=[r for r in rows if r['wait']==wait]
        print('Minimum wait',wait,'n',len(sample),'MAE',
              {key:round(float(np.mean([abs(r[key]-r['actual']) for r in sample])),3)
               for key in ['two_slope','exp_slope','constant','pooled','rising','hyperbola']})
    save_csv('AECI_sample_checks.csv',sample_checks())
    save_csv('AECI_reconstructed_cases.csv',cases)
    save_csv('AECI_backtest.csv',rows)
    obj={'pooled':{'median':pooled.round(7).tolist()},'empirical':{'median':smooth.round(7).tolist()},
         'sensitivity':weights,'continuations':continuations(lv,b,inter,pooled.round(7))}
    (D/'data/forecast_review.json').write_text(json.dumps(obj,separators=(',',':'))+'\n',encoding='utf-8')


if __name__=='__main__':
    main()
