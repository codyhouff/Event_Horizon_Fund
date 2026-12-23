# Could ASI trigger a record compute buildout?

**Event Horizon Fund** · Research note 02 · 21 December 2026

> **My judgment is that the first superintelligent system could start a second wave of investment.** Training produces the initial capability. Running thousands of copies to do valuable work creates a separate reason to build. The strongest evidence today is for specialized tasks with cheap, reliable checks. The weakest link is the assumption that society can use every additional copy profitably.

| Claim | Assessment | What would convince me |
| --- | --- | --- |
| Intelligence becomes a commodity | Plausible for well-defined, repeatable services. | Buyers switch providers at the same quality, reliability and total cost. |
| Electricity becomes a primary input | Already essential. Delivering enough power to the right site can constrain growth. | Firms pay for firm, timely grid access even as energy per task falls. |
| Data centers become research institutions and workforces | Parts of research already run this way. End-to-end autonomy remains open. | Independent teams reproduce valuable results with falling human oversight per result. |
| Chip fabrication expands productive capacity like adding workers | Conditional on deployment, utilization and acceptance of the work. | More shipped hardware yields more verified work per week after review and rework. |

### How large is the buildout already?

![Quarterly AI computing capacity sold rose from 0.83 to 6.33 million H100 equivalents](compute/capacity.svg)

[Epoch AI’s sales estimates](https://epoch.ai/data-insights/ai-computing-capacity-additions-doubling) imply **7.6×** as much new computing capacity sold in Q2 2026 as in Q1 2024. This measures each quarter’s additions in equivalent processing capacity across six chip designers. It cannot tell us how many machines were connected to power, how busy they were or how much useful work they did.

**What I would measure.** Define a record as the largest absolute increase in operational computing capacity over a comparable interval. Track utilization, real capital spending and electricity separately. The short series above supports the scale of the opportunity. A historical record after ASI would require comparable future observations and a longer baseline.

[PDF](Compute_after_ASI.pdf) · [Change the assumptions](Compute_lab.html) · [Source data](compute/chip_capacity.csv) · [Company evidence](compute/supplier_tests.csv)

## 1. Can intelligence become a commodity?

Imagine buying a thousand correctly resolved support cases. A buyer can invite bids, run a blind quality test and switch providers if the price falls. Buying a breakthrough in battery chemistry is different. Before paying, the buyer may need a laboratory to find out whether the idea works at all. One market can become highly competitive while the other still rewards proprietary systems.

### The unit to price is an accepted result

A [study of model services by Demirer and colleagues](https://www.nber.org/papers/w34608) found substantial price differences even within comparable capability levels. They estimated preliminary short-run price elasticity slightly above one in magnitude using API data from OpenRouter and Azure. Cheaper models attracted more use, yet firms often concentrated usage with a single model. These estimates concern current API usage and cannot establish the response of post-ASI demand.

A [field study of 5,172 support agents](https://academic.oup.com/qje/article/140/2/889/7990658) found a 15% average gain in issues resolved per hour with AI assistance. This is closer to the measure a customer needs. An effect in one assisted workflow tells us little about entirely autonomous work.

**A useful procurement test** would give several providers unseen cases with identical access to context and tools. Count successful outcomes after a fixed follow-up window. Divide total spend on inference, software, review, retries and remediation by those outcomes. Track severe errors separately so average savings cannot conceal them.

### What would a tenfold drop in price do?

Assume a constant response to price over this range and hold quality fixed. Demand multiplies by ten raised to the elasticity magnitude. Multiply volume by the new price to get spending.

| Elasticity assumed | Completed jobs | What buyers spend | Possible outcome |
| ---: | ---: | ---: | --- |
| 0.5 | 3.16× | 0.32× | Savings dominate |
| 1.0 | 10× | 1× | Same budget buys more work |
| 1.5 | 31.62× | 3.16× | New uses expand the market |
| 2.0 | 100× | 10× | Formerly uneconomic projects become major buyers |

This is a sensitivity test. Extrapolating short-run estimates across a tenfold price cut would be unreliable. New products and quality changes could shift the whole demand curve.

**Why it matters for the fund.** A commodity market can create enormous demand for infrastructure while buyers keep most of the savings. The key question is whether suppliers have scarce capacity or technology that competitors cannot quickly replicate.

## 2. How important does electricity become?

Electricity can be inexpensive relative to hardware and still decide whether the hardware earns anything. A site that cannot get power cannot sell its computing time. A site that is already connected may care more about keeping its machines busy than securing a small discount on energy.

### History supports two very different outcomes

- [Masanet and colleagues](https://datacenters.lbl.gov/sites/default/files/Masanet_et_al_Science_2020.full_.pdf#page=2) estimated that global data center compute instances rose 550% from 2010 to 2018 while total energy use rose about 6%. Efficiency and virtualization absorbed much of the growth. The older workload measure differs from modern AI tasks.
- The [IEA’s 2026 assessment](https://www.iea.org/reports/key-questions-on-energy-and-ai/executive-summary) estimates electricity use at AI-focused sites rose 50% in 2025. Across all data centers, its central projection moves from 485 TWh in 2025 to about 950 TWh in 2030. AI-focused demand roughly triples in that projection. This is a scenario for the whole sector without an assumed ASI date.

### Put the fund’s 100 GW case in context

For this comparison, a gigawatt means **total facility draw at full load**, including overhead. Operating at 90% of that load on average for 8,760 hours gives the following annual energy demand.

| Facility capacity | Annual electricity | Share of IEA’s global 2030 data center projection |
| ---: | ---: | ---: |
| 1 GW | 7.88 TWh | 0.83% |
| 10 GW | 78.84 TWh | 8.3% |
| 100 GW | 788.40 TWh | 83.0% |

If 100 GW instead describes IT equipment alone, adding 20% overhead brings the figure to **946.08 TWh** at the same load factor. That approaches the IEA’s entire 2030 estimate. This comparison illustrates scale. Adding these figures to the IEA forecast would risk double counting, and an announced site or a short training run may draw power for only part of a year.

### Who captures the value of a grid connection?

The [IEA’s grid analysis](https://www.iea.org/reports/energy-and-ai/ai-and-energy-security) estimates that grid constraints could delay about a fifth of planned global data center capacity through 2030. A connected operator could earn higher rents, a generator could lock in a long contract, and a contractor waiting for a start date could lose revenue in the same quarter. Compare the date power becomes available, contract terms, fuel exposure and who pays for upgrades. Electricity demand alone cannot settle the investment case.

## 3. Can a data center act like a research lab?

The strongest case starts with tasks where many ideas can be tried at once and a separate test can quickly reject bad work. If faster discovery is worth money, a customer may choose to spend more computing time to get an answer sooner. Even modest productivity gains can change deadlines.

### Evidence from real systems

**The feedback loop already has a working example.** [Google DeepMind](https://deepmind.google/blog/alphaevolve-a-gemini-powered-coding-agent-for-designing-advanced-algorithms/) reports that a scheduling improvement its AlphaEvolve system discovered recovered an average of 0.7% of Google’s worldwide computing resources. A separate optimization reduced Gemini training time by 1%. These are company-reported results in environments where throughput is directly measurable.

**More agents can buy speed.** In one [Anthropic controlled test](https://www.anthropic.com/institute/scaling-agents), 20 agents reached the result of a five-agent team in about half the time. That implies roughly twice the agent-hours for the same milestone. Agent-hours can have different hardware costs. Across 14 internal tests the gains varied considerably. Work that can be divided cleanly scales best.

**Activity can outpace useful output.** [Anthropic’s employment study](https://www.anthropic.com/research/employment-at-anthropic) reported six interactive agent-hours per human hour by August 2026. That ratio measures activity. A business would need evidence about accepted work, error rates and review time before translating it into labor savings.

### What would a genuinely automated institution need?

| Stage | Evidence to collect | Main risk |
| --- | --- | --- |
| Choose a problem | Outside users pay for the answer or an independent panel values it. | A better benchmark score has little practical value. |
| Discover a solution | Compare against human teams at equal cost and deadline on unseen work. | Repeated trials produce a lucky result. |
| Verify and reproduce | An independent group repeats the result on a fresh case or apparatus. | The result depends on the original evaluator. |
| Use the result | A second team deploys it, accounts for failures and measures savings. | Review, compliance or physical work consumes the gain. |

[Berkeley Lab’s OPAL project](https://newscenter.lbl.gov/2026/12/14/berkeley-lab-delivers-genesis-mission-results-in-its-first-year/) connects automation to physical experiments. Track reproduced findings per month, elapsed time and total cost in participating labs. Even a perfect design can wait for equipment or scarce samples.

**What would weaken this thesis?** If agent-hours multiply while independently verified output per research dollar stagnates, more data centers may mainly produce more attempts. The most persuasive contrary evidence would come from independent customers renewing contracts after measuring actual results.

## How many workers could 100,000 GPUs support?

A model can span multiple GPUs, and a deployed model can serve many requests concurrently. [vLLM’s documentation](https://docs.vllm.ai/en/latest/serving/parallelism_scaling/) describes how these configurations vary. The useful conversion is **GPU-hours per accepted human hour of output**, including computing time spent on failed attempts, checking and retries. This parameter is unknown for ASI.

Assume 100,000 GPUs run useful workloads for 80% of each 168-hour week. That yields **13.44 million GPU-hours**. Benchmark work against the time skilled people would take at the same quality. Subtract 12 minutes of human oversight per accepted hour, then divide the remaining hours by 40.

| GPU-hours per accepted hour | Gross 40-hour weeks per week | Net after review |
| ---: | ---: | ---: |
| 100 | 3,360 | 2,688 |
| 10 | 33,600 | 26,880 |
| 3 | 112,000 | **89,600** |
| 1 | 336,000 | 268,800 |
| 0.1 | 3,360,000 | 2,688,000 |

The [AECI comparison](../AECI_data_graph/README.md) uses 121,000 person-weeks for a large technology company. Matching that volume here would require **2.22 GPU-hours or less per accepted hour** after allowing for review. At three GPU-hours the site also requires 22,400 full-time weeks of review each week. A shortage of qualified reviewers could leave machines idle.

Neither the [historical AECI relationship](https://www.anthropic.com/research/acceleration-in-ai-capabilities) nor [METR’s time horizons](https://metr.org/time-horizons/) measures concurrent paid output. They address task difficulty and success. Summing hours cannot replicate management, customer relationships, responsibility or work outside the model’s reach.

### The cost test

In this **illustrative** site, each installed accelerator carries $40,000 of IT investment with a four-year life, no resale value and a 10% annual cost of capital. Allow another $4,000 per unit annually for nonpower costs, including facilities, software and operations. Human review is already deducted from output. Value reviewer time at the same rate as the displaced work.

At three GPU-hours, 80% use and $70/MWh, the annualized cost is **$1.75B**, or **$9.37 per net hour**. Doubling the power price raises this to $9.84. Halving utilization raises it to $18.42. Shortening the equipment life to two years instead raises it to $14.95. Each comparison changes one assumption.

These costs exclude model training and any separate fee for model rights beyond the allowance. They are break-even estimates under explicit assumptions. Compare with the value of a verified output and the cost of alternatives, including error liability.

## 4. From a silicon wafer to useful work

A fab can add potential computing capacity. A useful hour still requires a working chip, memory, advanced packaging, a connected site, a capable model and a customer who can use its output. Any link can limit how fast the digital workforce expands.

### What a new factory actually adds

[TSMC’s CoWoS platform](https://www.tsmc.com/english/dedicatedFoundry/technology/cowos) illustrates the dependence on packaging and high-bandwidth memory. A fab can deliver more working dies than can be assembled into complete systems. Likewise, a warehouse full of completed servers contributes no useful hours until someone powers them up.

Suppose a project can source 100,000 good processors, package 80,000, provide memory for 75,000 and power 60,000. Assume one processor per accelerator and a fixed design. **Only 60,000 can run.** Doubling wafer supply alone contributes no additional operational capacity in this example. Raising the power limit to 90,000 brings the next constraint into view at 75,000.

| Stage | Measure this | Why it can diverge from shipments |
| --- | --- | --- |
| Production | Good dies, packaging yield and memory available per system | Yields or memory availability hold back deliveries. |
| Installation | Complete racks accepted, energized and networked | Power or cooling delays strand installed equipment. |
| Operation | Busy GPU-hours at target latency and quality | Inference demand or scheduling falls short. |
| Useful output | Independently accepted hours net of review | Human oversight and rework consume the apparent gain. |
| Economic value | Cash collected less the cost of running and replacing equipment | Falling prices or rapid obsolescence absorb the benefit. |

### Why a chipmaker and its customer can disagree

A new processor that doubles useful throughput can let a customer finish the same work with half as many units. It can also make many more projects worth doing. An incumbent supplier benefits most if customers expand, it keeps share and it retains some of the productivity gain in its price.

A custom processor can capture workloads that have become predictable. A general-purpose GPU may command a premium where requirements change quickly. Both paths need fabrication and packaging, but different suppliers earn the design margin. A shift in architecture can change stock outcomes even with identical total demand.

**What would count as expanding the productive workforce?** Track matched batches of sites after commissioning. If net accepted work rises with operational capacity across customers at a cost below human or machine alternatives, the analogy becomes useful. The measure applies only to the tasks tested.

## When more computing means less profit

Consider one standardized class of AI work over four years. Each job needs a quarter of its initial computation. A new unit can deliver twice as much computation as the original. The price of a new unit falls 20%. Assume the fleet uses comparable units at each date and holds utilization constant.

**Eight times the jobs** would keep the number of active units unchanged. **Ten times the jobs** would hold their replacement value flat. Annual purchasing depends on how fast the fleet grows and how much of it retires. A supplier’s profit also depends on its share of those purchases and its margin.

### Five paths from the same starting point

All figures are multiples of the starting level. The final three columns refer to year four. Volume is industry unit shipments during that year. Revenue and gross profit are for one hypothetical component supplier with one component per unit.

| Completed jobs | Active units | Replacement value | Volume | Revenue | Gross profit |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 3× | 0.38× | 0.30× | 0.06× | 0.04× | 0.025× |
| 10× | 1.25× | 1.00× | 1.45× | 0.87× | 0.58× |
| 30× | 3.75× | 3.00× | 6.92× | 4.15× | **2.77×** |
| 100× | 12.50× | 10.00× | 30.06× | 18.03× | 12.02× |
| 30× with severe competition | 3.75× | 3.00× | 6.92× | 2.21× | **0.74×** |

The first four rows assume the supplier keeps 75% of its original market share and gross margin falls from 60% to 40%. In the last row it retains just 40% of its original share and earns a 20% margin. These inputs are intentionally hypothetical. For example, retaining 75% of a 20% market share leaves a 15% market share.

### The same 30× demand can lead to opposite outcomes

Under severe competition the supplier’s sales more than double while its gross profit falls **26%**. With less erosion of share and margin, gross profit rises **177%**. Giving both outcomes the same stock multiple would still overlook operating costs, reinvestment, dilution and starting valuation.

The model starts with a mature fleet replacing 25% annually. Excess hardware can sit idle. New orders fill the gap after retirements. Actual fleets mix old and new chips, so the assumed efficiency gain across the whole fleet may be optimistic. The final page gives the formulas. [All annual paths](compute/fleet_paths.csv)

### A profitable supplier can still disappoint shareholders

Suppose earnings per share double in four years and the price investors pay falls from 40 times earnings to 20 times. The ending share price is unchanged before dividends. A credible stock thesis needs evidence on cash earnings per share, the cost of maintaining capacity and how much growth the starting valuation already assumes.

## Who earns money on each new rack?

The table uses public disclosures available by 21 December 2026. Growth rates compare with the prior-year period. Each company link opens the source. These businesses sell different parts of the same deployment, so their revenue figures overlap economically.

| Issuer and period | Latest evidence used | What to watch |
| --- | --- | --- |
| [NVDA](https://investor.nvidia.com/news/press-release-details/2026/NVIDIA-Announces-Financial-Results-for-Third-Quarter-Fiscal-2027/) · FY27 Q3 | Data Center revenue $107.6B, up 110%. Company GAAP gross margin 74.8%. | GPU share of inference spending, collections and gross margin. |
| [AVGO](https://investors.broadcom.com/news-releases/news-release-details/broadcom-inc-announces-fourth-quarter-and-fiscal-year-2026) · FY26 Q4 | AI semiconductor revenue $22.3B, up 245%. | Repeat custom designs and networking content per cluster. |
| [MU](https://investors.micron.com/news/press-release/2026/Micron-Technology-Inc--Reports-Record-Results-for-the-First-Quarter-of-Fiscal-2027/) · FY27 Q1 | Cloud Memory and Core Data Center revenue totaled $41.8B. | Memory per accelerator, realized price per bit and capital spending. |
| [TSM](https://pr.tsmc.com/english/news/3352) · Nov 2026 | Board authorized about $40.9B for several purposes including capacity and packaging. | Utilization, yield and returns on new capacity. |
| [ASML](https://www.investor.asml.com/news-releases/news-release-details/asml-reports-eu11.7-billion-total-net-sales-and-eu5.0-billion-net-income-q3-2026) · Q3 2026 | €3.3B in service and field options on €11.7B sales. | Wafer starts, tool orders, upgrades and service revenue. |
| [CLS](https://corporate.celestica.com/news-releases/news-release-details/celestica-announces-third-quarter-2026-financial-results-and) · Q3 2026 | Revenue $5.83B, up 83%. Adjusted operating margin 8.5% (non-GAAP). | Operating cash flow, inventory and profit per system shipped. |
| [CRDO](https://investors.credosemi.com/news-events/news/news-details/2026/Credo-Technology-Group-Holding-Ltd-Reports-Second-Quarter-of-Fiscal-Year-2027-Financial-Results/default.aspx) · FY27 Q2 | Revenue $540.2M, up 101.5%. GAAP gross margin 63.9%. | Connection count per rack and share in new designs. |

### Three ways the apparent winner could disappoint

**Accelerator design.** A cloud customer could commission a custom chip and reduce the premium it pays for general-purpose accelerators. Rising industry shipments could favor a different supplier in the same portfolio. Compare comparable cost per accepted job and the share of new installations by architecture.

**Customer financing.** [NVIDIA’s filing](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000101/nvda-20261025.htm) discloses conditional credit guarantees capped at $105B on an SB Energy buildout for an OpenAI affiliate. They depend on lease commencement and project conditions. The cap is potential exposure, with no presumption of a realized loss. Count how much risk a vendor keeps when evaluating an order.

**Equipment and memory cycles.** A shortage can support high margins just as it encourages competitors to expand capacity. If lower prices arrive before new factories pay back their costs, customers may benefit more than manufacturers. Compare inventory growth with sales and include the cash cost of bringing new capacity online.

[Supplier tests and warning signs](compute/supplier_tests.csv) include the bear case for each of the 13 businesses. These observations support research prioritization. They do not establish a fair purchase price.

## Who earns money each time the site runs?

A construction company can benefit when ground breaks. An equipment supplier can benefit again from upgrades. A generator earns under its power contract. A cloud provider or advertiser needs customers to keep paying for the results. A completed site can be a success for one business and a poor investment for another.

| Issuer and period | Latest evidence used | What to watch |
| --- | --- | --- |
| [VRT](https://investors.vertiv.com/news/news-details/2026/Vertiv-Reports-Strong-Third-Quarter-2026-with-Net-Sales-Growth-of-61-Organic-Orders-Growth-over-100-and-Diluted-EPS-Growth-of-91-Adjusted-Diluted-EPS-Growth-of-78-Raises-Full-Year-2026-Guidance-Across-All-Key-Metrics/) · Q3 2026 | Organic orders rose over 100%. Operating cash flow was $794M. | Cash conversion, service revenue and revenue per installed MW. |
| [NVT](https://investors.nvent.com/press-releases/press-release-details/2026/nVent-and-AMD-Collaborate-on-Cooling-for-AMD-Helios-Rackscale-Solution/default.aspx) · Oct 2026 | Announced a rack cooling collaboration for AMD Helios. | Shipping volumes, attachment rates and margin on repeat orders. |
| [STRL](https://www.strlco.com/news/sterling-reports-record-third-quarter-results-and-raises-full-year-2026-guidance/) · Q3 2026 | Combined backlog $6.14B, including $2B unsigned. | Signed awards, starts, customer deposits and project margins. |
| [NRG](https://investors.nrg.com/news-releases/news-release-details/nrg-energy-reports-third-quarter-2026-results-reaffirms-2026) · Q3 2026 | Reported a 1.2 GW data center power project on track. | Contracted net margin per MWh, fuel exposure and capital required. |
| [MSFT](https://www.microsoft.com/en-us/investor/events/fy-2027/earnings-fy-2027-q1) · FY27 Q1 | Foundry revenue more than tripled. Microsoft Cloud gross margin fell to 66%. | Paid usage, renewal pricing and cash flow after leases and investment. |
| [META](https://investor.atmeta.com/investor-news/press-release-details/2026/Meta-Reports-Third-Quarter-2026-Results/) · Q3 2026 | Ad price rose 14% and impressions rose 10%. Free cash flow was negative $2.12B. | Incremental ad profit, capital spending and trailing cash per share. |

### What this means for the Event Horizon Fund

The existing emphasis on chips, memory, electrical equipment, site development and energy gives the fund several ways to benefit from a buildout. It also concentrates exposure to the same customers’ willingness and ability to fund the next campus. A developer postponing one large project can affect several suppliers together.

**Illustrative concentration test.** If 80% of a portfolio is exposed to the same buildout and those holdings fall 30% together, the portfolio loses 24% even if everything else holds its value. Operators financing the projects could also decline. This arithmetic uses a hypothetical allocation and shock.

**I would retain the buildout as a central research thesis.** I would give more weight to the evidence when paying customers consume new capacity rapidly, net cost per result falls, suppliers collect cash and returns on new capital remain attractive. More spending alone would leave the allocation question open.

**I would reduce confidence** if free access and vendor credits account for most usage growth, initial orders turn into repeated deferrals, or buyers move to cheaper designs while the incumbent keeps investing at the old rate. Prices already paid for expected growth matter as much as which architecture wins.

For the next review, compare each company’s trailing cash per diluted share and capital commitments with its operating indicators. Separate supplier-financed demand from independent customer commitments. Keep a slowdown case in which AI capabilities keep improving but the rate of equipment orders falls.

## How to test the thesis again

### A quarterly checklist

| Question | Evidence supporting expansion | Evidence against it |
| --- | --- | --- |
| Are buyers treating work as a commodity? | Comparable bids converge on price and quality. Customers can switch. | Verification, integration or exclusive data keep switching expensive. |
| Is power binding? | Equipment is ready before the site is energized. Customers pay for earlier service. | Delivered capacity sits idle or power per result falls faster than use grows. |
| Is a workforce emerging? | Independent, paid outcomes grow faster than review hours. | Agent time rises while repeatable output and renewals stall. |
| Are fabs adding productive capacity? | Chip deliveries become energized racks, then verified work at attractive cost. | Inventory, packaging delays or unprofitable workloads absorb shipments. |
| Do investors benefit? | Cash flow per share and returns on new capital improve across a replacement cycle. | Margins, funding costs or dilution offset volume growth. |

### Reproducing the site example

All site inputs are illustrations. Average IT power per installed unit is 0.4 kW idle plus the busy fraction times the difference between 1.4 kW busy and 0.4 kW idle. These figures include allocated host equipment. For scale, an [eight-GPU DGX B200](https://resources.nvidia.com/en-us-dgx-software/dgx-b200-datasheet) lists maximum system power near 14.3 kW. A maximum rating does not measure average draw.

Multiply IT load by [power usage effectiveness](https://www1.eere.energy.gov/femp/pdfs/hpc_metering_protocol.pdf#page=10) of 1.20. The example averages **144 MW**, uses **1.261 TWh** annually and spends **$88.3M** on electricity. The 80% assumption concerns GPU use. The separate 100 GW illustration uses 90% electrical load. Annual capital recovery equals installed cost times r / (1 − (1 + r)⁻ⁿ), for rate r and life n. Add electricity and recurring costs, then divide by net annual hours.

### Reproducing the supplier example

Demand, software efficiency, throughput, price and relative share compound smoothly to year four. Gross margin moves in equal percentage-point steps. Required units equal demand divided by both efficiency factors. Each year, retire a quarter of installed units and buy any positive shortfall. Carry unused survivors forward. Divide shipments by initial replacement volume, multiply by unit price and relative share, then by gross margin relative to its initial level to obtain the gross profit multiple.

[Site cases](compute/site_cases.csv) · [Annual paths](compute/fleet_paths.csv) · [Methods and rebuild instructions](compute/README.md) · [Interactive model](Compute_lab.html)

This research assumes that deployment remains feasible, permitted and under human control. The four-year interval illustrates the fund’s horizon. No date for ASI, probability of arrival or portfolio change is implied.
