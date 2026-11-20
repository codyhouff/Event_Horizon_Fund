"""Draw the fair-value charts as SVG and write the Markdown report.

Usage (from this folder):
    python build_report.py fair_value_2026-11-20.json "../../../Deployment Strategy/Fair Value Gap 2026-11-20.md"

Reads the rows written by fairvalue_rows.py. Writes fair_value_gap_focus.svg and
fair_value_gap_all.svg next to this script, and the report at the given path, with
image links relative to the report.
"""
import sys, os, json, datetime as dt

data_path, report_path = sys.argv[1], sys.argv[2]
here = os.path.dirname(os.path.abspath(__file__))
rows = json.load(open(data_path, encoding="utf-8"))["rows"]
asof = rows[0]["asof"]

# Plan rules: a normal market return is 10%/yr; never pay above the 12%/yr price; buy in full at 18%/yr.
MARKET, MAX_BUY, STRONG_BUY = 0.10, 0.12, 0.18
day = dt.datetime.strptime(" ".join(asof.split(" ")[:3]), "%b %d, %Y").date()
T = (dt.date(2030, 12, 31) - day).days / 365.25
BUY_LINE = (1 - ((1 + MARKET) / (1 + MAX_BUY)) ** T) * 100
STRONG_LINE = (1 - ((1 + MARKET) / (1 + STRONG_BUY)) ** T) * 100

# Light-mode chart palette (validated: blue/orange pass CVD and contrast checks on white).
C = dict(model="#2a78d6", ai="#eb6834", zone="#0ca30c", ink="#0b0b0b", ink2="#52514e",
         muted="#898781", grid="#e1e0d9", link="#c3c2b7", surface="#ffffff")
FONT = "Helvetica, Arial, sans-serif"


def text_w(s, size, bold=False):
    """Approximate rendered width of s in Helvetica/Arial at `size` px."""
    w = 0.0
    for ch in s:
        if ch.isupper(): w += 0.68
        elif ch.isdigit(): w += 0.56
        elif ch.islower(): w += 0.52
        elif ch in ".,:;|": w += 0.28
        elif ch == " ": w += 0.28
        elif ch == "%": w += 0.89
        elif ch in "*†": w += 0.45
        else: w += 0.58
    return w * size * (1.07 if bold else 1.0)


def esc(s):
    return str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def label(r):
    return r["ticker"] + ("*" if r["depth"] == "Rough estimate" else "") + ("†" if r["zone"] == "Can go to $0" else "")


def pct(v):
    return f"{v:.1f}%".replace("-", "−")


def chart(sel, title, W=660, row_h=22, fs=11, dot_r=5):
    """Dot plot: one row per stock, cautious-model and AI-2027 discounts, plan buy zones shaded."""
    sel = sorted(sel, key=lambda r: -r["disc_model"])
    small = fs - 0.5
    label_w = max(text_w(label(r), fs, True) for r in sel)
    val_w = max(max(text_w(pct(r["disc_model"]), fs) for r in sel), text_w("Cautious", small))
    left, right = label_w + 16, val_w + 14
    top, bottom = 66, 46
    plot_h = len(sel) * row_h
    H = top + plot_h + bottom
    vals = [v for r in sel for v in (r["disc_model"], r["disc_ai"])]
    lo = max(-50, (min(min(vals), -10) // 10) * 10)
    hi = -((-max(max(vals), STRONG_LINE + 10)) // 10) * 10
    x = lambda v: left + (max(lo, min(hi, v)) - lo) / (hi - lo) * (W - left - right)
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
         f'font-family="{FONT}" role="img" aria-label="{esc(title)}">',
         f'<rect x="0" y="0" width="{W}" height="{H}" fill="{C["surface"]}"/>']
    # Legend
    lx = left
    for col, txt in ((C["model"], "Cautious model"), (C["ai"], "AI-2027 view (±1 year)")):
        o.append(f'<circle cx="{lx + 5}" cy="12" r="5" fill="{col}"/>')
        o.append(f'<text x="{lx + 15}" y="12" dy="0.35em" font-size="{small}" fill="{C["ink2"]}">{esc(txt)}</text>')
        lx += 15 + text_w(txt, small) + 22
    o.append(f'<text x="{lx}" y="12" dy="0.35em" font-size="{small}" fill="{C["ink2"]}">'
             f'<tspan font-weight="700" fill="{C["ink"]}">Bold</tspan> = in your plan</text>')
    # Zones
    for a, b, long, short, op in ((lo, BUY_LINE, "Above max buy price", "Above max", 0),
                                  (BUY_LINE, STRONG_LINE, "Buy zone", "Buy", 0.07),
                                  (STRONG_LINE, hi, "Strong buy", "Strong", 0.15)):
        if b <= a: continue
        o.append(f'<rect x="{x(a):.1f}" y="{top - 6}" width="{x(b) - x(a):.1f}" height="{plot_h + 12}" '
                 f'fill="{C["zone"]}" fill-opacity="{op}"/>')
        room = x(b) - x(a) - 10
        t = long if text_w(long, small) <= room else short if text_w(short, small) <= room else ""
        if t:
            o.append(f'<text x="{x(a) + 6:.1f}" y="36" font-size="{small}" fill="{C["ink2"]}">{t}</text>')
    # Grid and ticks
    span = hi - lo
    step = 10 if (W - left - right) / (span / 10) >= 42 else 20
    v = lo
    while v <= hi:
        o.append(f'<line x1="{x(v):.1f}" x2="{x(v):.1f}" y1="{top - 6}" y2="{top + plot_h + 6}" stroke="{C["grid"]}" stroke-width="1"/>')
        o.append(f'<text x="{x(v):.1f}" y="{top + plot_h + 22}" text-anchor="middle" font-size="{small}" fill="{C["ink2"]}">{pct(v).replace(".0", "")}</text>')
        v += step
    o.append(f'<text x="{(left + W - right) / 2:.1f}" y="{H - 6}" text-anchor="middle" font-size="{small}" fill="{C["ink2"]}">Below fair value → cheaper</text>')
    # Reference lines
    for lv in (BUY_LINE, STRONG_LINE):
        o.append(f'<line x1="{x(lv):.1f}" x2="{x(lv):.1f}" y1="{top - 6}" y2="{top + plot_h + 6}" stroke="{C["muted"]}" stroke-width="1" stroke-dasharray="3 3"/>')
    if lo < 0 < hi:
        o.append(f'<line x1="{x(0):.1f}" x2="{x(0):.1f}" y1="{top - 6}" y2="{top + plot_h + 6}" stroke="{C["muted"]}" stroke-width="1.5"/>')
        o.append(f'<text x="{x(0):.1f}" y="54" text-anchor="middle" font-size="{small}" fill="{C["ink2"]}">Fair value</text>')
    o.append(f'<text x="{W - 2}" y="54" text-anchor="end" font-size="{small}" fill="{C["ink2"]}">Cautious</text>')
    # Rows
    for i, r in enumerate(sel):
        y = top + i * row_h + row_h / 2
        held = r["group"] == "Holding"
        o.append(f'<text x="{left - 12:.1f}" y="{y:.1f}" dy="0.35em" text-anchor="end" font-size="{fs}" '
                 f'font-weight="{700 if held else 400}" fill="{C["ink"] if held else C["ink2"]}">{esc(label(r))}</text>')
        o.append(f'<line x1="{x(r["disc_model"]):.1f}" x2="{x(r["disc_ai"]):.1f}" y1="{y:.1f}" y2="{y:.1f}" stroke="{C["link"]}" stroke-width="2"/>')
        for key, col in (("disc_ai", C["ai"]), ("disc_model", C["model"])):
            o.append(f'<circle cx="{x(r[key]):.1f}" cy="{y:.1f}" r="{dot_r}" fill="{col}" stroke="{C["surface"]}" stroke-width="{1.5 if dot_r < 5 else 2}"/>')
        o.append(f'<text x="{W - 2}" y="{y:.1f}" dy="0.35em" text-anchor="end" font-size="{fs}" fill="{C["ink"]}">{pct(r["disc_model"])}</text>')
    o.append("</svg>")
    return "\n".join(o)


focus = [r for r in rows if r["group"] != "Other"]
svg_focus = os.path.join(here, "fair_value_gap_focus.svg")
svg_all = os.path.join(here, "fair_value_gap_all.svg")
open(svg_focus, "w", encoding="utf-8").write(chart(focus, "Discount to fair value: holdings and candidates"))
open(svg_all, "w", encoding="utf-8").write(chart(rows, "Discount to fair value: all 60 stocks", row_h=12, fs=9.5, dot_r=4))

# ---- Markdown report ----
rel = lambda p: os.path.relpath(p, os.path.dirname(os.path.abspath(report_path))).replace(os.sep, "/")
money = lambda v: f"${v:,.2f}"
held = sorted([r for r in rows if r["group"] == "Holding"], key=lambda r: -r["disc_model"])
strong = [r["ticker"] for r in held if r["zone"] == "Strong buy"]
buyz = [r["ticker"] for r in held if r["zone"] == "Buy zone"]
at_or_above = sorted([r["ticker"] for r in focus if r["disc_model"] <= 5], key=lambda t: t)


def join(names):
    return names[0] if len(names) == 1 else ", ".join(names[:-1]) + " and " + names[-1]


def table(sel, full=True):
    sel = sorted(sel, key=lambda r: -r["disc_model"])
    if full:
        out = ["| Stock | Price | Fair value, cautious | Below fair value | Fair value, AI-2027 | Below fair value | Return a year, cautious | Return a year, AI-2027 | Bust | Zone |",
               "|---|---:|---:|---:|---:|---:|---:|---:|---:|---|"]
        for r in sel:
            out.append(f"| {label(r)} | {money(r['price'])} | {money(r['fv_model'])} | {pct(r['disc_model'])} | {money(r['fv_ai'])} | "
                       f"{pct(r['disc_ai'])} | {pct(r['ret_model'])} | {pct(r['ret_ai'])} | {r['bust']:.0f}% | {r['zone']} |".replace("-", "−").replace("Can go to $0", "Can go to $0"))
    else:
        out = ["| Stock | Price | Below fair value, cautious | Below fair value, AI-2027 | Return a year, cautious | Return a year, AI-2027 | Bust | Zone |",
               "|---|---:|---:|---:|---:|---:|---:|---|"]
        for r in sel:
            out.append(f"| {label(r)} | {money(r['price'])} | {pct(r['disc_model'])} | {pct(r['disc_ai'])} | {pct(r['ret_model'])} | "
                       f"{pct(r['ret_ai'])} | {r['bust']:.0f}% | {r['zone']} |".replace("-", "−"))
    return "\n".join(out)


md = f"""# EHF Fair Value Gap

**Prices as of {asof}.** The 2030 forecasts are from the Nov 9 analysis; only prices have changed.

Your {len(held)} plan holdings trade between **{pct(min(r['disc_model'] for r in held))}** and **{pct(max(r['disc_model'] for r in held))}** below fair value on the cautious model, and **{len(strong)}** of them are past the strong-buy line ({join(strong)}). {join(buyz)} {"sits" if len(buyz) == 1 else "sit"} in the buy zone. Among the holdings and candidates, {join(at_or_above)} {"is" if len(at_or_above) == 1 else "are"} at or above fair value.

![Discount to fair value: holdings and candidates]({rel(svg_focus)})

## How to read the chart

- **Fair value** is the price at which owning a stock until the end of 2030 would earn a normal 10% a year, given our expected 2030 value. Each dot shows how far today's price sits below it, so further right is cheaper.
- **Blue dot:** the cautious model. **Orange dot:** the AI-2027 view, which centers on AI-2027 arriving within about a year of on time. The gap between them shows how much a stock depends on AI-2027 being on time.
- **The shaded zones are your plan's buy rules on the cautious model.** The first dashed line is the max buy price, which earns 12% a year; never pay more. The second is the strong-buy price, which earns 18% a year; buy in full past it.
- **Bold** = in your plan. **\\*** = rough estimate, not fully modeled. **†** = can go to $0 in a bust.
- The number on the right is the cautious-model discount.

## Your plan holdings

{table(held)}

## Also in your account

{table([r for r in rows if r['group'] == 'In account'])}

## Candidates

{table([r for r in rows if r['group'] == 'Candidate'])}

<div style="page-break-before: always"></div>

## All 60 stocks

![Discount to fair value: all 60 stocks]({rel(svg_all)})

The other {sum(r['group'] == 'Other' for r in rows)} stocks in the universe:

{table([r for r in rows if r['group'] == 'Other'], full=False)}

## How the numbers are worked out

- **Expected 2030 value:** the probability-weighted value from the Nov 9 analysis, across the model's scenarios from an AI bust to a 100 GW buildout. Only prices have been updated since.
- **Cautious model:** the adopted model's own scenario weights. **AI-2027 view:** weights centered on AI-2027 arriving within about a year of on time.
- **Fair value:** the expected 2030 value, discounted at 10% for each year left until Dec 31, 2030 ({T:.2f} years from {day:%b %d, %Y}). **Below fair value:** 1 minus price divided by fair value.
- **Zone lines:** the max buy price sits {BUY_LINE:.1f}% below fair value and the strong-buy price {STRONG_LINE:.1f}% below, at this date.
- **Bust:** what the stock would be worth in 2030 if AI spending collapsed, compared with today's price.
- **NVDA:** its 2030 values are cut 20% for the CEO exit and investigation, then raised 4% for the Nov 17 report.
- **Rough estimates (\\*)** use a quick screen instead of the full model, so their numbers are less reliable. Stocks marked **†** lose everything in a bust, so the plan doesn't buy them however cheap they look.
- **Prices:** Yahoo Finance, {asof}. The scripts and data are in `{rel(here)}/`.
"""
open(report_path, "w", encoding="utf-8").write(md)
print("wrote", svg_focus, svg_all, report_path, sep="\n")
