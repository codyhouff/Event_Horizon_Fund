"""Rebuild the local evidence tables using Python 3.10+ and the standard library."""
import csv
from collections import Counter
from pathlib import Path
from statistics import mean, median, quantiles

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
AECI = ROOT / 'AECI_data_graph'
LAB = ROOT / 'AI_companies' / 'data'
CAMPUS = ROOT / 'datacenter_100GW' / 'campuses'


def read(path):
    with path.open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))


def save(name, rows):
    with (HERE / name).open('w', newline='', encoding='utf-8') as f:
        out = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator='\n')
        out.writeheader()
        out.writerows(rows)


def priorities():
    papers = read(HERE / 'ranking.csv')
    cols = ['citation_reach', 'job_market_signal', 'feasibility']
    budgets = [sum(int(p[c]) for p in papers) for c in cols]
    assert budgets == [45, 35, 20] and len(papers) == 10
    assert sum(int(p['points']) for p in papers) == 100
    for i, p in enumerate(papers, 1):
        assert i == int(p['rank'])
        assert int(p['points']) == sum(int(p[c]) for c in cols)
        if i > 1:
            assert int(p['points']) < int(papers[i-2]['points'])
    results = []
    for label, weights in [('base', budgets), ('citation priority', [75, 15, 10]),
                           ('hiring priority', [20, 65, 15]), ('speed priority', [15, 15, 70])]:
        scores = [sum(w * int(p[c]) / b for w, c, b in zip(weights, cols, budgets))
                  for p in papers]
        assert abs(sum(scores) - 100) < 1e-8
        # Use main rank as a tiebreaker.
        order = sorted(range(len(papers)), key=lambda i: -round(scores[i], 8))
        for j, i in enumerate(order, 1):
            results.append(dict(priority=label, new_rank=j, paper=i+1,
                                score=round(scores[i], 4), title=papers[i]['title']))
        print(label, [i+1 for i in order[:5]])
    save('priorities.csv', results)


def timing():
    cases = read(AECI / 'AECI_reconstructed_cases.csv')
    assert Counter(r['family'] for r in cases) == {'constant': 108, 'rising': 108}
    result = []
    for start in [195, 220, 250, 275]:
        for family in ['rising', 'constant', 'pooled']:
            # Pair crossings WITHIN each case before taking any quantiles.
            gaps = [float(r['year_at_300']) - float(r[f'year_at_{start}'])
                    for r in cases if family == 'pooled' or r['family'] == family]
            assert min(gaps) >= 0
            q1, mid, q3 = quantiles(gaps, n=4, method='inclusive')
            assert abs(mid - median(gaps)) < 1e-8
            # Illustrative fluid queue. The scores only mark two scenario dates.
            result.append(dict(start_score=start, end_score=300, family=family, n=len(gaps),
                               q25_months=round(q1*12, 4), median_months=round(mid*12, 4),
                               q75_months=round(q3*12, 4), under_12_months=sum(x < 1 for x in gaps),
                               illustrative_stock_at_300=round(mid * (500-100), 2),
                               illustrative_drain_years_at_600=round(mid * (500-100)/100, 3)))
            if start == 220:
                print(result[-1])
    save('timing.csv', result)


def queue():
    # Expected project-equivalents. Existing work expires before annual intake.
    rows = []
    settings = [('Fixed tests', 500, 100, 0), ('Twice the tests', 500, 200, 0),
                ('Fewer eligible', 150, 100, 0), ('Tests keep up', 500, 500, 0),
                ('Old projects expire', 500, 100, .2)]
    for label, flow, k, expiry in settings:
        stock = 0
        for year in range(1, 6):
            obsolete = stock * expiry
            served = min(stock - obsolete + flow, k)
            stock += flow - obsolete - served
            rows.append(dict(scenario=label, year=year, eligible=flow, capacity=k,
                             expiry_rate=expiry, obsolete=round(obsolete, 4), tests=served,
                             waiting=round(stock, 4), workload_years_at_current_rate=round(stock/k, 4)))
    assert [r['waiting'] for r in rows if r['year'] == 5] == [2000, 1500, 250, 0, 1344.64]
    save('backlog.csv', rows)


def screening():
    # An ex-post teaching example only. The archive reuses forecast targets.
    data = read(AECI / 'AECI_backtest.csv')
    methods = 'two_slope exp_slope hyperbola constant pooled rising'.split()
    lookup = {(int(r['n']), int(r['wait'])): r for r in data}
    assert len(lookup) == len(data)
    for wait in (0, 90, 180):
        sample = [r for r in data if int(r['wait']) == wait]
        print('wait, rows, targets', wait, len(sample), len({r['target'] for r in sample}))
    output = []
    for n, wait in sorted(lookup):
        if wait != 180:
            continue
        short, middle, long = [lookup[n, w] for w in (0, 90, 180)]
        assert float(short['target']) < float(middle['target']) < float(long['target'])

        def err(row, method):
            return abs(float(row[method]) - float(row['actual']))

        order = sorted(methods, key=lambda m: err(short, m))
        best = min(methods, key=lambda m: err(long, m))
        for k in range(1, len(order)+1):
            winner = min(order[:k], key=lambda m: err(middle, m))
            output.append(dict(prefix_n=n, next_days=short['days'], middle_days=middle['days'],
                               final_days=long['days'], shortlist=k, selected=winner,
                               final_absolute_error=round(err(long, winner), 6), hindsight_best=best,
                               hindsight_short_rank=order.index(best)+1,
                               hindsight_error=round(err(long, best), 6)))
    for k in range(1, len(methods)+1):
        print('shortlist, final MAE', k, round(mean(r['final_absolute_error']
                                                   for r in output if r['shortlist'] == k), 4))
    save('screening.csv', output)


def audit():
    history = read(AECI / 'AECI_history.csv')
    tech = read(AECI / 'AECI_technology_benchmarks.csv')
    pairs = read(ROOT / 'datacenter_100GW/training/evidence/paired_models.csv')
    print('models', len(history), Counter(r['Date_basis'] for r in history))
    print('illustrations, scored', len(tech), sum(bool(r['Illustrative_AECI']) for r in tech))
    print('pairs, with power', len(pairs), sum(bool(r['peak_site_W']) for r in pairs))
    duration = read(LAB / 'duration.csv')
    assert abs(sum(float(r['task_share_pct']) for r in duration)-100) < .01
    print('weighted delegated success (%)', round(sum(float(r['task_share_pct'])
          * float(r['success_no_intervention_pct']) for r in duration) / 100, 4))
    print('task series', Counter(r['chart_series'] for r in read(LAB / 'openai_tasks.csv')))
    campuses = read(CAMPUS / 'campuses.csv')
    us = [r for r in campuses if r['country'] == 'United States']
    print('sites total, US, US status', len(campuses), len(us), Counter(r['status'] for r in us))
    print('US IT MW online, scheduled additions', *(round(sum(float(r[c]) for r in us), 2)
          for c in ['online_IT_MW', 'additional_IT_MW']))
    print('phase rows', Counter(r['type'] for r in read(CAMPUS / 'phases.csv')))
    print('site cost cases', [(r['review'], r['usdPerNetHour'])
          for r in read(ROOT / 'post_asi/compute/site_cases.csv') if r['gpuHours'] == '3'
          and r['rate'] == '0.1' and r['life'] == '4' and r['usdMwh'] == '70'
          and r['use'] == '0.8' and r['pue'] == '1.2'])


if __name__ == '__main__':
    priorities()
    timing()
    queue()
    screening()
    audit()
