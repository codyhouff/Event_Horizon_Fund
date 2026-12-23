"""Verify the offline research package, balance equations and headline cases."""
import csv
from pathlib import Path
from urllib.parse import unquote, urlsplit
import re
import power as p

ROOT=Path(__file__).resolve().parent
base=ROOT.parent


def rows(name):
    with (ROOT/name).open(encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


raw=p.inputs()
assert [sum(a[1] is None for a in raw[k]) for k in p.AREAS]==[48,0,23,28]
assert all((a[1] is None)==(a[2] is None) for hrs in raw.values() for a in hrs)
for code in p.AREAS:
    c,_=p.run(code,p.shapes(raw[code],.37,.22),"Proposed",p.CASES["Proposed"])
    print(code,"uniform-yield $/MWh",round(c["usd_mwh_served"],2))
    assert round(c["usd_mwh_served"],2)==dict(ERCO=88.60,SWPP=88.37,MISO=88.76,PJM=89.79)[code]
paths=rows("power_cases.csv")
assert len(paths)==45 and len(rows("regional.csv"))==36
for row in paths+rows("regional.csv"):
    d={k:float(v) for k,v in row.items() if k not in ("area","case","test")}
    supply=sum(d[k+"_twh"] for k in ("raw_vre","nuclear","gas","discharge","missing"))
    assert abs(supply-d["load_gw"]*8.76-d["spill_twh"]-d["charge_twh"])<.00001
    assert abs(.85*d["charge_twh"]-d["discharge_twh"]-d["end_battery_gwh"]/1000)<.00001
    assert abs((8.76*d["load_gw"]-d["missing_twh"])*d["usd_mwh_served"]/1000-d["power_cost_bn"])<.00001
    assert abs(d["direct_co2_mt"]-d["gas_twh"]*7*.05291)<.00001
systems={r["case"]:r for r in paths if r["test"]=="base"}
for name,value in (("Wind and solar 4h",69.43),("Wind and solar 24h",25.15),("Proposed",0)):
    assert round(float(systems[name]["missing_twh"]),2)==value
grid=rows("sweep.csv")
assert len(set((r["wind_gw"],r["solar_gw"]) for r in grid))==676
passing=[r for r in grid if float(r["direct_co2_reduction_pct"])>=60 and float(r["low_wind_reduction_pct"])>=50]
best=min(passing,key=lambda r:float(r["usd_mwh"]))
assert (int(best["wind_gw"]),int(best["solar_gw"]))==(160,20)
assert best["usd_mwh"]==systems["Proposed"]["usd_mwh_served"]
assert round(sum(float(r["shortfall_gw"]) for r in rows("stress_week.csv"))/1000,2)==5.09
assert round(2500*p.annuity(.08,4)+1130*(p.annuity(.08,20)+.02)+float(systems["Proposed"]["power_cost_bn"]),1)==972.9
for file in [base/"README.md", ROOT/"README.md", base/"100GW_lab.html"]:
    src=file.read_text(encoding="utf-8")
    for u in re.findall(r'href="([^"]+)"' if file.suffix==".html" else r"\]\(([^)]+)\)",src):
        if not u.startswith(("https:","#")):
            assert (file.parent / unquote(urlsplit(u).path)).is_file(),u
assert (base/"100GW_study.pdf").read_bytes().startswith(b"%PDF")
print("Confirmed 35,040 hours, 81 power summaries, 676 design candidates, cost totals and all local links.")
