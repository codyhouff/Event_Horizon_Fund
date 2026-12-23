"""Fetch live price + Nov 9 close for every ticker in step6_out.json from Yahoo's chart API.
Usage: python fetch_quotes.py <step6_out.json> <out.json>
"""
import sys, json, time, urllib.request, datetime as dt
step6, out = sys.argv[1], sys.argv[2]
tickers = list(json.load(open(step6))['R'].keys())
res = {}
for t in tickers:
    url = f"https://query1.finance.yahoo.com/v8/finance/chart/{t}?range=3mo&interval=1d"
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        j = json.loads(urllib.request.urlopen(req, timeout=20).read())
        r = j['chart']['result'][0]; m = r['meta']
        ts = r['timestamp']; cl = r['indicators']['quote'][0]['close']
        days = {dt.datetime.fromtimestamp(a, dt.timezone.utc).date().isoformat(): c for a, c in zip(ts, cl)}
        res[t] = dict(price=m['regularMarketPrice'], name=m.get('shortName'), chg=m.get('regularMarketChangePercent'),
                      nov9=days.get('2026-11-09'), hi52=m.get('fiftyTwoWeekHigh'), lo52=m.get('fiftyTwoWeekLow'),
                      time=m.get('regularMarketTime'))
    except Exception as e:
        res[t] = dict(error=str(e)[:120])
    time.sleep(0.25)
json.dump(res, open(out, 'w'), indent=1)
bad = [k for k, v in res.items() if 'error' in v]
print(len(res), 'fetched;', 'errors:', bad)
