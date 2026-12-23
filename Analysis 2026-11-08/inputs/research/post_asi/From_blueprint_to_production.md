# From blueprint to production

**Event Horizon Fund · Research note 03 · December 23, 2026**

> A flood of designs would make it valuable to know which ones work, how to build them twice and how to keep them running. I would pursue ownership in the software that makes the second installation cheaper than the first.

### The three decisions

| Decision | First choice | Reason to change course |
| --- | --- | --- |
| Career | Interview with [Periodic Labs](https://jobs.ashbyhq.com/periodic-labs/08f2c766-fdab-41d8-b261-cfb0190a8481/) and [Arden](https://www.ycombinator.com/companies/arden/jobs/ft1wAaN-founding-engineer) in parallel. Add [Physical Intelligence](https://jobs.ashbyhq.com/physicalintelligence/1e8a741a-d415-4c34-9ac8-eda4c5393e41) and [Hadrian](https://jobs.ashbyhq.com/hadrian-automation/de3a8ce3-f688-41bc-b2e9-33bd0f3e0782) as alternatives. | Prefer the employer offering real product ownership, funded repeat demand and the stronger offer after dilution. |
| Business | Test a narrow tool that detects missing inspection data and shortens recovery after equipment faults. | Stop if every customer needs custom work or no manager can identify the cost of the failure. |
| Public stocks | Research Rockwell and Cognex for exposure beyond compute. Compare KLA and Teradyne on the cost of producing good chips. | A strong market can still produce poor returns if competition, capital spending or the price paid absorbs the gains. |

### Why the opportunity could be unusually large

Suppose a research team designing a new battery can propose a thousand credible variants before the next pilot line opens. Another design is valuable if it avoids an expensive experiment. A test platform that halves the time to validate **every** variant might matter more. An equipment maker has to sell or rent the platform profitably. A founder or employee counting on shares for wealth also needs a way to turn common stock into cash.

This note assumes a U.S.-wide search, willingness to relocate, tolerance for startup risk and a goal of exceptional wealth. The career analysis fits an engineer combining industrial robotics, production software, computer vision and field deployment. The public-stock comparison runs through December 2030. It does not require artificial superintelligence (ASI) by then.

**The timing matters.** A short-term beneficiary could be a systems integrator clearing a queue of installations. Five years later a standardized product could make the same custom work much cheaper. Seek a place that owns the product and learns from many sites.

[PDF](From_blueprint_to_production.pdf) · [Run the scenarios offline](Opportunity_lab.html) · [Employer tracker](implementation/employers.csv) · [Stock calculations](implementation/hurdles.csv)

## How a twenty-year backlog could form

“Decades of discoveries” is a hypothesis. To make it measurable, count **funded, distinct projects ready for validation**. Exclude duplicates, speculative documents and projects no one would pay to test. A credible design can still fail.

### A deliberately simple experiment

Begin with 100 projects a year and capacity to validate 100. In a new regime, use five years of annual inflows and a fixed number of equivalent validation slots. Each row starts with an empty queue. The last column shows the years needed to clear the remaining work **if arrivals stop**, at the new capacity.

| Case | Enter per year | Tests per year | Waiting after 5 years | Years to clear |
| --- | ---: | ---: | ---: | ---: |
| Design only speeds up | 500 | 100 | 2,000 | 20.0 |
| Test capacity doubles | 500 | 200 | 1,500 | 7.5 |
| Better screening removes 70% before testing | 150 | 100 | 250 | 2.5 |
| Automated labs catch up | 500 | 500 | 0 | 0 |

For each year, the ending queue equals the larger of zero and starting queue plus new projects less available slots. The first row creates 20 years of **validation work** in five years. At a 20% pass rate, that lab still sees only 20 successes a year. The remaining 2,000 projects can include many failures. If new arrivals continue to exceed capacity the queue keeps growing.

### What the arithmetic leaves out

In practice, projects differ in size. Teams prioritize high-return candidates, competitors converge on similar designs, and older plans expire. Better simulation could increase the success rate while reducing the number of experiments needed. Funding can shrink even when technical opportunities grow. With unequal projects, measure remaining instrument hours, technician shifts or pilot batches instead of counting proposals.

**Investment test.** Look first for paying customers competing for the same equipment, higher utilization, repeat orders and cash after maintenance. A spreadsheet full of untested designs provides no evidence that a new factory will earn its cost of capital.

## Where physical evidence changes the answer

The [AECI technology examples](../AECI_data_graph/AECI_technology_benchmarks.html) describe research capabilities under assumed conditions. For every technology, keep separate dates for a candidate design, a verified result and routine delivery. The following are tests for those milestones.

| Technology | Candidate | Independent proof | Repeat delivery |
| --- | --- | --- | --- |
| Pattern hair loss | A plausible treatment for a defined population | Sustained clinical benefit and tolerable adverse effects in that group | Consistent production, approval where required, affordability and patient access |
| Fusion power | An integrated plant design passes simulations | Demonstrate net electricity after plant loads, component life and maintainability | A second plant is financeable at credible cost, output and availability |
| Industrial robots | A robot completes a selected task | A customer sees good units per paid shift rise after supervision, stoppages and rework | Another site commissions it using fewer engineering hours |
| AI chips | A design meets modeled targets | Manufactured parts pass physical tests at acceptable yield | Volume production, system integration and customer software work at competitive cost |

### Evidence in both directions

[DeepMind's GNoME project](https://deepmind.google/blog/millions-of-new-materials-discovered-with-deep-learning/) identified 380,000 promising predicted structures. Other researchers independently made 736 of the predicted structures in concurrent work. Those numbers come from different selection processes. Dividing one by the other would give a misleading experimental success rate.

[Berkeley Lab reports](https://newscenter.lbl.gov/2026/12/14/berkeley-lab-delivers-genesis-mission-results-in-its-first-year/) that A-Lab processes 50–100 times as many samples daily as a person in that setting. Sample throughput can rise much faster than the pace of independently verified discoveries. This is also evidence against a permanent validation shortage.

[Pelage's AWAKEN study](https://pelagepharma.com/press-releases/pp405-awaken-trial-first-patient-dosed/) uses 12 months to assess an investigational hair-loss treatment. [Clinical research](https://www.fda.gov/patients/drug-development-process/step-3-clinical-research) can overturn the original idea. Neither this example nor an AECI score establishes a cure. The [DOE fusion roadmap](https://www.energy.gov/documents/fusion-science-and-technology-roadmap#page=112) likewise treats operation, maintenance and integrated plant performance as engineering questions requiring physical evidence.

**Where the constraint could move next.** A [2025 IEA industry survey](https://www.iea.org/reports/building-the-future-transmission-grid/executive-summary) reported procurement times up to four years for large transformers. In a faster research world, electricity, installation crews, financing and customer acceptance can each take a turn as the limiting resource.

## Which job gives you the most leverage?

**Target a founding or early software engineer role with responsibility for equipment in production.** The ideal scope starts at the sensor or controller, runs through software and ends with a measurable customer result. A job that teaches you how to sell, commission and support ten sites can be preparation for founding your own company.

| Rank | Category and search titles | Why it could pay | The question that reveals a weak role |
| --- | --- | --- | --- |
| 1 | Factory software, cell orchestration, founding engineer | One integration or scheduling improvement can spread across many production lines. Ownership can include a meaningful equity grant. | What percentage of the last three installs used identical software? |
| 2 | Robotics deployment, fleet reliability, systems integration | You see failures the model team never sees. Turning them into tests and fixes makes every subsequent robot more useful. | Can the deployment team merge changes into the shared product? |
| 3 | Autonomous lab software, instrument orchestration | More experiments create demand for trustworthy records, scheduling, fault recovery and reliable hardware interfaces. | Does the team measure verified results per machine-hour? |
| 4 | Machine vision, inspection, metrology | An automated process needs proof of quality. False rejects, missed defects and scrap have identifiable costs. | Which error costs the buyer more, and who owns the labels and data rights? |
| 5 | Hardware validation, infrastructure diagnostics | A reliable test on thousands of devices can reduce field failures. Public employers offer a benchmark for liquid compensation. | Does the role design diagnostics or primarily run a prescribed checklist? |

### The advantage to sell

A background combining fielded vision, Linux, C++ and Python, industrial controllers, research in manipulation and responsibility for a site ramp is unusually relevant here. Offer evidence of **recovery after failure, reliable throughput and faster replication**. State which improvement you personally delivered and which outcome belonged to the team.

[IFR counted five million industrial robots in factories in 2025](https://ifr.org/ifr-press-releases/news/five-million-robots-now-operate-in-factories-globally). Even if frontier AI disappoints, existing equipment already needs integration and support. For wealth creation, the risk is spending years on custom fixes that a company bills once. Ask who owns the reusable software and how its adoption affects the grant or promotion.

## Employers I would approach first

These are interview priorities under a high-upside objective. Compensation comes from specific postings observed December 23. It can change with level, location and posting status. A recruiting page supplies no evidence of what an individual candidate will receive.

### 1 · [Periodic Labs](https://jobs.ashbyhq.com/periodic-labs/08f2c766-fdab-41d8-b261-cfb0190a8481/) — Software Engineer, Autonomous Lab

**Menlo Park · $300k–$350k base plus equity.** The role connects lab scheduling, instruments, sample records and production databases. [The company](https://periodic.com/) is building automated labs for physical science. This is the most direct implementation of the thesis and offers a high cash benchmark. The [full posting](https://jobs.a16z.com/jobs/periodic-labs/software-engineer-autonomous-lab--ats-mn7dg2cpjyj51tp3bzvcnrd5m98kwy7t) allows applicants without lab experience. [Forge lists](https://forgeglobal.com/periodic-labs_stock/) a $7.5B Series A valuation in June 2026. That pricing for preferred shares says little about the upside of an undisclosed employee grant.

**Strong pitch.** Show a deployed Python service that prevents a failed capture from becoming a false success. Prepare to demonstrate PostgreSQL constraints, live schema changes, a technician-facing interface and accurate records after interruption. Hardware alone will not make up for weak web and data engineering. Ask how many experiments reach a trusted result per instrument-hour and what the grant represents after dilution.

### 2 · [Arden](https://www.ycombinator.com/companies/arden/jobs/ft1wAaN-founding-engineer) — Founding Engineer

**San Francisco · $160k–$200k and 0.50%–1.50% advertised equity.** The role connects machine controls, vision, scheduling and business systems. It has the strongest combination of disclosed ownership and fit at a very early company in this screen. [Arden's public product](https://ardentech.ai/) emphasizes coordination across factory records. The engineering ad includes factory-floor vision. The ad reports $3.7M raised. Confirm cash remaining, monthly spending and how much work is on the factory floor. Its [customer deployment role](https://www.ycombinator.com/companies/arden/jobs/jFBEvEz-founding-operator-gtm-deployment) is another way to learn sales and pricing.

**Condition for putting it first.** I would want evidence of paid repeat use, a credible cash runway, a customer reference and a grant with attractive economics at an achievable sale price. Ask to see the last deployment's engineering hours, recurring software fees and the implementation work that will disappear next time. The headline equity range alone is insufficient.

### 3 · [Physical Intelligence](https://jobs.ashbyhq.com/physicalintelligence/1e8a741a-d415-4c34-9ac8-eda4c5393e41) — Deployments Software Engineer

**San Francisco · grant and pay need verification.** This is the strongest bridge from manipulation research to robots at customer sites. The job involves reliable low-latency operation, tracing and debugging across hardware and software. Prepare a latency breakdown for a camera pipeline, including the slowest one percent of frames. Ask how long robots run between human interventions and how field failures change the shared product. A widely used robotics platform could be valuable even if the grant is small. Verify the implied ownership before valuing that upside.

## The second interview group

### 4 · [Hadrian](https://jobs.ashbyhq.com/hadrian-automation/de3a8ce3-f688-41bc-b2e9-33bd0f3e0782) — Software Engineer, Cell Orchestration

**Los Angeles or Bay Area · $268k–$321k plus equity.** This is the factory alternative to Periodic. The team connects machines, operator interfaces and production scheduling. The posting seeks at least four years of software engineering. Demonstrate code ownership across projects, backend TypeScript, and experience communicating with industrial equipment. Confirm which eligibility rules apply. Ask whether the second factory inherits the first factory's software without a proportional increase in engineers.

### 5 · [Bucket Robotics](https://www.ycombinator.com/companies/bucket-robotics/jobs/va6hXZz-forward-deploy-engineer) — Forward Deploy Engineer

**San Francisco · $100k–$120k, 0.25%–1.20% equity, up to 30% travel.** Probably the most immediate match to fielded multi-camera systems. [Bucket](https://www.ycombinator.com/companies/bucket-robotics) targets manufacturing defect detection. The salary gap is significant. Require evidence that the role creates reusable product improvements, plus enough ownership to justify the difference. Ask for installation hours per new line, false rejects and customer expansion orders.

### More routes worth comparing

| Employer and example | Why it belongs on the list | Main screen |
| --- | --- | --- |
| [Figure](https://job-boards.greenhouse.io/figureai/jobs/4618234006) · San Jose · $130k–$250k | Integration across AI, firmware, controls and hardware | Test the difference between a compelling demo and repeated useful shifts. |
| [Charge Robotics](https://www.ycombinator.com/companies/charge-robotics/jobs/puq65cb-senior-robotics-software-engineer) · San Leandro · $175k–$200k | Solar construction robots connect software directly to installed power capacity. | Verify the five-year experience requirement, site uptime and grant. |
| [Intelligence Factory](https://www.ycombinator.com/companies/intelligence-factory/jobs/gTQaSpW-founding-engineer-manipulation) · New York · $80k–$200k | Hands-on manipulation research could become core product IP. | The listing shows two different maximum grants. Require written terms, training resources and runway. |
| [Amazon Robotics](https://www.amazon.jobs/en/jobs/10450137/software-development-engineer-amazon-robotics) · Massachusetts · $143.7k–$194.4k base | Edge and cloud software with public-company stock and sign-on potential | Compare year-by-year realizable compensation and ownership of fleet software. |
| [KLA](https://kla.wd1.myworkdayjobs.com/Search/job/Milpitas-CA/Embedded-Software-Engineer_2636490) / [NVIDIA](https://nvidia.wd5.myworkdayjobs.com/en-US/nvidiaExternalCareerSite/job/US-NC-Durham/System-Software-Engineer---Data-Center-GPU-Compute-Diagnostics_JR2028394) | Inspection acquisition software or GPU diagnostics | Both are credible adjacent paths. Check real-time, driver and computer architecture depth. |
| [Lila Sciences](https://job-boards.greenhouse.io/lilasciences/jobs/4414378009) · Cambridge | A direct view of equipment reliability in automated labs | This example is second-shift sustaining work. Prefer a role shaping platform design. |

Each employer name links to an example role. [The 12-employer tracker](implementation/employers.csv) includes location, compensation where disclosed, a pitch and a question to investigate for each. Blank fields mean unknown.

## The price of taking startup risk

**Compare an actual grant with the cash you give up.** Consider four years at $325k base, the middle of the Periodic range. Give that employer's equity zero value for this test. The alternative salary and grant below are illustrative points within advertised ranges. Assume equal living costs, equal benefits, no taxes or bonuses, full vesting, 50% cumulative ownership dilution, $20k total exercise cost paid only at a profitable exit, and a 5% opportunity return on each year-end pay difference.

| Early role scenario | Initial stake | Cash gap at year 4 | Break-even exit value | Value needed to finish $5M ahead |
| --- | ---: | ---: | ---: | ---: |
| Arden · $180k | 0.50% | $625k | $258M | $2.26B |
| Arden · $180k | 1.00% | $625k | $129M | $1.13B |
| Arden · $180k | 1.50% | $625k | $86M | $753M |
| Bucket · $110k | 0.75% | $927k | $252M | $1.59B |
| Bucket · $110k | 1.20% | $927k | $158M | $991M |

### What “exit value” means here

Use the amount per common share after debt, costs and investor rights, multiplied by the matching fully diluted share count. This **common-equivalent value** can be far below the sale headline. Have the company model proceeds at several exits. [Carta explains the distribution of proceeds](https://carta.com/learn/startups/exit-strategies/waterfall-analysis/) and [how dilution works](https://carta.com/learn/startups/equity-management/share-dilution/).

At 1% initially and half retained, $1B of common-equivalent value yields $5M gross. Deduct $20k to exercise and $625k of forgone pay. The advantage is **about $4.36M pretax**. If the grant expires worthless, the disadvantage is about $625k. Comparing only those two outcomes requires roughly a 12.55% chance of the $1B outcome for equal average dollars. The actual probability is unknown. It ignores intermediate outcomes and the extra risk of unemployment.

**Compare with a public employer too.** Try a hypothetical $170k base at Amazon Robotics with $250k total in vested stock retained through year four. Against $180k and 1% initially at Arden, the break-even value falls to about $45M. The $250k is a test input. Request the actual vesting and sign-on schedule.

**What changes the decision.** At 75% dilution the $129M hurdle doubles to $258M. If liquidity waits until year eight with equal pay after year four, it rises to $156M at 50% dilution. If the higher-paying alternative delivers valuable equity too, add that value to the gap. Replace the posted ranges with written offers before making a decision.

[Check the award terms with FINRA](https://syndication.finra.org/content/questions-employees-should-ask-about-stock-awards) · [Recalculate the comparison](Opportunity_lab.html)

## The founder route and the next 90 days

**The most direct path to a large ownership stake is founding a company.** It can also pay little or nothing. I would start with a narrow industrial problem where field knowledge creates an edge. At 20% retained ownership, $25M available to common holders would yield $5M gross. At 0.5%, the same payout takes $1B. These examples omit years of forgone pay, capital at risk and failure odds. I would pursue the founder path only after paying customers confirm repeat demand.

### A product worth testing

An inspection system can silently miss images while still reporting that a job completed. Offer a read-only reliability layer that reconciles expected and received data, records which work needs review and gives operators a reliable incident history. Customers buy fewer missed inspections, fewer unnecessary shutdowns and less time spent diagnosing exceptions. No new vision model is necessary for the first test.

**Illustrative customer economics.** If a line loses eight hours per month at $2,500 in lost contribution per hour, a verified 25% reduction is worth $60,000 per year before integration costs. Charging $15,000 per year leaves $45,000 before the customer's other costs. That requires real avoided loss. If the line can make up production at no extra cost, downtime alone badly overstates the benefit.

| Time | Employment track | Ownership track |
| --- | --- | --- |
| Days 1–14 | Apply to the first five employers and two public benchmarks. Prepare one narrative about scaling a site and one about recovering interrupted work. | Interview ten quality or operations managers outside confidential relationships. Ask for the last costly failure, existing workaround and budget owner. |
| Days 15–45 | Build a synthetic, multi-camera inspection demo with a run ledger, simulated outages, reconciliation and an operator view. Report missed events, recovery time and repeatability. | Request two paid pilots with acceptance criteria and permission to measure results. Cap custom work. Use synthetic or permissioned data and separate equipment. |
| Days 46–90 | Compare offer letters, visit the operating environment, meet a customer or site lead and test how much code is reused. | Repeat at a second site. Continue only if a buyer renews or expands, measured savings justify the fee and the second install is materially easier. |

### Before accepting equity or resigning

Ask for fully diluted percentage, share count, vesting and cliff, strike, latest common valuation, preferred terms, debt, runway, refresh policy, exercise deadline and liquidity history. [Carta's offer guide](https://carta.com/learn/equity/startup-equity-calculator/) explains why a share count alone is insufficient. Check relocation, state taxes and existing IP obligations with qualified advisers. Keep personal runway separate from the fund.

## Who gets paid when a design reaches a factory?

**My first two research calls would be Rockwell and Cognex.** They answer different questions. Who controls the production line? Who can tell whether it made a good part? Both could benefit from faster invention even if a different AI lab wins each year.

### 1 · [Rockwell Automation](https://www.rockwellautomation.com/en-id/company/news/press-releases/Rockwell-Automation-Reports-Fourth-Quarter-and-Full-Year-2026-Results-Introduces-Fiscal-2027-Guidance.html) (ROK) — the installed controls

A plant manager changing controls has to consider downtime, operator training and compatibility with existing equipment. An incumbent that can add software to the installed system may keep part of the productivity gain. Rockwell reported 8% organic sales growth and 5% organic growth in annual recurring revenue for fiscal 2026. Recurring sales need to accelerate or margins need to improve considerably to make the valuation compelling.

**What I would check.** Ask integrators how often new cells keep existing controllers, how much new software a retrofit buys and whether the second installation is easier. Watch recurring revenue, Software & Control margins and free cash flow together. Open interfaces could shift the value to independent software while Rockwell still ships more units.

### 2 · [Cognex](https://investor.cognex.com/2026-11-04-Cognex-Reports-Third-Quarter-2026-Results) (CGNX) — proof of quality

A manufacturer running many short production batches must detect new defects without weeks of retraining. A vendor that makes inspection fast to configure and reliable could win a larger share of spending per line. Third-quarter 2026 sales rose 13% to $313M. The [RealSense acquisition closed December 2](https://investor.cognex.com/2026-12-02-Cognex-Completes-Acquisition-of-RealSense), after this quarter. Recheck cash returns and share count using combined results.

**What I would check.** Compare organic growth, pricing per inspection station and operating margin. Ask a buyer how often a low-cost camera running a general model now wins. If defect detection becomes free software, much of the benefit could flow to factories and robotics vendors.

### The alternative I would price first

[Teradyne](https://investors.teradyne.com/news-events/press-releases/detail/455/teradyne-reports-third-quarter-2026-results) (TER) has the lowest earnings hurdle in this screen, but just $96M of $1,306M in Q3 sales came from robotics, about 7.4%. Semiconductor test contributed $1,072M. Treat it as a cyclical test company. [KLA](https://ir.kla.com/sec-filings/all-sec-filings/content/0000319201-26-000032/exhibit991earningsrelease0.htm) (KLAC) addresses manufacturing yield earlier in the process. It generated $1.34B of free cash flow on $4.14B of fiscal Q1 2027 sales. Both warrant a downturn case before using recent earnings. Both add semiconductor exposure to a fund already sensitive to chip spending.

## Other ways to own implementation

Different bottlenecks create different cash flows. The most useful distinction is whether another installation or another use produces recurring profit for the supplier. These are operating signals from 2026, with links to the underlying reports.

| Supplier | What has actually happened | What would justify more work |
| --- | --- | --- |
| [Eaton](https://www.eaton.com/us/en-us/company/news-insights/news-releases/2026/eaton-reports-record-third-quarter-2026-results.html) · ETN | Electrical backlog rose 46% year over year in Q3. | Equipment turns into cash as plants connect. Check cancellations, working capital and pricing as capacity expands. |
| [Vertiv](https://investors.vertiv.com/news/news-details/2026/Vertiv-Reports-Strong-Third-Quarter-2026-with-Net-Sales-Growth-of-61-Organic-Orders-Growth-over-100-and-Diluted-EPS-Growth-of-91-Adjusted-Diluted-EPS-Growth-of-78-Raises-Full-Year-2026-Guidance-Across-All-Key-Metrics/default.aspx) · VRT | Q3 organic orders more than doubled from a year earlier. | Cooling, power equipment and service win repeat orders. Watch conversion to shipments and free cash flow. |
| [Thermo Fisher](https://ir.thermofisher.com/investors/news-events/news/news-details/2026/Thermo-Fisher-Scientific-Reports-Third-Quarter-2026-Results/) · TMO | Q3 revenue was $12.14B, with 6% organic growth. | Automated labs run more paid experiments and consume more supplies. Better prediction may cut demand per discovery. |
| [Danaher](https://investors.danaher.com/2026-10-21-Danaher-Reports-Third-Quarter-2026-Results) · DHR | Q3 core revenue grew 3%. Operating cash flow reached $1.9B. | More successful candidates reach production using qualified tools and recurring supplies. Examine acquisition costs and consumables growth. |
| [Intuitive Surgical](https://isrg.intuitive.com/news-releases/news-release-details/intuitive-announces-third-quarter-earnings-6) · ISRG | Q3 instrument and accessory revenue reached $1.80B, up 18%. | A concrete example of earning revenue as equipment is used. Track utilization, reimbursement pressure and competing platforms. |

### A sixth case to study for what can go wrong

[Symbotic](https://ir.symbotic.com/static-files/84f81582-e836-4c1c-8e21-b9cfc9f21065#page=23) (SYM) illustrates customer bargaining power. Walmart accounted for about 87% of fiscal 2026 revenue and 47% of backlog. Additional customers could change the mix. Look for accepted systems, positive cash flow across installation cycles and less reliance on a single purchaser. A customer that can dictate terms may capture most of the savings.

### What the fund already owns economically

The EHF target mix already links electricity, electrical connections, construction and cooling through NRG, nVent, Sterling Infrastructure and Vertiv. TSMC and ASML add fabrication exposure. I would first investigate industrial retrofits and inspection, then lab tools if usage accelerates. Another data center supplier needs to beat the existing holdings after accounting for common customers, financing conditions and construction cycles.

[Operating evidence and sources for all ten companies](implementation/companies.csv) · [FINRA on concentration risk](https://syndication.finra.org/content/concentrate-concentration-risk-0)

## What the December prices require

**What annual growth in diluted earnings per share (EPS) would earn a 12% annual price return by December 31, 2030?** The three growth columns assume different terminal price-to-earnings multiples. The final column gives the required EPS at 25×. A lower hurdle can reflect unusually high current earnings.

| Ticker | Close | EPS | P/E | At 20× | At 25× | At 30× | EPS at 25× |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| [TER](https://stockanalysis.com/stocks/ter/history/) | $223.92 | [$8.71](https://stockanalysis.com/stocks/ter/financials/) | 25.7× | 19.2% | 12.8% | 7.8% | $14.13 |
| [ROK](https://stockanalysis.com/stocks/rok/history/) | $397.36 | [$12.54](https://stockanalysis.com/stocks/rok/financials/) | 31.7× | 25.6% | 18.8% | 13.5% | $25.08 |
| [ETN](https://stockanalysis.com/stocks/etn/history/) | $329.44 | [$10.01](https://stockanalysis.com/stocks/etn/financials/) | 32.9× | 26.8% | 19.9% | 14.6% | $20.79 |
| [VRT](https://stockanalysis.com/stocks/vrt/history/) | $181.71 | [$5.35](https://stockanalysis.com/stocks/vrt/financials/) | 34.0× | 27.8% | 20.9% | 15.5% | $11.47 |
| [CGNX](https://stockanalysis.com/stocks/cgnx/history/) | $48.64 | [$1.43](https://stockanalysis.com/stocks/cgnx/financials/) | 34.0× | 27.8% | 20.9% | 15.5% | $3.07 |
| [KLAC](https://stockanalysis.com/stocks/klac/history/) | $138.40 | [$3.99](https://stockanalysis.com/stocks/klac/financials/) | 34.7× | 28.4% | 21.5% | 16.1% | $8.74 |
| [TMO](https://stockanalysis.com/stocks/tmo/history/) | $718.05 | [$18.97](https://stockanalysis.com/stocks/tmo/financials/) | 37.9× | 31.2% | 24.2% | 18.7% | $45.32 |
| [DHR](https://stockanalysis.com/stocks/dhr/history/) | $237.43 | [$6.10](https://stockanalysis.com/stocks/dhr/financials/) | 38.9× | 32.2% | 25.0% | 19.5% | $14.99 |
| [ISRG](https://stockanalysis.com/stocks/isrg/history/) | $431.72 | [$8.27](https://stockanalysis.com/stocks/isrg/financials/) | 52.2× | 42.2% | 34.5% | 28.5% | $27.25 |
| [SYM](https://stockanalysis.com/stocks/sym/history/) | $34.03 | [$0.21](https://stockanalysis.com/stocks/sym/financials/) | 162.0× | 88.4% | 78.2% | 70.3% | $2.15 |

### Reading the table

At 25×, Rockwell needs to roughly double EPS to $25.08. If instead EPS grows 15% annually, the modeled annual share price return is 8.4% for Rockwell and 6.5% for Cognex. If Teradyne's starting earnings power is 25% below trailing EPS, its 25× growth hurdle rises from 12.8% to 21.1%. For Symbotic, tiny starting earnings make a multiple comparison particularly fragile. Model mature margins and fully diluted cash flow before drawing conclusions.

### How to reproduce the screen

The ticker links to price history and EPS to financials. These are the December 22, 2026 closing prices in USD and trailing diluted EPS through September 2026, October for Cognex. Use consistent split adjustments. With **T = 4.025 years**, the required EPS is closing price times 1.12 raised to T, divided by the assumed terminal multiple. Divide by starting EPS, raise to 1/T and subtract one to find the annual growth hurdle. The model treats trailing EPS as the starting run rate.

The 12% target follows the [existing screen](screen.py). The exit multiples are sensitivities. They do not predict the market's valuation. Excludes dividends, taxes, fees and currency changes. Reported earnings can be affected by acquisition charges, tax items, dilution and cycles. Before investing, update prices, examine normalized free cash flow per share and choose a defensible multiple for each business.

[Input data and linked sources](implementation/companies.csv) · [Full calculations](implementation/hurdles.csv) · [Change the assumptions](Opportunity_lab.html)

## What would change my mind?

### Keep a quarterly record of the limiting step

| Evidence to look for | Likely winner | How I would respond |
| --- | --- | --- |
| Qualified projects wait longer for a test, while instruments run more shifts and consumables orders grow. | Lab automation, testing and recurring supplies | Move automated lab roles up. Revisit TMO and DHR using actual customer volumes. |
| Tests get cheaper, yet installations take longer and buyers pay to speed them up. | Controls, inspection and commissioning | Favor teams that own reusable software. Check ROK and CGNX for repeat deployments and stable pricing. |
| Equipment ships, then waits for a power connection or site work. | Grid equipment and experienced construction teams | Compare ETN against existing fund exposure. Check cash collected and penalties on delayed jobs. |
| Simulation removes most physical tests, or robots install other robots. | Customers or the owner of the automation platform | Reduce the weight placed on scarce labor. Test which platform keeps the savings as prices fall. |
| Research slows, customers defer new plants or pilot projects never repeat. | Vendors making existing equipment more productive | Prefer retrofit work with a measured payback. Avoid high fixed costs justified solely by a surge in orders. |

### Decide separately where to work and where to invest

A job at a small robotics company combines salary, future equity and industry experience in one business. In a funding downturn, that job, the grant and a concentrated technology portfolio can all lose value together. Treat unvested and illiquid shares as unavailable for living costs. Build a personal cash reserve for job search and relocation. Keep employer trading restrictions and any confidential information out of investment decisions.

**My decision today.** Interview for product ownership while testing the inspection idea with buyers. Keep the EHF allocation unchanged on this evidence. Revisit a stock when two successive reports support the operating thesis and a conservative estimate of per-share cash generation beats the alternatives at the price then available. A backlog by itself would never meet that test.

### Research record

Dated December 23, 2026. Employer priorities and economic scenarios are judgments. Job terms, financial point estimates and corporate disclosures are snapshots. The companion files preserve assumptions and primary links. Run `python -B implementation/build.py` from the post_asi folder to regenerate the PDF, calculator and valuation table from the local inputs.
