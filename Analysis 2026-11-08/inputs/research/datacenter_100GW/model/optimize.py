"""Explore common wind/solar layouts for all four hubs, with the same firm fleet and no bulk battery."""
import numpy as np
import power as p


def sweep():
    raw = p.inputs()
    curves=np.vstack([p.shapes(raw[k],w,s) for k,(_,w,s) in p.AREAS.items()])
    weights=np.repeat([c[0] for c in p.AREAS.values()],p.HOURS)
    rows=[]
    for wind in range(0,251,10):
        for sun in range(0,251,10):
            renewable=curves[:,0]*wind+curves[:,1]*sun
            fuel=float(np.sum(weights*np.maximum(p.LOAD-renewable,0))/1000)
            spare=float(np.sum(weights*np.maximum(renewable-p.LOAD,0))/1000)
            stress=float(np.sum(weights*np.maximum(p.LOAD-.80*curves[:,0]*wind-curves[:,1]*sun,0))/1000)
            total=p.LOAD*8.76
            fixed=sum(gw*(kw*p.annuity(.08,life)+om)/1000
                      for gw,(kw,om,life) in zip((150,0,wind,sun),p.COSTS))
            price=12+(1000*fixed+fuel*(4*p.GAS_HEAT+3.49))/total
            rows.append(dict(wind_gw=wind,solar_gw=sun,gas_twh=fuel,spill_twh=spare,
                             direct_co2_reduction_pct=max(0,100*(1-fuel/total)),usd_mwh=price,
                             low_wind_reduction_pct=max(0,100*(1-stress/total)),usd_mwh_gas8=price+28*fuel/total,
                             usd_mwh_carbon100=price+100*fuel*p.GAS_HEAT*p.GAS_CO2/1000/total))
    p.write("sweep.csv",rows)
    for cut in [0,25,50,60,75,90]:
        options=[r for r in rows if r["direct_co2_reduction_pct"]>=cut]
        print(cut, min(options,key=lambda r:r["usd_mwh"]) if options else "out of range")
    viable=[r for r in rows if r["direct_co2_reduction_pct"]>=60 and r["low_wind_reduction_pct"]>=50]
    print("robust",min(viable,key=lambda r:r["usd_mwh"]))
    for col in ("usd_mwh_gas8","usd_mwh_carbon100"):
        print(col,min(rows,key=lambda r:r[col]))


if __name__=="__main__":
    sweep()
