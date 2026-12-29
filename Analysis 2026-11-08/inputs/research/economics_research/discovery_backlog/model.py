"""A posted-price model for one test and a fluid approximation for a ranked batch.
Only the facility data are observations. Economic parameters are illustrative.
Run with Python 3.10+ from any working directory. No downloads.
"""
from pathlib import Path
import csv
import math
from statistics import median

ROOT = Path(__file__).resolve().parent
# General user shifts from the aggregate footnote of the ALS 2027-1 table.
REQUESTED, ALLOCATED = 6442, 2005


def load(name):
    with (ROOT/name).open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))


def save(name, rows):
    with (ROOT/name).open('w', encoding='utf-8', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=rows[0].keys(), lineterminator='\n')
        writer.writeheader()
        for row in rows:
            writer.writerow({k:round(v, 7) if isinstance(v, float) else v for k,v in row.items()})


def offer(t, congestion=0., feedback=6., commercial=3., half_life=5.,
          open_value=1.5, internal=12., spread=10., setup=.1, allow_subsidy=True):
    """Choose the acceptance cutoff x in [0,spread]. On a tie, make no offer."""
    assert min(t, congestion, setup) >= 0 and min(half_life, spread) > 0
    private = internal * 2**(-t / half_life)
    outside = max(private, open_value, 0.)
    fallback = 'internal' if private > max(open_value,0.) else ('open' if open_value > 0 else 'park')
    v = commercial - congestion
    d = feedback + v - outside
    x = min(spread, max(0., d/2))
    if not allow_subsidy:
        x = min(x, max(0., v))
    gain = (d-x)*x/spread - setup
    active = gain > 1.e-12 and x > 0
    if not active:
        x = 0.
    fee = v-x if active else None
    joint = (d-x/2)*x/spread-setup if active else 0.
    full = min(spread, max(0.,d))
    full_gain = (d-full/2)*full/spread - setup
    return dict(delay=t, outside_cost=congestion, fallback=fallback, outside_value=outside,
                margin=d, offered=active, fee=fee, deal_rate=x/spread,
                lab_gain=gain if active else 0., joint_gain=joint,
                efficient_rate=full/spread if full_gain>0 else 0.,
                efficient_joint_gain=max(0.,full_gain))


def portfolio(name, size=2000, capacity=100, step=.1, **params):
    """Walk down a fixed priority order. Refill vacated positions immediately.
    A proposal is divisible in this fluid approximation. Only internal fallbacks
    join the queue. No spillovers between proposals or outside congestion feedback.
    """
    q = paid = licensed = free = public = parked = transfers = 0.
    for _ in range(round(size/step)):
        r = offer(q/capacity, **params)
        contracted = step*r['deal_rate']
        remaining = step-contracted
        f = r['fee'] or 0.
        transfers += contracted*f
        if f < -1.e-9:
            paid += contracted
        elif f > 1.e-9:
            licensed += contracted
        else:
            free += contracted
        if r['fallback']=='internal':
            q += remaining
        elif r['fallback']=='open':
            public += remaining
        else:
            parked += remaining
    assert math.isclose(q+paid+licensed+free+public+parked,size,abs_tol=1e-6)
    return dict(scenario=name, incoming=size, initial_work_years=size/capacity,
                internal=q, partner_pays=licensed, zero_fee=free, lab_pays=paid,
                public=public, parked=parked, new_work_years=q/capacity,
                expected_transfer_to_lab=transfers)


def auction(rival=None, benefit=6., fallback=3., rights=3., reserve=2.):
    """Vickrey illustration with a known value for the rights. A wins ties."""
    value = benefit - fallback + rights
    price = reserve if rival is None else max(reserve, rival)
    a_wins = value >= price
    return dict(bid_A=value, bid_B=rival, cost=reserve, winner=('A' if a_wins else
                ('B' if rival is not None and rival >= reserve else 'none')),
                cash_to_A=rights-price if a_wins else None,
                gain_A=value-price if a_wins else 0.,
                tests=int(value >= reserve or (rival is not None and rival >= reserve)))


def check():
    for t in (0,4,5,8,10,13,15,20):
        for congestion in (0,1.5,3.,6.):
            for feedback in (1.,6.,20.,30.):
                for allow in (True,False):
                    r = offer(t,congestion,feedback,allow_subsidy=allow)
                    assert r['joint_gain']+1e-8 >= r['lab_gain']
                    assert r['efficient_joint_gain']+1e-8 >= r['joint_gain']
                    assert 0 <= r['deal_rate'] <= 1
                    # Independently evaluate a dense grid of posted fees.
                    best = 0.
                    for j in range(-1400 if allow else 0, 401):
                        f = j/100
                        p = min(1., max(0.,(3.-congestion-f)/10.))
                        best = max(best,(feedback+f-r['outside_value'])*p-.1)
                    assert -1e-9 <= r['lab_gain']-best < 3e-6
    assert offer(0)['fee'] is None
    assert offer(10)['fee']==0
    assert offer(20)['fee']==-.75 and offer(20)['deal_rate']==.375
    assert not offer(20,6)['offered']
    assert all(offer(t,feedback=2.)['fee'] is None or offer(t,feedback=2.)['fee']>0
               for t in range(21))


if __name__ == '__main__':
    check()
    bids = [auction(), auction(5.)]
    assert [r['cash_to_A'] for r in bids] == [1.,-2.]
    assert [r['gain_A'] for r in bids] == [4.,1.]
    assert all(r['tests']==1 for r in bids)
    save('rival_bids.csv',bids)
    print('Model checks passed')
    rows = []
    for label,slope in [('independent',0.),('shared',.30)]:
        for t in range(401):
            rows.append({'case':label, **offer(t/20, slope*t/20)})
    save('figure_1.csv',rows)
    scenarios = {'Baseline':{}, 'No sponsorship':{'allow_subsidy':False},
                 'Low feedback':{'feedback':2.}, 'Outside cost +3':{'congestion':3.},
                 'Short lead':{'half_life':2.5}, 'Double internal capacity':{'capacity':200},
                 'No public return':{'open_value':0.}}
    samples = []
    for name, params in scenarios.items():
        r = portfolio(name,**params)
        finer = portfolio(name,step=.025,**params)
        assert max(abs(r[k]-finer[k]) for k in ['internal','partner_pays','lab_pays','public']) < .2
        samples.append(finer)
        print({k: round(v,3) if isinstance(v,float) else v for k,v in finer.items()})
    save('portfolio.csv',samples)
    for label in ('independent','shared'):
        active = [r for r in rows if r['case']==label and r['offered']]
        print(label, active[0]['delay'],active[-1]['delay'],max(active,key=lambda r:r['deal_rate']))
    print('No external congestion',offer(20),offer(20,allow_subsidy=False))
    facility = load('als_2027_1.csv')
    rates = [float(r['allocated_pct_of_requested']) for r in facility]
    assert len(rates)==len(set(r['beamline'] for r in facility))==19
    print('ALS, shifts short, aggregate %, median %, count under 25%',
          REQUESTED-ALLOCATED, ALLOCATED/REQUESTED*100, median(rates),sum(r<25 for r in rates))
    base = load('../backlog.csv')
    assert any(r['scenario']=='Fixed tests' and float(r['waiting'])==2000 for r in base)

