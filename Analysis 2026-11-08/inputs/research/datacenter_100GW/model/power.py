"""100 GW screening model. Standard library only. All power is GW and each step is one hour."""
import csv
from datetime import datetime, timedelta
from pathlib import Path
from statistics import mean
from collections import defaultdict

ROOT = Path(__file__).resolve().parent
HOURS = 8760
LOAD = 100 * .90 * 1.15
PEAK = 120
# Regional shares are illustrative, not transmission rights. CF inputs are underwriting assumptions.
AREAS = {"ERCO": (.30, .40, .25), "SWPP": (.20, .42, .23),
         "MISO": (.25, .35, .20), "PJM": (.25, .32, .20)}
# Combined cycle, nuclear, wind, solar, battery discharge GW and useful duration.
CASES = {
    "Gas": (150, 0, 0, 0, 0, 0),
    "Proposed": (150, 0, 160, 20, 0, 0),
    "Proposed plus battery": (150, 0, 160, 20, 25, 4),
    "Hybrid": (150, 0, 90, 100, 25, 4),
    "No storage": (150, 0, 90, 100, 0, 0),
    "Firm clean mix": (110, 40, 70, 80, 20, 4),
    "Nuclear": (0, 150, 0, 0, 0, 0),
    "Wind and solar 4h": (0, 0, 200, 240, 115, 4),
    "Wind and solar 24h": (0, 0, 200, 240, 115, 24),
}
# Dollars per kW, fixed O&M per kW-year and financial life. Values explained in README.
COSTS = [(1600,16.23,30),(8255,163.40,40),(1712,34.57,25),(1484,23.60,25),(1521,41.84,15)]
GAS_HEAT = 7.0
GAS_CO2 = 52.91
PIPE_BTU = 1037


def annuity(rate, years):
    return rate / (1 - (1 + rate) ** -years) if rate else 1 / years


def write(filename, rows):
    with (ROOT / filename).open("w", encoding="utf-8", newline="") as f:
        out = csv.DictWriter(f, fieldnames=rows[0].keys(), lineterminator="\n")
        out.writeheader()
        out.writerows({k:round(v,6) if type(v) == float else v for k,v in row.items()} for row in rows)


def inputs():
    data = defaultdict(list)
    with (ROOT / "eia_hourly.csv").open(encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f):
            data[r["region"]].append((r["utc_end"],*[float(r[k]) if r[k] else None for k in ("wind_mw","solar_mw")]))
    assert set(data) == set(AREAS)
    for vals in data.values():
        assert len(vals)==HOURS
        dates = [datetime.strptime(r[0], "%Y-%m-%dT%H:%MZ") for r in vals]
        assert all(b-a==timedelta(hours=1) for a,b in zip(dates,dates[1:]))
    return data


def shapes(raw,cf_wind,cf_solar,zero=False):
    answer = []
    for j,cf in [(1,cf_wind),(2,cf_solar)]:
        obs=[r[j] for r in raw]
        filled=[]
        for h,v in enumerate(obs):
            if v is None:
                candidates=[obs[q] for q in (h-24,h+24,h-48,h+48) if 0<=q<HOURS and obs[q] is not None]
                v=mean(candidates)
            filled.append(v)
        factor=cf/mean(filled)
        answer.append([0 if zero and obs[h] is None else min(1,v*factor) for h,v in enumerate(filled)])
    return list(zip(*answer))


def run(area,profile,case,params,load=LOAD,availability=.90,gas_price=4,rate=.08):
    gas,nuclear,wind,solar,batt,duration=params
    state=0.0
    timeline=[]
    for w,s in profile:
        renewable=wind*w+solar*s
        nuke=min(nuclear*availability,load)
        net=load-nuke-renewable
        charge=min(max(0,-net),batt,max(0,batt*duration-state)/.85)
        discharge=min(max(0,net),batt,state)
        state += .85*charge-discharge
        cc=min(max(0,net-discharge),gas*availability)
        short=max(0,net-discharge-cc)
        spill=max(0,-net-charge)
        assert abs(load+charge+spill-(renewable+nuke+cc+discharge+short))<1e-7
        assert -.00001 <= state <= batt*duration+.00001
        timeline.append((renewable,nuke,discharge,charge,cc,short,state,spill))
    ren,nuc,out,into,thermal,unserved,_,curtailed=[sum(col)/1000 for col in zip(*timeline)]
    target=load*HOURS/1000
    assert abs(ren+nuc+thermal+out-into-curtailed+unserved-target)<1e-6
    capex=carrying=fixed=0
    for i,(gw,(cost,om,life)) in enumerate(zip(params[:5],COSTS)):
        cost *= max(1,duration/4) if i==4 else 1
        capex+=gw*cost/1000
        carrying+=gw*cost/1000*annuity(rate,life)
        fixed+=gw*om/1000
    carbon=thermal*GAS_HEAT*GAS_CO2/1000
    fuel_bcf_day=thermal*GAS_HEAT*1000/PIPE_BTU/365
    generation=carrying+fixed+(thermal*(GAS_HEAT*gas_price+3.49)+nuc*(2.62+8))/1000
    delivered=generation*1000/(target-unserved)+12
    gap=sum(x[5]>1e-7 for x in timeline)
    stats=dict(area=area,case=case,load_gw=load,gas_gw=gas,nuclear_gw=nuclear,wind_gw=wind,solar_gw=solar,
               battery_gw=batt,duration_h=duration,firm_available_gw=(gas+nuclear)*availability,
               generation_capex_bn=capex,raw_vre_twh=ren,nuclear_twh=nuc,gas_twh=thermal,gas_bcf_day=fuel_bcf_day,
               direct_co2_mt=carbon,charge_twh=into,discharge_twh=out,end_battery_gwh=state,
               spill_twh=curtailed,missing_twh=unserved,missing_hours=gap,worst_gap_gw=max(t[5] for t in timeline),
               peak_gas_gw=max(t[4] for t in timeline),power_cost_bn=delivered*(target-unserved)/1000,
               usd_mwh_served=delivered,usd_mwh_100carb=delivered+100*carbon/(target-unserved))
    return stats,timeline


def summary(rows):
    result=[]
    for case in CASES:
        selected=[s for s in rows if s["case"]==case]
        assert len(selected)==4
        r={"case":case}
        for k in selected[0]:
            if k not in ["area","case","missing_hours","worst_gap_gw","peak_gas_gw"]:
                r[k]=sum(s[k]*AREAS[s["area"]][0] for s in selected)
        served = r["load_gw"]*HOURS/1000-r["missing_twh"]
        r["usd_mwh_served"]=r["power_cost_bn"]*1000/served
        r["usd_mwh_100carb"]=r["usd_mwh_served"]+100*r["direct_co2_mt"]/served
        r["min_hours_short"]=min(s["missing_hours"] for s in selected)
        r["max_hours_short"]=max(s["missing_hours"] for s in selected)
        result.append(r)
    return result


def main():
    series=inputs()
    exports=[]
    episode=[]
    for name,override in [("base",{}),("zero",{}),("gas8",dict(gas_price=8)),
                          ("peak",dict(load=PEAK,availability=.8)),("cheapcapital",dict(rate=.05))]:
        records=[]
        for area,(_,w,s) in AREAS.items():
            shape=shapes(series[area],w,s,zero=name=="zero")
            for case,inputs_row in CASES.items():
                info,trace=run(area,shape,case,inputs_row,**override)
                records.append(info)
                if name=="base" and area=="ERCO" and case=="Wind and solar 4h":
                    losses=[t[5] for t in trace]
                    start=max(range(len(losses)-167),key=lambda i:sum(losses[i:i+168]))
                    for h in range(start,start+168):
                        renew,_,out,charge,_,lost,energy,_=trace[h]
                        episode.append(dict(utc_end=series[area][h][0],load_gw=LOAD,vre_gw=renew,
                                            discharge_gw=out,charge_gw=charge,end_energy_gwh=energy,shortfall_gw=lost))
        if name=="base":write("regional.csv",records)
        exports.extend([dict(test=name,**x) for x in summary(records)])
    write("power_cases.csv",exports)
    write("stress_week.csv",episode)


if __name__=="__main__":
    main()
