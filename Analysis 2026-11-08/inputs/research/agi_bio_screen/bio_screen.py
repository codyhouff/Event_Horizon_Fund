"""AGI bio screen: score bio names and the current holdings on the same two views.

Usage (from this folder):
    python bio_screen.py bio_inputs_<date>.json quotes_<date>.json ../codex_final_review/data/step6_out.json out.json

Cautious model: 25% bear, 50% base, 25% bull (same as the 60).
AI-2027 view: owner2.py's weights over seven paths (bust 7.5, plateau 7.5, base 15, 1 year late 20,
AI-2027 on time 30, 1 year early 12.5, 100GW 7.5). For bio names, the in-between paths are filled
the same way owner2.py fills them, and the AI-bust paths depend on 'mode' (see the inputs file).
Holdings use the Nov 9 terminal values from step6_out.json at today's prices; NVDA keeps the
Nov 30 adjustment (x0.988).
"""
import sys, json, datetime as dt

inp = json.load(open(sys.argv[1], encoding="utf-8"))
quotes = json.load(open(sys.argv[2], encoding="utf-8"))
R = json.load(open(sys.argv[3], encoding="utf-8"))["R"]
out = sys.argv[4]

T = (dt.date(2030, 12, 31) - dt.date(2026, 12, 11)).days / 365.25
OV = [("bust", 7.5), ("plateau", 7.5), ("base", 15), ("late1", 20), ("ai", 30), ("early1", 12.5), ("gw", 7.5)]
cagr = lambda x: (x ** (1 / T) - 1) * 100 if x > 0 else -100.0
px = lambda t: quotes[t]["quote"]["regularMarketPrice"]


def score(price, paths, bear, base, bull, bad):
    e_tv = 0.25 * bear + 0.5 * base + 0.25 * bull
    ov_tv = sum(w * max(paths[s], 0) for s, w in OV) / 100
    return dict(price=price, e_tv=e_tv, ov_tv=ov_tv, E=cagr(e_tv / price), OV=cagr(ov_tv / price),
                AI27=cagr(paths["ai"] / price), bad=(bad / price - 1) * 100,
                aibust=(paths["bust"] / price - 1) * 100)


rows = {}
for t, s in inp["stocks"].items():
    v = s["tv"]
    e_tv = 0.25 * v["bear"] + 0.5 * v["base"] + 0.25 * v["bull"]
    if s["mode"] == "defensive":
        bust = plateau = 0.95 * e_tv
    else:
        bust, plateau = v["bear"], (v["bear"] + v["base"]) / 2
    paths = dict(bust=bust, plateau=plateau, base=v["base"], late1=v["base"] + (0.25 / 0.8) * (v["agi"] - v["base"]),
                 ai=v["agi"], early1=v["agi"] + (0.6 / 1.7) * (v["fast"] - v["agi"]), gw=v["fast"])
    rows[t] = dict(group="Bio", name=s["name"], kind=s["kind"], mode=s["mode"],
                   **score(px(t), paths, v["bear"], v["base"], v["bull"], v["bear"]))

ADJ = {"NVDA": 0.988}
HOLD = ["NVDA", "META", "VRT", "MU", "NRG", "NVT", "CLS", "STRL", "TSM", "ASML", "AVGO", "ANET", "MSFT", "GOOGL"]
for t in HOLD:
    if t not in quotes:
        continue
    r = R[t]; f = ADJ.get(t, 1.0); tv = r["tv"]; b = tv["base"] * f; a = r["ai_tv"] * f; g = r["gw_tv"] * f
    paths = dict(bust=tv["bust"] * f, plateau=tv["plateau"] * f, base=b, late1=b + (0.25 / 0.8) * (a - b), ai=a,
                 early1=a + (0.6 / 1.7) * (g - a), gw=g)
    pr = r["pr"]
    bear = tv["bear"] * f
    e_tv = (pr[0] * bear + pr[1] * b + pr[2] * tv["bull"] * f) / 100
    p = px(t)
    rows[t] = dict(group="Plan" if t in ("NVDA", "META", "VRT", "MU", "NRG", "NVT", "CLS", "STRL") else "Other",
                   name=t, kind="Current holding" if t not in ("MSFT", "GOOGL") else "Candidate (in the 60)",
                   mode="ai", price=p, e_tv=e_tv, ov_tv=sum(w * max(paths[s], 0) for s, w in OV) / 100,
                   E=cagr(e_tv / p), OV=cagr(sum(w * max(paths[s], 0) for s, w in OV) / 100 / p),
                   AI27=cagr(a / p), bad=(tv["bust"] * f / p - 1) * 100, aibust=(tv["bust"] * f / p - 1) * 100)

json.dump({"asof": inp["asof"], "T": T, "rows": rows}, open(out, "w", encoding="utf-8"), indent=1)
print(f"T = {T:.3f} years")
print(f"{'tk':8s} {'group':6s} {'price':>10s} {'E caut':>7s} {'AI-27 view':>10s} {'AI27 path':>9s} {'bad case':>8s} {'AI bust':>8s}  kind")
for t, r in sorted(rows.items(), key=lambda kv: -kv[1]["OV"]):
    print(f"{t:8s} {r['group']:6s} {r['price']:10.2f} {r['E']:7.1f} {r['OV']:10.1f} {r['AI27']:9.1f} {r['bad']:8.0f} {r['aibust']:8.0f}  {r['kind']}")
