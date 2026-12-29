"""A common posted fee for a whole portfolio. Illustrative decisions, no observations.

All equivalent proposals arrive together. A distinct partner can take each tender.
Quantities are continuous expected masses. The original sequential benchmark in
../model.py is separate. Run directly with standard-library Python 3.10+.
"""
from dataclasses import dataclass, replace
from math import isclose, log, sqrt
from analysis import save


@dataclass(frozen=True)
class Batch:
    N: float = 2000
    K: float = 100
    life: float = 5
    R: float = 6
    V: float = 3
    alternative: float = 0
    C: float = 10
    k: float = .1
    public: float = 1.5
    initial: float = 12
    sponsor: bool = True

    def marginal(self, q):
        return max(self.public, self.initial*2**(-q/(self.K*self.life)))

    def kept(self, q):
        if not self.public:
            return q
        return min(q, self.K*self.life*log(self.initial/self.public, 2))

    def fallback(self, q):
        # Integral of the optimal fallback value of the next unplaced design.
        keep = self.kept(q)
        decay = log(2)/(self.life*self.K)
        return self.initial*(1-2**(-keep/(self.life*self.K)))/decay + self.public*(q-keep)


def solve(b):
    """Optimize invitations and a common fee. Break ties toward fewer offers."""
    assert min(b.N,b.K,b.life,b.C,b.k)>0 and 0<=b.public<=b.initial and b.initial>0
    v = b.V-b.alternative
    cap = b.C if b.sponsor else min(b.C,max(0.,v))
    # At a fixed volume z, choose cutoff x in [C*z/N, cap] minimizing x+k*C/x.
    # Thus marginal cost is x0+k*C/x0 up to z=N*x0/C, then 2*C*z/N.
    x0 = min(cap, sqrt(b.k*b.C))
    def slope(z):
        mc = x0+b.k*b.C/x0 if b.C*z<=b.N*x0 else 2*b.C*z/b.N
        return b.R+v-b.marginal(b.N-z)-mc
    z = 0.
    if cap>0 and slope(0)>1e-12:
        lo,hi = 0.,b.N*cap/b.C
        for _ in range(70):
            mid = (lo+hi)/2
            if slope(mid)>0:
                lo = mid
            else:
                hi = mid
        z = (lo+hi)/2
    x = max(x0,b.C*z/b.N) if z else 0.
    m = min(b.N,b.C*z/x) if z else 0.
    fee = v-x if z else None
    if z and abs(fee)<1.e-10:
        fee = 0.
    q = b.N-z
    internal = b.kept(q)
    lab = b.fallback(q)+z*(b.R+v-x)-b.k*m
    return dict(candidates=b.N, annual_slots=b.K, workload_years=b.N/b.K, half_life=b.life,
                benefit=b.R, rights=b.V, alternative=b.alternative, sponsorship=int(b.sponsor),
                invitations=m, fee_to_lab=fee, outside_now=z, internal=internal,
                released=q-internal, internal_years=internal/b.K, marginal=b.marginal(q),
                net_cash_to_lab=z*(fee or 0), lab_payoff=lab,
                partner_gain_over_alternative=z*x/2, lab_gain_over_no_contracts=lab-b.fallback(b.N))


def outcomes(r, years=5, rate=.2, launches=40):
    """External answers now, internal answers spread uniformly up to capacity.
    Any pass can launch in its test year. No crowd-out of other cohorts is modeled.
    """
    tested, used = r['outside_now'], 0.
    for t in range(1,years+1):
        tested = r['outside_now']+min(r['internal'],t*r['annual_slots'])
        passed = rate*tested
        used = min(used+launches,passed)
        assert 0<=used<=passed<=tested<=r['candidates']+1.e-7
        yield dict(case=r['case'], year=t, pass_rate=rate, launch_slots_per_year=launches,
                   tested_by_year=tested, cumulative_passes=passed, first_uses=used,
                   awaiting_launch=passed-used, still_untested=r['candidates']-tested)


def check(b,r):
    """Check against direct search over invitations and acceptance cutoffs."""
    z,m,f = r['outside_now'],r['invitations'],r['fee_to_lab']
    assert isclose(z+r['internal']+r['released'],b.N,abs_tol=1.e-8)
    assert 0<=z<=m+1.e-9 and m<=b.N and (b.sponsor or f is None or f>=0)
    if z:
        assert isclose(m*(b.V-b.alternative-f)/b.C,z,abs_tol=1.e-7)
    assert r['lab_gain_over_no_contracts']>=-1.e-7
    best = b.fallback(b.N)
    for i in range(1,201):
        offers = i*b.N/200
        for j in range(1,401):
            x = b.C*j/400
            signed = b.V-b.alternative-x
            if not b.sponsor and signed<0:
                continue
            accepted = offers*x/b.C
            gain = b.fallback(b.N-accepted)+accepted*(b.R+signed)-offers*b.k
            best = max(best,gain)
    assert -1.e-7<=r['lab_payoff']-best<.1,(b,r['lab_payoff'],best)


def main():
    b = Batch()
    cases = {'Baseline':{},'No cash sponsorship':dict(sponsor=False),
             'Double internal capacity':dict(K=200),'Busier partners':dict(alternative=1.5),
             'Little learning or retained value':dict(R=2),'Fast decay':dict(life=2.5),
             'Slow decay':dict(life=10),'Outside market shuts':dict(alternative=6),
             'One more slot per year':dict(K=101),'Half the candidates':dict(N=1000),
             'Half the candidates and twice the slots':dict(N=1000,K=200)}
    rows = []
    for case,params in cases.items():
        scenario = replace(b,**params)
        r = dict(case=case,**solve(scenario))
        check(scenario,r)
        rows.append(r)
        print(case,*[round(r[k],3) if r[k] is not None else 'skip' for k in
                     ('fee_to_lab','outside_now','internal','released','lab_payoff')])
    for n in (300,400,10000/7,2500):
        scenario = replace(b,N=n)
        check(scenario,solve(scenario))
    assert solve(replace(b,N=10000/7))['fee_to_lab']==0
    assert rows[0]['fee_to_lab']<0<rows[2]['fee_to_lab']
    assert rows[1]['fee_to_lab']==0 and isclose(rows[1]['outside_now'],600)
    assert rows[3]['fee_to_lab']<rows[0]['fee_to_lab'] and rows[3]['outside_now']<rows[0]['outside_now']
    assert rows[7]['fee_to_lab'] is None
    assert isclose(rows[6]['fee_to_lab'],rows[2]['fee_to_lab'])
    assert isclose(rows[9]['fee_to_lab'],rows[2]['fee_to_lab'])
    assert round(rows[10]['fee_to_lab'],2)==1.77
    assert solve(replace(b,N=20000/7,life=10))['fee_to_lab']==0
    shares = []
    a,c = rows[:2]
    for label,lab,partner in [('No outside contracts',a['lab_gain_over_no_contracts'],
                              a['partner_gain_over_alternative']),
                             ('Rights but no lab cash',a['lab_payoff']-c['lab_payoff'],
                              a['partner_gain_over_alternative']-c['partner_gain_over_alternative'])]:
        shares.append(dict(comparison=label,lab_gain=lab,partner_gain=partner,
                           joint_gain=lab+partner,partner_share=partner/(lab+partner)))
    assert [round(s['partner_share']*100,1) for s in shares]==[32.5,83.5]
    # Equation at the no-cash constraint, holding rights and latent costs fixed.
    extra = a['outside_now']-c['outside_now']
    assert isclose(extra,-b.N*a['fee_to_lab']/b.C)
    assert isclose(shares[1]['partner_gain'],
                   -a['fee_to_lab']*(c['outside_now']+extra/2))
    by_year = [o for r in rows[:4] for slots in (40,60) for o in outcomes(r,launches=slots)]
    y5 = {(d['case'],d['launch_slots_per_year']):d for d in by_year if d['year']==5}
    for j in (40,60):
        a,c = (y5[(r['case'],j)] for r in rows[:2])
        assert round(a['tested_by_year']-c['tested_by_year'])==102
        assert round(a['first_uses']-c['first_uses'])==(0 if j==40 else 20)
    curve = [solve(replace(b,N=n)) for n in range(100,2501,5)]
    assert all((r['fee_to_lab'] is None) == (r['invitations']==0) for r in curve)
    save('pipeline_scenarios.csv',rows)
    save('pipeline_gains.csv',shares)
    save('pipeline_curve.csv',curve)
    save('pipeline_use.csv',by_year)
    print('All optimization and launch checks passed.')


if __name__=='__main__':
    main()
