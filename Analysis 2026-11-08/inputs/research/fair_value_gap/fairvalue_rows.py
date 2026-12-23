"""Fair-value rows for the EHF Fair Value Gap chart.

Usage: python fairvalue_rows.py <step6_out.json> <owner2.py> <quotes.json> <out.json> [adjustments.json]

Keeps the adopted Nov 9 (Step 6) terminal values, re-prices them at the quoted prices, and writes
{rows, meta}. Fair value = expected Dec 31, 2030 value / 1.10^T (a normal 10%/yr market return).
Discount = 1 - price / fair value. "AI-2027 view" = the owner view in owner2.py (AI-2027 +/- ~1 year).
adjustments.json (optional) scales a stock's terminal values by a factor, with a note saying why,
and carries the report's "what changed" and "upcoming" bullets through to build_report.py.
Its "deals" key values a stock under a signed cash takeover at the deal price, paid at the expected
close and reinvested at the 10% market return until Dec 31, 2030; "bust" then shows the deal failing
in an AI bust (the stand-alone bust value) and the zone reads "Deal pending".
"""
import sys, json, datetime as dt
step6, owner2, qpath, out = sys.argv[1:5]
adj = json.load(open(sys.argv[5], encoding="utf-8")) if len(sys.argv) > 5 else {"factors": {}, "changes": [], "upcoming": []}
self_text = open(__file__, encoding="utf-8").read()
owner2_text = open(owner2, encoding="utf-8").read()
sys.argv = [owner2, step6]
exec(owner2_text.split("if __name__")[0])  # defines d, OV, pts, mult
q = json.load(open(qpath))
ts = max(v["time"] for v in q.values())
asof = dt.datetime.fromtimestamp(ts, dt.timezone(dt.timedelta(hours=-5)))
T = (dt.date(2030, 12, 31) - asof.date()).days / 365.25

def scale(k, f, price=True):
    r = d[k]; r["tv"] = {s: v * f for s, v in r["tv"].items()}
    r["ai_tv"] *= f; r["gw_tv"] *= f; r["etv"] *= f
    if price: r["price"] *= f

for k, v in q.items():  # split adjustment (SNDK 8-for-1)
    if v.get("nov9") and abs(v["nov9"] / d[k]["price"] - 1) > 0.3:
        scale(k, v["nov9"] / d[k]["price"])
for k, a in adj["factors"].items():
    scale(k, a["factor"], price=False)
deals = adj.get("deals", {})
for k, a in deals.items():  # cash takeover: deal price at close, then 10%/yr to Dec 31, 2030
    r = d[k]; r["deal_bust"] = r["tv"]["bust"]
    v = a["price"] * 1.10 ** ((dt.date(2030, 12, 31) - dt.date.fromisoformat(a["close"])).days / 365.25)
    r["tv"] = {s: v for s in r["tv"]}; r["ai_tv"] = r["gw_tv"] = r["etv"] = v

HOLD = ["NVDA", "META", "VRT", "MU", "NRG", "NVT", "CLS", "STRL"]
ACCT = ["TSM", "AVGO", "ASML", "ANET"]
CAND = ["CRDO", "MOD", "FN", "SNDK", "VST", "TLN", "GOOGL", "MSFT", "AMD"]
cagr = lambda m: (m ** (1 / T) - 1) * 100 if m > 0 else -100.0
rows = []
for k in d:
    nov9 = d[k]["price"]; px = q[k]["price"]; d[k]["price"] = px
    x = mult(k); p = pts(k)
    ov_tv = sum(w * max(p[s], 0) for s, w in OV) / 100
    fv_m = d[k]["etv"] / 1.10 ** T; fv_a = ov_tv / 1.10 ** T
    rm = cagr(x["E"])
    bust = (d[k]["deal_bust"] / px if k in deals else x["bust"]) - 1
    zone = ("Deal pending" if k in deals else "Can go to $0" if x["bust"] <= 0.01 else
            "Strong buy" if rm >= 18 else "Buy zone" if rm >= 12 else "Above max buy price")
    rows.append(dict(
        ticker=k, name=q[k]["name"],
        group="Holding" if k in HOLD else "In account" if k in ACCT else "Candidate" if k in CAND else "Other",
        price=round(px, 2), fv_model=round(fv_m, 2), fv_ai=round(fv_a, 2),
        disc_model=round((1 - px / fv_m) * 100, 1), disc_ai=round((1 - px / fv_a) * 100, 1),
        ret_model=round(rm, 1), ret_ai=round(cagr(x["OV"]), 1), bust=round(bust * 100, 0),
        since_nov9=round((px / nov9 - 1) * 100, 1),
        depth="Full model" if not d[k].get("method", "").startswith("Screen") else "Rough estimate",
        zone=zone,
        asof=asof.strftime("%b %d, %Y %I:%M %p ET").replace(" 0", " "),
    ))
rows.sort(key=lambda r: -r["disc_model"])
meta = [
    {"label": "Prices", "value": f"Yahoo Finance chart API, {rows[0]['asof']}"},
    {"label": "Forecasts", "value": "Adopted Step 6 terminal values from the Nov 9, 2026 analysis (step6_out.json), unchanged except for the adjustments listed here"},
    {"label": "Years to Dec 31, 2030", "value": f"{T:.3f}"},
    *({"label": f"{k} adjustment", "value": f"Terminal values x {a['factor']}. {a['note']}"} for k, a in adj["factors"].items()),
    *({"label": f"{k} deal", "value": f"Valued at the ${a['price']} cash deal price, closing about {a['close']}. {a['note']}"} for k, a in deals.items()),
    {"label": "fairvalue_rows.py", "value": self_text, "type": "code", "lang": "python"},
    {"label": "owner2.py (AI-2027 view weights)", "value": owner2_text, "type": "code", "lang": "python"},
]
json.dump({"rows": rows, "meta": meta, "adjustments": adj}, open(out, "w", encoding="utf-8"), indent=1)
print(len(rows), "rows; T =", round(T, 3), "; as of", rows[0]["asof"])
for r in rows[:5]: print(r)
