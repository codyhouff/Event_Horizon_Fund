# Reproducing the 100 GW study

Open the [full report](../README.md), [PDF](../100GW_study.pdf) or [offline calculator](../100GW_lab.html). All financial figures use approximate constant US dollars at the 2025–26 procurement benchmark. Estimates are rounded. This is a scenario analysis, with no parcel bids or project financing.

## Evidence and outputs

| File | Scope |
| --- | --- |
| [eia_hourly.csv](eia_hourly.csv) | 35,040 public hourly rows. Wind and solar from generators without integrated battery storage. The timestamp marks the end of the hour in UTC. |
| [regional.csv](regional.csv) | Nine power designs for each of four regional hourly patterns. Each row assumes an entire 100 GW fleet in that region to make costs comparable. |
| [power_cases.csv](power_cases.csv) | The same nine designs under five sensitivities. Each fleet total weights ERCO 30%, SWPP 20%, MISO 25% and PJM 25%. No cross-market transfers. |
| [sweep.csv](sweep.csv) | 26 wind choices × 26 solar choices. The gas fleet stays at 150 GW. Each design is scaled across all four regions in the same proportions. |
| [stress_week.csv](stress_week.csv) | The 168 consecutive hours with the most unserved energy under the Texas profile using 200 GW wind, 240 GW solar, 115 GW / 460 GWh storage and no imports. |
| [power.py](power.py) and [optimize.py](optimize.py) | Time series dispatch, financial model and design comparison. |
| [publish.py](publish.py) and [dashboard.in](dashboard.in) | Figures, PDF and standalone browser calculator. |

## Data treatment

The US Energy Information Administration publishes [EIA-930 data](https://www.eia.gov/electricity/gridmonitor/about). [January–June 2025](https://www.eia.gov/electricity/gridmonitor/sixMonthFiles/EIA930_BALANCE_2025_Jan_Jun.csv) and [July–December 2025](https://www.eia.gov/electricity/gridmonitor/sixMonthFiles/EIA930_BALANCE_2025_Jul_Dec.csv) were retrieved on 21 December 2026. The two raw columns use the names in [fetch_profiles.py](fetch_profiles.py). Annual dispatch is performed separately for the four reporting calendars. Their first UTC timestamps differ by one hour. All regions contain 8,760 consecutive hourly observations.

The regional wind and solar series have gaps in the same hours. Balancing authority codes are ERCO (ERCOT, 48 missing), SWPP (Southwest Power Pool, none), MISO (23), and PJM (28). Fill gaps with the mean of available values at the same hour one and two days before and after. Scale each resource to its target mean, then cap hourly output at nameplate. This means final averages can be slightly lower. For the zero-fill sensitivity, retain the same scale and zero only those missing hours. The proposed mix rises from $88.72 to $88.77 per MWh. Four-hour battery-only firming in the renewable example leaves 72.12 TWh unserved in the zero-fill test versus 69.43 in the main case.

The wind and solar capacity factor targets are assumptions, not observed resource assessments. ERCOT is 40% and 25%, SPP 42% and 23%, MISO 35% and 20%, PJM 32% and 20%. The equal-yield check in check.py sets every market to 37% and 22%. Regional output already includes dispatch decisions, curtailment and in-year additions. A diversified region has smoother output than a single project. Replacing these inputs with multi-year site-specific generation traces, network constraints and demand data would be necessary to choose a parcel.

## How dispatch works

1. Each region faces steady demand of 103.5 GW before weighting. Dispatch available nuclear up to load. Subtract wind and solar. Charge from excess production, discharge against deficits, then use gas up to its available capacity. Record remaining deficits and curtailment. Assume no purchases from neighbors and no exports.
2. Gas and nuclear are each available at 90% of nameplate. The peak stress applies 120 GW load and 80% firm availability for all hours to test capacity. It is deliberately extreme. Its price is for that different load, with more units of output sharing fixed costs.
3. Storage starts empty, cannot discharge below zero and has no end-of-year discharge credit. It stores 85% of the input energy and can deliver its stated duration at rated power. Ignore self-discharge and operating degradation. A different initial state can affect early deficits.
4. The annual balance checks wind + solar + nuclear + gas + discharge + unserved = load + charge + spill. Cost per served MWh excludes missing energy, so compare only designs that meet the required service. Min and max shortage hours are across individual regions. They do not count simultaneous national events.
5. The emissions screen uses direct gas combustion alone. For the weak-wind constraint reduce wind production after profile normalization by 20% every hour and hold solar fixed. A 60% minimum cut and a 50% weak-wind cut represent a research preference. The search allows wind and solar at 0 to 250 GW in steps of 10. Other system layouts are possible.

## Cost inputs

The principal reference is [EIA Annual Energy Outlook 2026, Electricity Market Module, Table 3](https://www.eia.gov/Outlooks/Aeo/assumptions/pdf/EMM_Assumptions.pdf#page=12). These are national benchmark inputs. Current offers can be higher. The [IEA](https://www.iea.org/reports/key-questions-on-energy-and-ai/executive-summary) also discusses turbine supply constraints.

| Technology | Capital $/kW | Fixed operations $/kW-year | Life, years | Other inputs |
| --- | ---: | ---: | ---: | --- |
| Combined-cycle gas | 1,600 | 16.23 | 30 | $3.49/MWh variable operations, 7 million Btu/MWh, $4 per million Btu |
| Large light-water nuclear | 8,255 | 163.40 | 40 | $2.62/MWh variable operations and $8/MWh fuel |
| Onshore wind | 1,712 | 34.57 | 25 | No incremental variable cost |
| Solar tracking PV | 1,484 | 23.60 | 25 | No incremental variable cost |
| Battery | 1,521 | 41.84 | 15 | Assume four-hour cost basis. For 24 hours the model scales full capital cost sixfold as a conservative sensitivity. |

The gas capital and heat rate are study assumptions above EIA’s $1,086/kW and 6.226 million Btu/MWh single-shaft benchmark to allow for procurement and operating conditions. The lives, fuel prices, storage duration scaling, 8% real capital recovery rate and $12/MWh delivery adder are analyst assumptions. The lower capital-cost test uses a 5% rate on generation. Delivery includes a generic network allowance. It is not a quote for high-voltage lines, pipelines or maritime cables.

Capital charge per year equals investment × r / (1 − (1+r) raised to minus the asset life). Each GW costs the $/kW figure divided by 1,000 in billions of US dollars. The cost of served energy divides annual charges, fuel and operations by energy actually served, then adds delivery. Incremental carbon cost uses [52.91 kg CO₂ per million Btu](https://www.eia.gov/environment/emissions/co2_vol_mass.php). Average gas volume assumes [1,037 Btu per cubic foot](https://www.eia.gov/tools/faqs/faq.php?id=45&t=9). The [$100/t shadow price](sweep.csv) is a sensitivity. No carbon price is assumed in the base cost.

The [JLL campus cost reference](https://www.jll.com/en-us/insights/market-outlook/global-data-centers) and 2% annual facility allowance exclude the generating fleet. Power capital is counted once in initial investment and recovered through delivered price in annual economics. The campus operational assumption excludes power. Full delivered power cost is kept in the marine ceiling even though part may be fixed by contract. It is therefore an optimistic ceiling. Orbital ceilings assume avoided land facilities, operations and electricity. They exclude IT equipment from both sides and do not value incremental operational risks.

## Running the study

From the parent research folder, use Python 3.12 with NumPy, Markdown and WeasyPrint. The bundled data run offline. Use pandas and requests only to refresh the EIA snapshot.

```powershell
python -B -X utf8 model/power.py
python -B -X utf8 model/optimize.py
python -B -X utf8 model/publish.py
python -B -X utf8 model/check.py
```

To replace the source snapshot, run `python -B -X utf8 model/fetch_profiles.py` before rebuilding. EIA can revise the source. The Markdown and published conclusions are date-stamped and require editorial review when inputs change. The browser reads precomputed dispatch paths and recalculates fuel and carbon terms for the search. Changing scale in the first panel leaves the hourly study at 100 GW.
