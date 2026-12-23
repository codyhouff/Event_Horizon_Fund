# Where to build 100 GW of AI compute

**Event Horizon Fund** · Infrastructure research · 21 December 2026

> **Build on land. Start the first 1 GW near Abilene, Texas, subject to binding power, fiber and water agreements.** Bid a Southwest Power Pool site in Oklahoma at the same time. Keep tightly synchronized training within each campus. Spread independent jobs and subsequent campuses across several electricity markets.

The best feature of the Texas option is evidence that a large campus can actually run there. [OpenAI reports training a model in Abilene](https://openai.com/index/building-the-compute-infrastructure-for-the-intelligence-age/). The lower simulated power cost belongs to the central Plains. The difference is only $1.16/MWh. A site with a better connection date, lower capital cost or more efficient summer cooling can easily win.

**Which AI campuses are online, and how big are their planned expansions?** [Largest active vs. planned campus](campuses/active_vs_planned.png) · [Interactive tracker](campuses/campuses.html) · [Five charts through 2032](campuses/campuses.pdf) · [Campus rankings](campuses/campus_ranking.png) · [Inputs and delivery scenarios](campuses/README.md)

**Which campuses use NVIDIA or alternatives?** [Hardware rankings](campuses/campus_chips.png) · [Search 101 sites and compare operator deals](campuses/campus_chips.html)

### The build I would take to competitive bids

| Decision | Working design |
| --- | --- |
| Geography | A 100 GW fleet across four US power markets. Twenty groups of 5 GW, built in 1 GW stages. No assumption of available capacity today. |
| Cooling | Warm liquid directly at the chips, isolated water loops and dry heat rejection. Reserve mechanical cooling for heat waves. Test a seawater-cooled site with servers onshore. |
| Electricity | Grid-connected campuses backed by additional dependable generation and fuel contracts. Add regional wind and solar. Use batteries for ride-through or proven local value. |
| First investment | Release one 100 MW block after the site passes power, cooling, community and network tests. Preserve the option to stop. |

![100 GW fleet and the first campus](figures/design.svg)

**Estimated first installation is $4.17 trillion** including an illustrative dedicated power system, before financing during construction and several off-site costs. It would take about **907 TWh a year** at the modeled duty cycle. A four-year equipment refresh makes the annual cost of the computing hardware much larger than the power bill.

This is a long-run design study from today’s technology and prices. It assumes no date for superintelligence. It tests whether equipment could operate economically, without presuming that customers will fund the work.

[PDF](100GW_study.pdf) · [Interactive comparison](100GW_lab.html) · [Detailed methods and inputs](model/README.md) · [Post-ASI compute thesis](../post_asi/Compute_after_ASI.md)

**Where would the servers go?** I give land 96 of 100 planning points, marine systems 3.5 and low Earth orbit 0.5. [Location ranking and costs](locations/100GW_locations.pdf) · [Change the cost assumptions](locations/100GW_locations.html#lab) · [21 cost cases](locations/locations.csv)

**How much power might a single training run use by 2030?** [Study and AECI milestones](training/AECI_training.pdf) · [Epoch power trends](training/evidence/training_power.svg) · [Calculator](training/AECI_training.html#calculator) · [Data, methods and AI 2027](training/evidence/README.md)

## 01   What would 100 GW look like?

The power number often conceals more than it reveals. A project may advertise a utility connection, critical IT load, a future option or planned generation. Only the second directly describes the servers, storage and networking it can power.

### Set the boundary first

I use **100 GW of installed IT power**. The average IT load is 90 GW, at 90% electrical load. [Power usage effectiveness](https://www1.eere.energy.gov/femp/pdfs/hpc_metering_protocol.pdf#page=10) or PUE is facility energy divided by IT energy. At 1.15, the site uses another 15% for cooling, electrical losses and other overhead. Utilization of chips on profitable work could be lower.

| Headline definition | Rated IT load | Average facility draw | Annual electricity |
| --- | ---: | ---: | ---: |
| 100 GW at the utility meter | 86.96 GW | 90.0 GW | 788.4 TWh |
| 100 GW of IT, our base case | 100.00 GW | 103.5 GW | 906.7 TWh |
| 100 GW of IT at full load all year | 100.00 GW | 115.0 GW | 1,007.4 TWh |

[Note 02](../post_asi/Compute_after_ASI.md) used a different illustrative PUE of 1.20 for the IT interpretation. At 90% load that yields 946.1 TWh. Here 1.20 is the **hot-day peak** ratio, giving a 120 GW full-load connection requirement. The normal annual PUE is an engineering target.

The [IEA projects about 950 TWh](https://www.iea.org/reports/key-questions-on-energy-and-ai/executive-summary) for all global data centers in 2030. Our fleet alone would use around 95% of that amount. This is a scale comparison. Parts of a future build could already be included in that outlook. [ERCOT’s published peak](https://www.ercot.com/static-assets/data/news/content/a-peak-demand/all-time-records.htm) was about 91 GW in July 2026. Putting the entire fleet in Texas would mean adding a load greater than that record.

### From a hall to a region

Assume 200 kW of average installed IT capacity per rack. The fleet represents **500,000 rack equivalents**. At 100 kW the count doubles. At 500 kW it falls to 200,000. Higher density saves floor area and increases the power and cooling required at each row.

[Oracle describes Abilene](https://www.oracle.com/data-centers/abilene/) as eight buildings on 1,100 acres. A planning allowance of 1,000–1,500 acres per GW implies 100,000–150,000 acres, or roughly 405–607 km² for campuses. This excludes power plants, renewable projects, rights of way and fuel infrastructure. The acreage range is an assumption informed by the example.

## 02   Where I would look first

**For the first 1 GW, Abilene is my execution choice. For the next flexible gigawatt, I would solicit Oklahoma and Kansas first.** For international workloads I would include a cold coastal industrial site in the Nordic region. The US focus reflects the fund’s existing infrastructure thesis. It does not establish a global minimum power price.

| Candidate | Evidence behind the choice | What could change the decision |
| --- | --- | --- |
| West Texas, Abilene and Sweetwater corridor | [Crusoe](https://www.crusoe.ai/resources/newsroom/crusoe-expands-ai-data-center-campus-in-abilene-to-1-2-gigawatts) describes an expansion to 1.2 GW. There is demonstrated training activity. | [ERCOT’s large-load process](https://www.ercot.com/services/comm/mkt_notices/M-E121826-01) is a real constraint. Require an approved connection date, firm gas transport and a hot-day dry-cooling guarantee. |
| Central Plains, Oklahoma and Kansas | Lowest modeled regional cost. [SPP](https://www.spp.org/largeload/) has pathways for connecting large loads with generation. | A better priced, earlier firm bid wins. Check transmission congestion, tornado exposure, [water and air permits](https://oklahoma.gov/deq/deq-information-on-data-centers.html) and independent fiber routes. |
| Great Lakes, Wisconsin and Michigan | [Wisconsin has operating AI infrastructure](https://news.microsoft.com/source/features/ai/from-wisconsin-to-atlanta-microsoft-connects-datacenters-to-build-its-first-ai-superfactory/). [DTE](https://www.dteenergy.com/datacenterfacts) identifies a proposed 1.4 GW load at Saline Township. | Lower cooling overhead or a firm low-carbon contract could offset a higher power rate. Verify customer protection and winter resilience. |
| Ohio Valley, Pike County | [DOE describes](https://www.energy.gov/articles/energy-department-announces-partnership-ensure-affordable-energy-and-power-americas-ai) a proposed 10 GW development with substantial new generation. Existing industrial land is attractive. | Secure actual delivery, environmental clearance and interconnection terms. Announced capacity has no credit in the model. |
| Narvik or a Norwegian fjord | [Aker](https://www.akerasa.com/investors/shareholder-letters/2025/second-quarter-2025) reported access to 230 MW in Narvik. [Lefdal](https://www.lefdalmine.com/data-center/our-facility) demonstrates fjord cooling at a former mine. | A strong choice for movable work at hundreds of MW. Require additional power rights, cable diversity and data authorization. |
| Québec or Abu Dhabi | [Hydro-Québec](https://news.hydroquebec.com/news/press-releases/all-quebec/hydro-quebec-proposing-regie-energie-new-rate-large-data-centres-adjustment-rate-cryptographic-use-applied-blockchains.html) proposed special pricing for large loads. [Stargate UAE](https://openai.com/index/introducing-stargate-uae/) announced a phased 1 GW cluster. | Bid Québec on delivered power and availability. In the Gulf, require summer performance, firm supply and legal access to the hardware. |

### An illustrative 100 GW allocation

Reserve options for **30 GW in ERCOT, 20 GW in SPP, 25 GW in MISO and 25 GW in PJM**. These are electrical markets, each containing multiple sites. Norway and other international options are outside the numerical US portfolio. No region is assumed to have spare power. Move later phases toward sites that meet their milestones.

A 30 GW regional allocation means six 5 GW groups. Require separate fault zones and independent interconnections. Study the loss of a shared substation, gas pipeline or transmission corridor before treating sites as independent.

**How much does the ranking depend on assumptions?** With the same 37% wind and 22% solar capacity factor targets in all four regions, SPP’s power advantage over Texas shrinks to $0.23/MWh. The assumed yields explain most of the original gap. Neither model identifies a particular parcel with a guaranteed price.

## 03   One giant machine or a fleet?

The design depends on what must happen at the same instant. For a single training run that frequently exchanges results between processors, I would build the largest locally connected group that proves its throughput. For serving users, simulations, evaluations and independent research agents, I would split the work across sites.

### One 1 GW campus, built ten times 100 MW

| Layer | Size at full deployment | Design test before expanding |
| --- | --- | --- |
| Compute hall | 100 MW IT, roughly 500 rack equivalents | Measure accepted work per kWh and cooling performance with a failed pump or chiller. |
| Campus | Ten halls, about 1.2 GW peak facility load | Demonstrate independent electrical and cooling failure zones. Bound the load lost in a single fault. |
| Regional group | Five 1 GW campuses | Connect using physically separate fiber paths. Test whether training speed improves after synchronization overhead. |
| Fleet | Twenty regional groups | Place independent jobs where energy and network capacity are available. Replicate checkpoints and move tolerant work first. |

### The distance penalty

At roughly [five microseconds per kilometer each way](https://www.ciena.com/insights/articles/exploring-the-cloud-overland-and-undersea-DCI.html), light in fiber needs about **1 millisecond for a 100 km round trip** and 10 ms over 1,000 km. Those are propagation floors before switching, traffic, optical conversions and extra cable routing. A sequential barrier every 50 ms that adds an unhidden 10 ms would consume about one sixth of the resulting 60 ms cycle.

[Microsoft’s Wisconsin and Atlanta design](https://news.microsoft.com/source/features/ai/from-wisconsin-to-atlanta-microsoft-connects-datacenters-to-build-its-first-ai-superfactory/) illustrates how distant campuses can contribute to different parts of a training workflow. That leaves open the scaling limit for a specific model. Benchmark the actual training job at 100 MW, 1 GW and across campuses. Compare cost per successful run and time to target quality. Count idle hardware during every network wait and recovery.

### If a single 100 GW training run is mandatory

I would first test a closely spaced West Texas group on dedicated fiber with independently fed campuses. I would withhold approval for the full 100 GW until measured scaling and a multi-utility power plan exist. The fleet model here cannot establish that geographically separate processors behave like one local supercomputer.

**Planning threshold.** If a distributed job achieves only 80% of the useful output per installed GPU of the local system, it needs 25% more GPU capacity to match output. That can erase any plausible savings on electricity. For an independent inference task with no synchronization penalty, the cheaper remote site can win.

## 04   How to remove a hundred gigawatts of heat

Almost all electrical energy used at the site eventually leaves as heat. The average fleet releases about **103.5 GW of heat**, including facility overhead. Moving heat off the chips is only the first step. The campus has to reject it outdoors during the hottest hours.

### My inland design

1. **Take heat directly from the processors.** Use cold plates, redundant pumps and coolant distribution units that isolate the equipment loop from facility water. Retain air cooling for components outside the liquid loop. [NVIDIA describes 45°C inlet capability](https://developer.nvidia.com/blog/?p=113993) for a current rack architecture. Require a guarantee for the actual hardware purchased.
2. **Move heat to a second closed loop.** Inspect and isolate individual rows without draining an entire hall. Provide leak detection, water treatment, thermal buffers and heat exchangers. Separating the loops keeps raw source water away from electronics.
3. **Reject heat through dry coolers when conditions permit.** Hot air reduces the available temperature difference. Use air-cooled trim chillers or reduce flexible loads when the required coolant temperature cannot be maintained. [Microsoft describes these design trade-offs](https://blogs.microsoft.com/blog/2026/06/24/inside-microsofts-two-decade-push-to-cut-water-intensity-while-scaling-for-growth/). Permit evaporative assistance only where a reclaimed-water budget survives drought.
4. **Prove the worst hour.** Test the hottest expected intake air with a cooling train unavailable, smoke or dust on coils, and the grid under stress. Include pumps, fans and chillers in the meter reading. A dry loop still needs initial fill and occasional maintenance water.

### What one 100 MW hall requires

[Water’s heat capacity](https://www.usgs.gov/water-science-school/science/specific-heat-capacity-and-water) is approximately 4.18 MJ per cubic meter per °C. At a 10°C temperature rise, carrying 100 MW through a water loop requires roughly **2.39 m³/s** of recirculation. This is moving fluid inside the system. It is separate from consumption. The same heat carried through air at a 15°C rise and 1.2 kJ per cubic meter per °C would need roughly 5,600 m³/s.

| Assumed site water consumed per IT kWh | Fleet consumption per year | Average daily use |
| ---: | ---: | ---: |
| 0.02 L | 15.8 million m³ | 43 million L |
| 0.20 L | 157.7 million m³ | 432 million L |
| 1.00 L | 788.4 million m³ | 2.16 billion L |

These are illustrative site-only values. Electricity generation may consume additional water. A mostly evaporative plant could require more. Screen for drought, permits, discharge, noise and water used by power producers before choosing a parcel.

## 05   The ocean is useful. Where do the servers go?

**My preferred marine design keeps the computers on dry land.** Place a closed freshwater circuit behind heat exchangers at a cold industrial port, reuse suitable existing infrastructure and preserve road access to the racks. Most of the potential cooling benefit remains available without recovering servers from the seabed.

| Design | Evidence at existing scale | What stops it from leading at 100 GW |
| --- | --- | --- |
| Shore-based seawater | [Google Hamina](https://datacenters.google/intl/da/locations/hamina-finland/) uses seawater in Finland and has heat recovery. | Intake permits, corrosion, warming water, coastal flooding, fouling and thermal discharge. |
| Underground or mine | [Lefdal, Norway](https://www.lefdalmine.com/data-center/our-facility) uses a mine and cold fjord water. | Caverns protect equipment but still need a heat sink, evacuation, access, fiber and power. |
| Floating, moored in port | [Stockton’s barge](https://www.datacenterdynamics.com/en/news/nautilus-sells-floating-barge-data-center-in-california/) was reported at 6.5 MW capacity, with 5.6 MW serving customers. | Mooring, storm exposure, shipyard downtime, flexible power cables and insurance. Roughly 15,400 such barges would equal 100 GW by simple division. |
| Sealed on the seabed | [Microsoft Natick](https://news.microsoft.com/source/features/sustainability/project-natick-underwater-datacenter/) tested 864 servers for two years. [Shanghai](https://english.shanghai.gov.cn/en-Latest-WhatsNew/20260601/89a94ac072f842eeacf82fcf0cce8261.html) reports a 2.3 MW demonstration within a planned 24 MW project. | High-density hardware changes frequently. Vessel retrieval, undersea power, optical cables and repair windows must beat onshore service economics. |

### The heat plume is the constraint

If all 108 GW of full-load heat at PUE 1.08 went through seawater warming by 5°C, the flow would be roughly **5,400 m³/s** at 4.0 MJ/m³/°C. A single 100 MW IT block would need 5.4 m³/s under the same assumptions. Most of this water returns to the sea. It requires ecological review and dispersion modeling. [EPA describes intake risks to aquatic life](https://www.epa.gov/cooling-water-intakes). A submerged pod with passive heat exchange still has to transfer heat into the surrounding ocean.

### How much extra should we pay to go offshore?

Improving annual PUE from 1.15 to 1.08 saves 55.2 TWh, about **$4.90B/year** at the reference price. Over 20 years at 8%, the gross savings support **$48.1B** of extra upfront cost, about **$0.48M/MW of IT**. For a 100 MW project, the limit is about $48M. Deduct additional cable, vessel, insurance, downtime and maintenance costs. This is a ceiling on the cooling benefit. Faster access to scarce powered land could create separate value.

## 06   Could space become cheaper?

The attraction is solar energy without terrestrial rights of way. The trade is that every supporting system has to travel to orbit. In vacuum, the final heat transfer is by radiation. [NASA’s thermal engineering overview](https://www.nasa.gov/wp-content/uploads/2026/05/7-soa-thermal-2026-final.pdf#page=4) explains the role of radiators, coatings and the spacecraft’s surroundings. The cold temperature of space does not provide a flow of cold air.

[Google reported a first response from its Project Suncatcher prototype](https://blog.google/innovation-and-ai/models-and-research/google-research/project-suncatcher-satellite-response/) in October 2026. That proves an important function. Economic operation of a constellation still depends on useful output, radiation tolerance, reliable intersatellite links and replacement logistics.

### Scale a published spacecraft model to 100 GW

A [2026 engineering preprint](https://arxiv.org/abs/2604.27197) analyzes a 1 MW high-sunlight spacecraft design. Multiplying that reference design by 100,000 gives the following scale markers. A larger integrated design could improve or worsen them.

| Item | Reference assumption | 100 GW equivalent |
| --- | ---: | ---: |
| Beginning-of-life photovoltaic area | 5,640 m²/MW | 564 km² |
| Radiator area | 2,500 m²/MW | 250 km² |
| Deployed mass | 34–59 kg/kW | 3.4–5.9 million tonnes |
| Illustrative launch count | 40 kg/kW, 200 tonnes per flight | 20,000 flights |
| Replacement at a five-year life | Same mass and payload | 4,000 flights/year at maturity |

At 40 kg/kW, launch alone costs **$200B at $50/kg, $800B at $200/kg or $4T at $1,000/kg**. [Google researchers](https://www.research.google/blog/exploring-a-space-based-scalable-ai-infrastructure-system-design/) modeled the possibility of sub-$200/kg launch in the mid-2030s. A published learning curve does not guarantee a launch contract or flight cadence.

### What price could make orbit competitive?

The annual terrestrial cost excluding IT hardware is about $218B. At 8% over five years, that buys about $871B upfront, or **$218/kg** for the 4-billion-kg illustration. Assume identical computing cost, useful life of chips, throughput and availability. At $200/kg launch, only about $18/kg of this allowance remains for other incremental orbital costs. Use the figure as a generous ceiling.

I would start with processing satellite imagery in orbit or other work with small messages and high value per transmitted byte. Revisit large-scale training after repeated hardware replacement, sustained optical networking, debris mitigation, disposal and audited output per dollar have been demonstrated. Longer-lived reusable platforms would materially improve this comparison.

## 07   Which power system would I build?

**For a balance of reliability, price and emissions, I would bid a grid-backed mix of wind, solar and dispatchable generation.** In the model I charge the project for enough additional firm capacity to carry the fleet through weak renewable hours. An actual bid could replace gas with deliverable hydro, nuclear, geothermal or contracted capacity at a better price.

### The trade-off at $4 per million Btu of gas

These are cost screens for systems at maturity. The cost column includes annualized generation capital, operations, fuel and $12/MWh for delivery. It excludes server and campus costs. The last column counts onsite fuel combustion at modeled power plants, excluding upstream methane and construction.

| Generation nameplate in GW | Capital | Delivered cost | Direct CO₂/year |
| --- | ---: | ---: | ---: |
| 150 gas combined cycle | $240B | $69.69/MWh | 336 Mt |
| **150 gas, 160 wind, 20 solar** | **$544B** | **$88.72/MWh** | **134 Mt** |
| Same plus 25 GW / 100 GWh battery | $582B | $94.59/MWh | 132 Mt |
| 150 gas, 90 wind, 100 solar | $542B | $90.29/MWh | 158 Mt |
| 110 gas, 40 nuclear, 70 wind, 80 solar, 20 GW / 80 GWh battery | $775B | $114.47/MWh | 81 Mt |
| 150 new nuclear | $1,238B | $164.18/MWh | 0 Mt |

The gas reference assumes 150 GW installed, 135 GW available under the normal derating and 120 GW in the stress case. The normal spare capacity is only 15 GW against a 120 GW peak. At 80% availability the margin disappears. A reliability study must model correlated fuel and transmission failures. [IEA’s analysis of onsite gas](https://www.iea.org/reports/key-questions-on-energy-and-ai/executive-summary) suggests 30–70% overbuild relative to demand, making the availability of the grid important.

### How the recommendation was chosen

I tested 676 combinations of wind and solar in 10 GW steps, each with the same 150 GW gas fleet and no bulk storage. I chose two planning goals for the preferred design. Reduce direct emissions at least 60% versus gas alone, and still save 50% with wind output cut by one fifth. These are my assumptions. The least-cost passing case saves **60.2% and 50.2%** respectively. The narrow margin argues for a contract buffer.

The gas fleet would supply about 360.7 TWh, using **6.7 billion cubic feet a day** on average. Even this lower-carbon case would emit about 134 million tonnes of CO₂ each year. The wind build alone is as large as [all US utility-scale wind nameplate in 2025](https://www.eia.gov/electricity/Annual/table.php?t=epa_04_03.html). I would stage contracts instead of assuming those resources are immediately available.

## 08   What happens during a bad weather week?

The test uses [US EIA hourly generation records](https://www.eia.gov/electricity/gridmonitor/about) for 2025. I take the regional wind and solar patterns and rescale them to assumed future capacity factors. Each market must cover its share independently. The exercise keeps the load at its 103.5 GW fleet average and gives surplus power to storage before curtailing it. Discharged electricity covers deficits before gas runs.

![Worst rolling seven-day energy shortfall in the ERCOT illustration](figures/week.svg)

The chart uses the ERCOT weather pattern at full fleet scale to show a single stress event. The four-region result below uses the proposed shares. The illustrative system has 200 GW of wind and 240 GW of solar with no gas, nuclear or imports. The battery delivers up to 115 GW.

| Battery duration | Usable storage | Unserved energy/year | Regional hours short |
| --- | ---: | ---: | ---: |
| Four hours | 460 GWh | 69.43 TWh, 7.7% | 819–2,066 |
| Twenty-four hours | 2,760 GWh | 25.15 TWh, 2.8% | 73–1,094 |

Annual generation exceeds annual consumption in both examples. The deficit comes from timing. Solar and wind overproduce when a battery is already full and can fall together for long stretches. These two examples do not rule out bigger grids, stronger geographic sharing, flexible computing or other clean energy designs.

### What batteries are worth here

In the preferred firm-backed mix, adding 25 GW of four-hour storage saves only 5.24 TWh of gas generation while adding about **$5.3B/year** to modeled power cost. I would procure short-duration protection for power quality, controlled shutdown and service continuity. I would expand bulk storage only where congestion relief, contract payments or avoided capacity costs justify it.

The model has no market arbitrage, ancillary revenue or price spikes. It also lacks multiyear weather, transmission congestion, a forced-outage simulation and ramp limits. Zero modeled shortages in a firm-backed case cannot certify uptime.

## 09   The bill for 100 GW

**My planning allowance is $4.17 trillion to install the fleet and its dedicated supply.** The electrical equipment and servers would be purchased over many years. This is a constant-price snapshot of installed assets. Actual spending will also include replacements during the build.

[JLL](https://www.jll.com/en-us/insights/market-outlook/global-data-centers) forecast an average construction cost of $11.3M per MW in 2026 and cited AI technology fit-out reaching $25M per MW. I use those figures as a starting assumption per IT MW. [Turner & Townsend](https://www.turnerandtownsend.com/news/surging-demand-for-ai-drives-race-to-deliver-data-centre-mega-projects/) benchmarks much smaller projects. Extrapolating to 100,000 MW introduces substantial uncertainty.

| Cost category | First installation | Annual equivalent |
| --- | ---: | ---: |
| IT hardware and networking at $25M/MW | $2.50T | $754.8B over 4 years |
| Campus, buildings, power distribution and cooling at $11.3M/MW | $1.13T | $115.1B over 20 years |
| Dedicated generation in the proposed mix | $543.6B | Included in power below |
| Delivered power, including generation cost recovery | — | $80.4B |
| Campus operations allowance, 2% of plant cost | — | $22.6B |
| **Total** | **$4.174T** | **$972.9B/year** |

The annual figure uses 8% capital recovery, with zero residual value. It works out to **$1.23 per delivered IT kWh** before software and model-development costs. If a utility finances generation, the campus owner’s initial bill falls to about $3.63T plus connections and contract commitments. The electricity price already pays for power assets. Never add their recovery twice.

### The largest uncertainty is the useful life of the hardware

| Facility and IT cost per MW · IT life | First installation incl. power | Annual equivalent |
| --- | ---: | ---: |
| $8M and $15M · 6 years | $2.84T | $502B |
| $11.3M and $25M · 4 years | $4.17T | $973B |
| $16M and $40M · 3 years | $6.14T | $1,828B |

These are sensitivities with the same power design. Extending IT life from four to six years at unchanged prices reduces the annual total by **$214B**. A 1% loss of useful fleet output at unchanged cost is equivalent to roughly $9.7B of annual capacity. A cheap site with mediocre availability can lose its advantage quickly.

The estimate excludes separately negotiated land and long-distance fiber, exceptional grid or pipeline extensions beyond the delivery allowance, taxes, financing during construction, contingencies and unusual site remediation.

## 10   What could change the winning location?

The numerical screen compares power markets under common construction and fuel prices. The only regional advantages built in are the 2025 generation shapes and assumed wind and solar yields. It is a way to set a price for a bid, with no claim that a utility is offering these rates.

| Regional proxy | Wind / solar capacity factor assumed | Power cost delivered | Gas output at full 100 GW scale |
| --- | ---: | ---: | ---: |
| SPP · central Plains | 42% / 23% | $86.19/MWh | 288 TWh |
| ERCOT · Texas | 40% / 25% | $87.35/MWh | 321 TWh |
| MISO · Midwest | 35% / 20% | $89.64/MWh | 387 TWh |
| PJM · Ohio Valley and East | 32% / 20% | $91.45/MWh | 439 TWh |

Each row runs the entire proposal against a single territory to isolate the effect of the profile. The weighted design uses the planned shares. At a 1 GW campus, the SPP advantage over ERCOT is only **$10.5M per year**. That pays for about $103M of additional upfront investment over 20 years at 8%. Either region could win on a specific parcel.

**Cooling can reverse the order.** At identical IT load, compare delivered price × PUE. A Midwest site at roughly **1.12 PUE** matches Texas at 1.15 in this illustration. A 1.08 PUE coastal site can pay about **$94.47/MWh** to match the fleet average at 1.15, before accounting for differences in construction, downtime and water costs.

### Three other things that would change the build

**Gas availability.** Doubling the assumed gas price from $4 to $8 per million Btu brings gas-only to $97.69/MWh and the recommended mix to $99.85. A $100/t direct CO₂ cost at the original gas price puts gas-only at $106.73 and the recommended mix at $103.45. The lowest price in the wind and solar search under that carbon assumption is $102.44, using 150 GW of wind and no solar.

**New clean generation.** Bid hydro, nuclear and geothermal against the cost of the generation and fuel they displace. [DOE’s conditional support for a Utah geothermal expansion](https://www.energy.gov/articles/energy-department-announces-43-billion-loan-fervo-energy-worlds-largest-enhanced) illustrates a potential 1 GW project. Count only contracted capacity with verified delivery. [The fusion roadmap](https://www.energy.gov/articles/energy-department-releases-finalized-fusion-science-and-technology-roadmap-accelerate) is a reason to preserve expansion options. I give fusion no firm capacity in this study.

**Cheap delay-tolerant computation.** Flexible training and research queues could absorb surplus power. A scheduler could reduce the need for new firm generation. Measure the savings against fewer paid hours on expensive equipment, restart costs and missed deadlines.

## 11   How to get from one hall to 100 GW

### Stage construction against proof of demand

| Decision | What to build or reserve | Evidence needed to advance |
| --- | --- | --- |
| 100 MW | One hall at the winning site. Keep the alternate site under option. | Signed power and fiber dates, permitting, emergency response and water plan. Measure useful work, load ramps and hot-day cooling. |
| 1 GW | Nine more 100 MW blocks on separate electrical and cooling paths. | Repeatable cost and schedule, measured reliability, profitable workload commitments and adequate fuel delivery. |
| 5 GW | Five campuses in a region, with redundant routes. | Production scaling tests for the largest jobs and a plan for the loss of a major line, generator or gas supply route. |
| 20 GW | Replicate one regional group in each of four markets. | Multiple suppliers, independent fault zones and executed contracts that protect other grid customers. |
| 100 GW | Expand toward twenty regional groups as customers commit. | Upgrade or redeploy the early chips before adding more. Stop if price per verified result cannot cover renewal cost. |

### What a plausible schedule demands

At **5 GW of IT a year**, reaching 100 GW takes 20 years after sustained delivery begins. At 10 GW a year it takes ten. The faster pace implies commissioning about one 100 MW block every 3.7 days across the fleet, plus an average 15 GW of dispatchable plant, 16 GW of wind and 2 GW of solar each year for a decade. Earlier halls will require equipment replacements before the last hall opens. These rates are illustrative, with no fixed completion year.

### What I would ask for before selecting land

Request written bids at identical load, heat-wave and reliability requirements. Require both a firm-service offer and a cheaper interruptible alternative. Specify who pays for grid upgrades if the developer cancels. Verify groundwater and wastewater plans, noise limits, habitat impacts, disaster recovery and consent from affected communities. Obtain independent reviews of deliverability, transmission stability and gas pipeline limits.

### What the fund should track

Electrical equipment and site contractors benefit when projects obtain permits and start. Power suppliers need profitable contracts in the right places. Chip vendors depend on accepted racks and refresh cycles. Track **energized megawatts, installed IT load and actual computing work** separately. Move an announcement into the investment case only when the relevant supplier has an enforceable order and a path to cash collection.

[Source data and cost assumptions](model/README.md) · [Regional results](model/regional.csv) · [Power cases](model/power_cases.csv) · [Design search](model/sweep.csv) · [Worst week](model/stress_week.csv)
