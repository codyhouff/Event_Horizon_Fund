# Siting 100 GW of AI computing capacity

[Two-page comparison](100GW_locations.pdf) · [Offline calculator](100GW_locations.html#lab) · [Scenario data](locations.csv) · [Engineering study](../README.md)

The 100 points express my judgment about where to focus planning for a US-led buildout around 2030–32. They do not allocate an actual 100 GW across projects. The physical comparison prices each design as if it hosted all 100 GW of IT. That is a way to compare proposals at a common scale. A site that fits 100 MW might never replicate a thousand times.

## Why these weights

| Choice | Points | What would move the ranking |
| --- | ---: | --- |
| Conventional surface campus | 77 | The best evidence of repeat construction, grid and fiber delivery and technician access. Reduce its weight where transmission, water constraints or hot-day cooling delay a bid. |
| Surface campus cooled by seawater | 16 | Most of the potential marine cooling benefit with road access. Increase its weight if existing intake and outfall permits can be reused and power arrives sooner. |
| Underground or converted mine | 3 | A good mine could be an inexpensive shelter. Power, access, ventilation, safe escape and heat rejection all have to fit the same existing cavern. |
| Floating in a sheltered port | 2 | A berth with signed power and a proven hull supplier might beat scarce waterfront real estate. Show insured cost, storm survivability and dockside replacement times. |
| Sealed underwater pods | 1 | A functioning demonstration earns credit. Require two hardware replacement cycles, cable-fault recovery and measured thermal impacts. |
| Floating on exposed ocean | 0.5 | Marine construction is familiar but full-time power and high-bandwidth connections offshore are harder. Show availability during poor weather and prolonged wind lulls. |
| Low Earth orbit | 0.5 | Strong early case for processing data collected in space. Increase the weight for Earth workloads after showing affordable power, launch throughput, heat rejection, replacement and sustained connectivity. |

The last two tie. Underwater hardware gets slightly more planning weight than open-ocean platforms because of operating demonstrations, even though sealed recovery makes servicing harder. The location of the servers determines the category. A converted mine using seawater belongs to the underground row. A conventional surface site near the coast using dry cooling belongs to the first row.

## How to interpret the estimates

* **Difficulty** sums five additional hurdles, each from 0 to 4, covering construction and replication, power and fiber, heat rejection, maintenance and equipment replacement, and approvals. The score describes added problems above an already difficult 100 GW terrestrial build. The points cannot be converted to months of delay or construction labor hours.
* **On Earth** the common costs are $2,500B for IT, $1,130B for conventional facilities and $543.6B for dedicated power. The marine designs retain the same firm power supply. Site-specific structures, local cables and cooling alter facility cost. Every $1M/MW change moves initial cost by $100B. The alternative cost assumptions are judgment calls. Page 2 gives their components. The favorable and adverse cases vary location costs only. They allow cheap sites and costly engineering surprises.
* **In orbit** the non-IT platform replaces terrestrial facilities and generation. At 40 kg/kW, full deployed mass is 4 billion kg. The paired launch and platform assumptions in dollars per kg are 200 and 500, 1,000 and 1,000, or 1,500 and 3,000. The platform allowance uses total deployed mass as its denominator and excludes IT purchases. The $1,000/kg reference is a satellite manufacturing analogy. The cost of a fleet that can do the same useful work is much less certain.
* **Recurring costs** are outside the upfront comparison. At an electricity price of $88.72/MWh, PUE 1.08 versus 1.15 saves 55.188 TWh and roughly $4.90B a year. At 8% over 20 years that is worth $48.1B today before additional costs. The main study's $218/kg orbital ceiling uses equivalent annual costs over a five-year spacecraft life. The $418/kg ceiling here only compares initial installations. Additional launches, downtime and hardware replacements could worsen the lifetime comparison.

## Rebuild

Run `python -B -X utf8 build.py` in this directory with WeasyPrint installed. [build.py](build.py) contains the scenario values and source URLs. [report.in](report.in) contains the narrative and browser calculator. The study assumptions are dated 21 December 2026. Changes to the assumptions require a review of the narrative figures.
