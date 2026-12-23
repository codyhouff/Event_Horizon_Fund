"""Rebuild the AECI training study with Python 3.10+ and WeasyPrint."""
from pathlib import Path
from math import exp, log, isclose
from html import escape
import csv
import re
import json

HERE = Path(__file__).resolve().parent
GRAPH = HERE.parents[1] / "AECI_data_graph"
URL = {
    "trend": "https://epoch.ai/trends",
    "pow": "https://epoch.ai/publications/power-demands-of-frontier-ai-training",
    "epoch": "https://epoch.ai/data/ai-models-documentation/downloads",
    "est": "https://epoch.ai/data/ai-models-documentation/estimation",
    "gpt": "https://epoch.ai/models/gpt-6-astra",
    "site": "https://www.anthropic.com/research/measuring-capabilities-pacing-frontier",
    "paper": "https://www.anthropic.com/research/working-papers/2026-04/recursive-self-improvement-and-the-pace-of-ai-progress.pdf",
    "ho": "https://epoch.ai/gradient-updates/the-least-understood-driver-of-ai-progress",
    "groku": "https://epoch.ai/data-insights/grok-4-training-resources",
    "msft": "https://microsoft.ai/news/frontier-pre-training-at-microsoft-ai/",
    "llama": "https://huggingface.co/meta-llama/Llama-3.1-405B/blob/main/README.md",
    "deeps": "https://arxiv.org/abs/2412.19437",
    "tnet": "https://epoch.ai/files/limits_to_distributed_training.pdf#page=1",
    "gpt5": "https://epoch.ai/models/gpt-5",
    "ds4": "https://epoch.ai/models/deepseek-v4-pro",
    "data": "https://epoch.ai/data/notable_ai_models.csv"
}
PATHS = ("combined", "moderate", "linear")
DAYS, LOAD, PUE = 120, 0.90, 1.15
START, SCORE, BUDGET, GROWTH = 2026.857, 186.3, 3e26, 4
EFF, GAIN = 0.5, 1.35  # useful TFLOP per IT joule and annual multiplier


def read(file):
    with file.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def write(file, rows):
    with (HERE / file).open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)


def number(x):
    return float(f"{x:.7g}")


def quarter_end(q):
    return int(q[-4:]) + int(q[1]) / 4


def case(q, start_flop=BUDGET, growth=GROWTH):
    t = quarter_end(q) - START
    flop = start_flop * growth**t
    eff = EFF * GAIN**t
    per_gw = 1e9 * LOAD * DAYS * 86400 * eff * 1e12
    gw = flop / per_gw
    meter = gw * LOAD * PUE
    twh = meter * DAYS * 24 / 1000
    assert isclose(twh * 3.6e15 * eff * 1e12 / PUE, flop)
    return dict(run_FLOP=number(flop), TFLOP_per_IT_J=number(eff),
                installed_IT_GW=number(gw), average_meter_GW=number(meter),
                run_meter_TWh=number(twh), FLOP_per_rated_GW=number(per_gw))


def diagnostic(score, q, gw, slope=5):
    t = quarter_end(q) - START
    raw = case(q)["FLOP_per_rated_GW"] * gw / BUDGET
    residual = exp(((score - SCORE)/slope - log(raw))/t)
    points = SCORE + slope * (log(raw)+t*log(10))
    assert abs(SCORE+slope*(log(raw)+t*log(residual))-score) < 1e-5
    return number(residual), number(points)


def historical():
    idx = {r["label"]:r for r in read(GRAPH/"data"/"figure2.csv")}
    assert float(idx["Internal model Nov 2026"]["y"]) == SCORE
    assert float(idx["Internal model Nov 2026"]["x"]) == START
    data = []
    for row in read(HERE / "runs.csv"):
        f = idx.get(row["Figure2_label"], {})
        assert not row["Figure2_label"] or f
        h = row["Hours"] or row["Assumed_hours_if_missing"]
        mw = row["Epoch_peak_facility_MW"]
        gwh = float(mw)*0.75*float(h)/1000 if h and mw else None
        eff = float(row["FLOP"])*1.08 / (gwh*3.6e12*1e12) if gwh else None
        data.append(dict(**row, AECI=f.get("y",""), Figure2_decimal_year=f.get("x",""),
                         illustrative_site_GWh=number(gwh) if gwh else "",
                         indicative_TFLOP_per_IT_J=number(eff) if eff else ""))
    write("history.csv",data)
    byname = {d["Model"]:d for d in data}
    pairs = []
    for a,b in [("GPT-4 (Jun 2023)", "GPT-5"), ("GPT-5","GPT-6 Astra"),
                ("GPT-4 (Jun 2023)", "GPT-6 Astra"), ("Claude 2","Claude 3.7 Sonnet"),
                ("Claude 3.5 Sonnet","Claude 3.7 Sonnet")]:
        x,y = byname[a],byname[b]
        dt = float(y["Figure2_decimal_year"])-float(x["Figure2_decimal_year"])
        ds = float(y["AECI"])-float(x["AECI"])
        ratio = float(y["FLOP"])/float(x["FLOP"])
        row = dict(first=a, last=b, years=round(dt,3), AECI_gain=round(ds,1),
                   points_per_year=number(ds/dt), FLOP_multiple=number(ratio),
                   FLOP_growth_per_year=number(ratio**(1/dt)))
        for slope in (4,5,6):
            row["annual_residual_slope_"+str(slope)] = number(exp((ds/slope-log(ratio))/dt))
        pairs.append(row)
    write("pairs.csv",pairs)
    return data


def paths(quarters):
    milestones = read(GRAPH / "AECI_crossings.csv")
    rows, stress = [], []
    for m in milestones:
        s = float(m["AECI"])
        if s <= SCORE:
            continue
        for p in PATHS:
            q = m[p+"_first_month_or_quarter"]
            check = next((r["Quarter"] for r in quarters if float(r[p.title()])>=s), "Not by 2030")
            assert q == check
            d = dict(AECI=s, reference=m["Reference"], path=p, quarter=q,
                     extrapolated_above_300="yes" if s>300 else "no")
            if q.startswith("Q"):
                d.update(case(q), IT_GW_start_1e26=case(q,1e26)["installed_IT_GW"],
                         IT_GW_start_1e27=case(q,1e27)["installed_IT_GW"],
                         IT_GW_5x_growth=case(q,growth=5)["installed_IT_GW"])
                for gw in (1,10,100):
                    for beta in (4,5,6):
                        a,score = diagnostic(s,q,gw,beta)
                        stress.append(dict(AECI=s,path=p,quarter=q,IT_GW=gw,
                                           points_per_ln_FLOP=beta,required_annual_residual=a,
                                           diagnostic_score_at_10x_annual_residual=score))
            rows.append(d)
    write("scenarios.csv",rows)
    write("sensitivity.csv",stress)
    return rows


def showgw(n):
    if n >= 1000:
        return (f"{n/1000:,.1f}" if n>=100000 else f"{n/1000:,.2f}")+" TW"
    return f"{n*1000:.0f} MW" if n<1 else f"{n:.2f} GW"


def level_row(s, label, values):
    tag = ' class="extension"' if s>300 else (' class="anchor"' if s==300 else '')
    return f"<tr{tag}>"+cells([f"{s:g}",escape(label)]+values)+"</tr>\n"


def forecast_chart(quarters, anchors):
    """Stack the fund's quarterly scores above an independent physical budget."""
    colors = dict(combined="#006c5b", moderate="#a54714", linear="#275bb0")
    left, right = 94, 782
    times = [quarter_end(r["Quarter"]) for r in quarters]
    def x(t):
        return left+(t-2027)*(right-left)/4
    def score_y(s):
        return 203-(s-150)*168/500
    def power_y(gw):
        return 436-log(gw/0.08)*126/log(6.5/0.08)
    svg = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 482" width="900" height="482" role="img" aria-labelledby="forecast-title" font-family="Segoe UI, Arial, sans-serif" font-size="15" fill="#163648">',
           '<title id="forecast-title">When each fund forecast reaches 300 AECI and the IT power budget for a single 120-day run in that quarter</title>',
           '<rect width="900" height="482" fill="white"/>']
    def line(x1,y1,x2,y2,color="#d5e0e4",weight=1,dash="none"):
        svg.append(f'<line x1="{x1:.2f}" x2="{x2:.2f}" y1="{y1:.2f}" y2="{y2:.2f}" stroke="{color}" stroke-width="{weight}" stroke-dasharray="{dash}"/>')
    def label(xx,yy,txt,anchor="start",color="#36596c",bold=400):
        svg.append(f'<text x="{xx:.2f}" y="{yy:.2f}" text-anchor="{anchor}" fill="{color}" font-weight="{bold}">{escape(txt)}</text>')
    def dot(xx,yy,r,col):
        svg.append(f'<circle cx="{xx:.2f}" cy="{yy:.2f}" r="{r}" fill="{col}" stroke="white" stroke-width="1.5"/>')
    def trace(ys,col):
        points = " ".join(f"{x(t):.2f},{yy:.2f}" for t,yy in zip(times,ys))
        svg.append(f'<polyline points="{points}" stroke="{col}" fill="none" stroke-width="3" stroke-linejoin="round"/>')
        for t,yy in zip(times,ys):
            dot(x(t),yy,3.6,col)
    label(left,22,"AECI forecast by quarter",bold=700)
    label(right,22,"First quarter at or above 300 marked on each path","end")
    label(left,292,"Installed IT power for one run  ·  log scale",bold=700)
    for year in range(2027,2031):
        for lo,hi in [(35,203),(310,436)]:
            line(x(year),lo,x(year),hi)
        label(x(year+0.5),461,str(year),"middle",bold=700)
    for v in (200,300,450,600):
        col="#18394b" if v==300 else "#d5e0e4"
        line(left,score_y(v),right,score_y(v),col,1.5 if v==300 else 1,"5 4" if v==300 else "none")
        label(left-12,score_y(v)+5,str(v),"end",bold=700 if v==300 else 400)
    for v in (0.1,0.3,1,3,6):
        line(left,power_y(v),right,power_y(v))
        label(left-12,power_y(v)+5,f"{v:g} GW","end")
    power = [case(r["Quarter"])["installed_IT_GW"] for r in quarters]
    trace([power_y(v) for v in power],"#153649")
    label(right+10,power_y(power[-1])+5,showgw(power[-1]),bold=700)
    for d in anchors:
        path, q = d["path"], d["quarter"]
        col = colors[path]
        scores = [float(r[path.title()]) for r in quarters]
        trace([score_y(s) for s in scores],col)
        label(right+10,score_y(scores[-1])+5,path.title(),color=col,bold=700)
        index = times.index(quarter_end(q))
        xx, yy = x(times[index]), score_y(scores[index])
        gy = power_y(d["installed_IT_GW"])
        line(xx,yy,xx,213,col,1.5,"4 4")
        line(xx,302,xx,gy,col,1.5,"4 4")
        dot(xx,yy,6.5,col)
        dot(xx,gy,6.5,col)
        label(xx,229,path.title(),"middle",col,700)
        label(xx,248,q,"middle",col,500)
        label(xx,267,showgw(power[index]),"middle",col,700)
    svg.append("</svg>")
    (HERE/"power_to_450.svg").write_text("\n".join(svg), encoding="utf-8")
    return "".join(svg)


def fixed_rate_chart():
    """One logarithmic vertical scale across all three first-crossing scenarios."""
    left, right, top, bottom = 91, 766, 53, 341
    base = BUDGET/(DAYS*86400*LOAD*EFF*1e21)
    growth = log(GROWTH/GAIN)
    years_to_100 = log(100/base)/growth
    def x(s):
        return left+(s-195)*(right-left)/255
    def y(power):
        return bottom-(log(power,10)+1.25)*(bottom-top)/7.25
    svg = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 397" width="900" height="397" role="img" aria-labelledby="caption" font-family="Segoe UI, Arial, sans-serif" font-size="15" fill="#163648">',
           '<title id="caption">Constant-rate sensitivity only. AECI at 100 GW under three fixed rates.</title>']
    def line(x1,y1,x2,y2,color,weight=1,dash=""):
        svg.append(f'<line x1="{x1:.2f}" x2="{x2:.2f}" y1="{y1:.2f}" y2="{y2:.2f}" stroke="{color}" stroke-width="{weight}" stroke-dasharray="{dash or "none"}"/>')
    def label(xx,yy,text,anchor="start",color="#345769",bold=400):
        svg.append(f'<text x="{xx:.2f}" y="{yy:.2f}" text-anchor="{anchor}" fill="{color}" font-weight="{bold}">{escape(text)}</text>')
    svg.append(f'<rect x="{x(300)}" y="{top}" width="{right-x(300)}" height="{bottom-top}" fill="#fdf5e9"/>')
    label(left,31,"Constant-rate test  ·  IT power on a log scale","start","#153649",700)
    label(right,31,"Extrapolation above 300","end","#96511d",600)
    for v in (195,250,300,345,375,400,450):
        line(x(v),top,x(v),bottom,"#b87332" if v==300 else "#d3dfe2")
        label(x(v),364,str(v),"middle")
    label((left+right)/2,390,"AECI at first crossing","middle","#153649",600)
    for i,name in enumerate(("100 MW","1 GW","10 GW","100 GW","1 TW","10 TW","100 TW","1,000 TW")):
        h=y(10**(i-1))
        line(left,h,right,h,"#18394b" if i==3 else "#d3dfe2",2 if i==3 else 1,"6 4" if i==3 else "")
        label(left-10,h+5,name,"end","#153649",700 if i==3 else 400)
    for rate,col,offset in ((32,"#076d61",8), (5*log(200),"#2e5fba",-8), (5*log(40),"#ac4a1d",8)):
        def power(s):
            return base*exp(growth*(s-SCORE)/rate)
        line(left,y(power(195)),right,y(power(450)),col,3.5)
        cross=SCORE+rate*years_to_100
        svg.append(f'<circle cx="{x(cross):.2f}" cy="{y(100):.2f}" r="5" fill="{col}" stroke="white" stroke-width="1.5"/>')
        label(x(cross)+offset,y(100)+22,f"{cross:.0f}","start" if offset>0 else "end",col,700)
        label(right+10,y(power(450))+5,f"{rate:.3g} pts/yr","start",col,700)
    svg.append("</svg>")
    (HERE/"constant_rate_power.svg").write_text("\n".join(svg), encoding="utf-8")
    return "".join(svg)


def cells(vals):
    return "".join("<td>"+str(v)+"</td>" for v in vals)


def sci(x):
    m,n = f"{float(x):.2e}".split("e")
    return f"{float(m):g} × 10<sup>{int(n)}</sup>"


def crossing_table(selected):
    """Solve for first crossings under constant rates independently of the chart dates."""
    def estimate(s, g, a, b, pace=None):
        rate = b*log(g*a) if pace is None else pace
        dt = (s-SCORE)/rate
        y = START+dt
        flop = BUDGET*g**dt
        gw = flop/(DAYS*86400*LOAD*EFF*GAIN**dt*1e21)
        if pace is None:
            assert isclose(SCORE+b*log(flop/BUDGET*a**dt),s)
        assert isclose(SCORE+dt*rate,s)
        return dict(AECI=s, type="observed_pace_held" if pace else "log_sensitivity",
                    annual_run_multiple=g, annual_software_multiple="" if pace else a,
                    slope="" if pace else b, points_per_year=number(rate),
                    crossing_year=round(y, 8), quarter=f"Q{int((y-int(y))*4)+1} {int(y)}",
                    run_FLOP=number(flop), IT_GW=number(gw),
                    average_meter_GW=number(gw*LOAD*PUE),
                    site_TWh=number(gw*LOAD*PUE*DAYS*24/1000))
    rows, summary, table = [], [], ""
    for d in selected[::3]:
        s=d["AECI"]
        sample = [estimate(s,4,0,0,32)]
        sample.extend(estimate(s,g,a,b) for g in (2,3,4,5) for a in (3,10,50) for b in (4,5,6))
        rows.extend(sample)
        choices = [sample[0],estimate(s,4,50,5),estimate(s,4,10,5)]
        compact = dict(AECI=s, reference=d["reference"], extrapolated_above_300="yes" if s>300 else "no")
        for key,r in zip(("fast","intermediate","slower"), choices):
            for field in ("IT_GW","quarter","site_TWh"):
                compact[key+"_"+field]=r[field]
        summary.append(compact)
        table += level_row(s,d["reference"],[
            f'<b>{showgw(r["IT_GW"])}</b><small>{r["quarter"]}</small>' for r in choices])
    write("constant_rate_by_level.csv",summary)
    write("crossings_by_efficiency.csv",rows)
    assert len(summary)==12 and len(rows)==444
    assert isclose(next(r["slower_IT_GW"] for r in summary if r["AECI"]==300),52.01847,rel_tol=1e-5)
    assert summary[-1]["AECI"]==450 and isclose(summary[-1]["fast_IT_GW"],496.05823,rel_tol=1e-6)
    return table


# Spending shares across all final runs for each lab, from Denain and Wu (2026).
# Price ratio k is the cost of an other-research GW-day / one final-run GW-day.
SHARES = (("MiniMax",0.226), ("Z.ai",0.123), ("OpenAI",0.096))


def research_fleet():
    scenarios, lines = [], []
    for gw in (0.383, 1, 3.05, 10):
        for name, share in SHARES:
            for runs in (1,2,3):
                for k in (0.5,1,2):
                    final = gw * runs * DAYS / 365
                    other = final * (1 - share) / (share * k)
                    total = final + other
                    assert isclose(final / (final + k * other), share)
                    assert runs * DAYS <= 365
                    scenarios.append(dict(training_IT_GW=gw, days_per_run=DAYS,
                        run_equivalents=runs, historical_example=name,
                        final_spend_share=share, other_to_final_cost_per_GW_day=k,
                        final_IT_GW_annualized=number(final),
                        other_IT_GW_annualized=number(other),
                        all_RD_IT_GW_annualized=number(total),
                        concurrent_IT_GW_with_flat_other_jobs=number(other+gw),
                        annual_meter_TWh_if_same_load_and_PUE=number(total*LOAD*PUE*8.76)))
                    if gw == 0.383 and runs == k == 1:
                        lines.append("<tr>"+cells([name, f"{share:.1%}", showgw(total),
                            showgw(other+gw), showgw(2*total)])+"</tr>")
    assert len(lines) == 3 and len(scenarios) == 108
    write("research_fleet.csv",scenarios)
    return "".join(lines)


def build():
    from evidence.trend import build_section
    section,params = build_section()
    data = historical()
    quarters = read(GRAPH / "AECI_quarterly.csv")
    scenarios = paths(quarters)
    selected = [s for s in scenarios if s["AECI"]<=450]
    header = (HERE/"brief.in").read_text(encoding="utf-8")
    levels, dates, summary = "", {}, []
    anchors = [r for r in selected if r["AECI"]==300]
    # The discussion of 300, the fleet examples and the date labels refer to this snapshot.
    assert [r["quarter"] for r in anchors]==["Q2 2028","Q1 2029","Q2 2030"], "Refresh 300 AECI prose"
    assert [showgw(r["installed_IT_GW"]) for r in anchors]==["383 MW","865 MW","3.36 GW"], "Refresh power examples"
    for d in selected[::3]:
        s = d['AECI']
        group = [r for r in selected if r["AECI"]==s]
        dates[f'{s:g}']=[r['quarter'] for r in group]
        assert tuple(r["path"] for r in group)==PATHS
        compact = {k:d[k] for k in ("AECI","reference","extrapolated_above_300")}
        for r in group:
            p = r["path"]
            compact[p+"_quarter"] = r["quarter"]
            compact[p+"_IT_GW"] = r.get("installed_IT_GW","")
            compact[p+"_site_TWh"] = r.get("run_meter_TWh","")
        summary.append(compact)
        levels += level_row(s,d["reference"],[
            f'<b>{r["quarter"]}</b><small>{showgw(r["installed_IT_GW"])}</small>'
            if "installed_IT_GW" in r else '<span class="miss">Not by 2030</span>' for r in group])
    assert len(summary)==12 and sum(q=="Not by 2030" for row in dates.values() for q in row)==6
    write("AECI_power_by_level.csv",summary)
    samples = ""
    for r in data:
        mw = r["Epoch_peak_facility_MW"]
        gwh = r["illustrative_site_GWh"]
        samples += '<tr>'+cells([r['Publication'][:4],escape(r['Model']),r['AECI'] or '—',
            sci(r['FLOP']),f"{float(mw):.1f}" if mw else "—", f"{gwh:.1f}" if gwh else '—'])+'</tr>\n'
    table = ""
    for d in anchors:
        table += '<tr>'+cells([d["path"].title(),d["quarter"],sci(d["run_FLOP"]),showgw(d["installed_IT_GW"]),
               f'{d["run_meter_TWh"]:.2f}',showgw(d["IT_GW_start_1e26"])+' – '+showgw(d["IT_GW_start_1e27"])])+'</tr>'
    header = header.replace("@EVIDENCE@",section).replace("@FITS@",params)
    src = header.replace("@HISTORY@",samples).replace("@LEVELS@",levels).replace("@300@",table)
    src = src.replace("@CROSSINGS@",crossing_table(selected))
    src = src.replace("@FORECAST@",forecast_chart(quarters,anchors))
    src = src.replace("@POWERCHART@",fixed_rate_chart())
    src = src.replace("@FLEET@",research_fleet())
    rates = {(int(float(r["AECI"])),int(r["annual_run_multiple"])):r
             for r in read(HERE/"crossings_by_efficiency.csv")
             if float(r["AECI"]) in (300,450) and r["slope"]=="5" and r["annual_software_multiple"]=="10"}
    assert len(rates)==8
    lines = []
    for multiple in (2,3,4,5):
        values = [f"{multiple}×"]
        for target in (300,450):
            row = rates[target,multiple]
            values.extend([row["quarter"], showgw(float(row["IT_GW"])),
                           f'{float(row["site_TWh"]):,.1f}'])
        lines.append("<tr>"+cells(values)+"</tr>")
    src = src.replace("@RATES@", "".join(lines))
    src = src.replace("@DATES@",json.dumps(dates))
    for k,v in URL.items():
        src = src.replace("@"+k+"@",v)
    assert not re.search(r"@[A-Za-z0-9]+@",src)
    assert len(data)==15 and len(selected)==36 and len(scenarios)==36
    assert abs(case("Q2 2030")["installed_IT_GW"]-3.363)<0.001
    (HERE/"AECI_training.html").write_text(src,encoding="utf-8")
    from weasyprint import HTML
    doc=HTML(string=src, base_url=HERE.as_uri()+"/").render()
    print("Pages",len(doc.pages),"Rows",len(scenarios))
    assert len(doc.pages)==11, "Check print layout for page overflow"
    doc.write_pdf(HERE/"AECI_training.pdf")


if __name__=="__main__":
    build()
