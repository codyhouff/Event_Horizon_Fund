# Inside Anthropic and OpenAI

**Event Horizon Fund · Research through December 28, 2026 · U.S. frontier labs**

[Illustrated report](Inside_the_labs.pdf) · [16 agent projects](Agent_projects.md) ([PDF](Agent_projects.pdf)) · [Interactive charts and 2030 scenarios](Lab_explorer.html) · [Data guide](data/README.md) · [Source register](data/sources.csv)

> **The labs are spending heavily on computing power while moving human attention toward oversight.** Inside the research teams, agents already write code, help colleagues and keep experiments running. The most interesting investment question is how many useful results the next dollar of computing power buys.

### Four findings that change the investment case

| Question | Best evidence I found | How I would use it |
| --- | --- | --- |
| Where does the money go? | [Anthropic](https://www.sec.gov/Archives/edgar/data/2130357/000162828026074944/anthropicpbc-424b4.htm) spent 54.5% of nine-month operating expenses on compute and infrastructure. [OpenAI’s estimated 2025 compute bill](https://epoch.ai/data-insights/anthropic-openai-compute-spend-growth) split about 51% research and 49% inference. | The first is a share of all expenses. The second divides only the compute bill. Track both development and serving demand. |
| Where do people spend time? | [OpenAI](https://openai.com/index/research-acceleration-jagged-frontier/) devoted approximately 27% of tracked research effort to post-training and 26% to infrastructure in September. [Anthropic](https://www.anthropic.com/research/ai-changing-ai-research) split eight selected technical activities roughly evenly between development and risk work in September–October. | Monitoring, reliability and safety can keep growing as more implementation gets automated. |
| What do agents actually do? | Three uses accounted for about 76% of [OpenAI’s classified coding-agent output tokens](https://openai.com/index/research-acceleration-view-inside-openai/) in the August 15 chart. They were code, technical help and running experiments. | A model can make the whole research team faster by solving mundane problems many times a day. |
| Who captures the upside? | [OpenAI’s Ohio project](https://openai.com/index/openai-joins-ports-pike-project/) specifies NVIDIA. Its [own inference chip](https://openai.com/index/openai-broadcom-jalapeno-inference-chip/) involves Broadcom and Celestica. Both can be true within one buyer. | Favor evidence of orders, utilization and profit per unit. Avoid counting a campus and the chips inside it as independent demand. |

**Portfolio decision.** Keep the current allocation decision separate from this research. The evidence supports the fund’s infrastructure thesis and a serious custom-chip alternative. It does not justify increasing the NVIDIA ceiling or adding more highly correlated suppliers on its own.

**Reading the evidence.** Filed expenses are accounting figures. Staff time comes from classified work records, agent activity from selected systems, and future capacity from announcements. The scenario model is my own. Neither lab publishes a complete company-wide ledger of staff hours and agent usage by function.

## Anthropic spent $18.8 billion on compute in nine months

[The final prospectus](https://www.sec.gov/Archives/edgar/data/2130357/000162828026074944/anthropicpbc-424b4.htm) gives two ways to divide the same $34.502 billion of operating expense for January–September 2026. The interim figures are unaudited. The totals include cost of revenue and noncash expenses.

![Anthropic expenses by type and function](figures/budget.svg)

### Two different questions about the same dollars

| Cost type | $bn | Share | Business purpose | $bn | Share |
| --- | ---: | ---: | --- | ---: | ---: |
| Compute and infrastructure | 18.808 | 54.5% | Research and development | 19.240 | 55.8% |
| Sales, marketing and partnerships | 5.529 | 16.0% | Sales and marketing | 6.619 | 19.2% |
| Other operating and administrative | 5.302 | 15.4% | Cost of revenue | 4.812 | 13.9% |
| Personnel | 4.863 | 14.1% | General and administrative | 3.831 | 11.1% |

**Columns on the same row do not map to one another.** An engineer’s compensation and cloud time can both belong to R&D. Free product usage can sit in marketing. Cost of revenue is largely compute serving customers, plus some labor and overhead. Dividing that $4.812B by $18.808B gives a rough 26% proxy for the billed-customer workload. It misses free access and overstates the compute in that one expense category.

### What changed as revenue grew

Quarterly compute expense went from $2.047B in Q3 2025 to $9.863B in Q3 2026, about 4.8×. Revenue rose from $1.382B to $16.956B, about 12.3×. Compute absorbed 148% of revenue in the first period and 58% in the second. Yet it had been only 48% in Q2 2026. The recent reversal matters to suppliers counting on sustained lab profitability.

Nine-month revenue was $33.242B. The operating loss was $1.260B. The company recorded $6.5B of short-term compute, roughly 35% of its compute expense, at a premium to comparable long contracts. Channel partner fees rose by $4.8B year over year. Other costs include a $2.1B rise in noncash donation charges. Annualizing any of those lines mechanically would be risky.

[Quarterly figures](data/anthropic_quarters.csv) · [Prospectus, management discussion pp. 155–157 and expense note](https://www.sec.gov/Archives/edgar/data/2130357/000162828026074944/anthropicpbc-424b4.htm)

## OpenAI’s compute bill and the missing denominator

OpenAI’s disclosures are less complete. I found no comparable 2026 statement that would support assigning a percentage of **all** expenses to chips, payroll, products or advertising. There is enough evidence to examine how its computing budget may have changed.

![Compute mix within each OpenAI estimate](figures/compute.svg)

| Year and evidence | Development | User inference | Total | Development share |
| --- | ---: | ---: | ---: | ---: |
| 2024 projection reported during 2024 | $4.0B | $1.8B | $5.8B | 69% |
| 2025 estimate | $8.3B | ~$8.0B | ~$16.3B | 51% |
| 2026 reported plan | $32B | $14B | $46B | 70% |
| 2027 reported plan | $65B | $26B | $91B | 71% |

[Epoch’s compilation](https://epoch.ai/data-insights/anthropic-openai-compute-spend-growth) supplies the first two rows. [The Information](https://www.theinformation.com/articles/openai-boost-revenue-forecasts-predicts-112-billion-cash-burn-2030/) reported the plans, calling the development line training. Scope can vary between years. The proportions show what that plan implied. May testimony put **2026 compute at $50B** according to [Reuters](https://www.investing.com/news/stock-market-news/openai-projects-50-billion-spending-on-computing-power-this-year-brockman-says-4660756). The $4B difference could reflect scope, timing or changed plans. Do not split $50B in the $32B/$14B ratio or count either plan as an actual result.

**Economics of free access.** Of more than $8B reportedly spent serving users in 2025, roughly $4.5B served paying users. That suggests a little over half for paying use. Free service can acquire future customers, while converting a heavy free user at too low a price can still lose money.

[Reported Q3 2026 figures](https://www.theinformation.com/articles/openai-revenue-jumps-10-billion-third-quarter/) of approximately $10B revenue and $10.9B operating loss imply roughly $20.9B of costs on that reporting basis. The loss is an operating measure reported in the press, with adjustments potentially different from Anthropic’s. Neither cash burn nor its functional breakdown follows from this subtraction.

### What does “training” buy?

[Epoch’s separate reconstruction](https://epoch.ai/gradient-updates/r-and-d-vs-training-compute) put the final large training runs at roughly a tenth of OpenAI’s 2024 R&D compute using a different ~$5B estimate. Exploratory work, smaller trials and discarded approaches also consume compute. Do not combine that denominator with the earlier $4B plan. One record training cluster is a poor proxy for all research demand.

## Where people direct their attention

![Human time mix by lab](figures/time.svg)

### OpenAI’s biggest shift was toward safety

I normalized the five series in [OpenAI’s research-area chart](https://openai.com/index/research-acceleration-jagged-frontier/) to 100% within each period. They represent documented researcher-weeks. The lab divides each person’s week equally among verified projects using messages, code changes and documents. A project receiving one hour and another receiving 39 could each receive half the credit. These are estimates of attention.

The four-week windows run January 5–February 1 and August 31–September 27, 2026. The five series together rose from 99.8 to 138 relative units. Safety and alignment rose from 16.3 to 29, accounting for roughly **one-third of the net increase**. Post-training’s share fell even though its measured workload grew about 15%. Some researchers changed assignments. New people also joined.

### Anthropic’s biggest shift was toward security

I measured the eight stacked segments in [Anthropic’s Figure 12](https://www.anthropic.com/research/ai-changing-ai-research) against the common zero line. The covered time split roughly 67% development and 33% risk work in January–February. By September–October it was about 50/50. **Security rose from about 10% to 20%** of these eight areas. The lab reports 37% more time on development and 191% more on risk mitigation. Precise growth rates should come from the lab. Chart readings are approximate, and the lab puts 90% sampling intervals on bar totals at roughly ±7%.

**Why the two safety numbers differ.** Anthropic includes operational security and abuse prevention. Its figure leaves out product work, customer serving, administration and some policy work. OpenAI estimates contributions by research staff under its own definitions. Comparing 50% with 21% as a ranking of commitment to safety would be misleading.

[Human-time estimates and chart inputs](data/human_time.csv)

## What the agents actually work on

OpenAI offers two useful views. The [September study](https://openai.com/index/research-acceleration-view-inside-openai/) reports estimated output tokens by task. The [December update](https://openai.com/index/research-acceleration-jagged-frontier/) reports the frequency of individual tasks. Here are the last points from the respective charts. The dates, sampling and units differ.

![OpenAI task volume compared with output tokens](figures/tasks.svg)

| Specific activity | Aug 15 output tokens | Nov 24 tasks |
| --- | ---: | ---: |
| Writing research and infrastructure code | 32.3% | 21.8% |
| Answering technical questions and reviewing work | 24.0% | 40.2% |
| Launching, watching and troubleshooting runs | 19.3% | 9.2% |
| Operating compute clusters | 5.4% | 9.2% |
| Other 14 categories | 19.0% | 19.7% |

The three leading token categories sum to **75.6%**. The November inputs sum to about 23.9 classified tasks per researcher per day on a 28-day average. The 9.6 daily help and review tasks illustrate why frequency and cost can give different answers. Some questions take seconds. An experiment can keep a machine busy for hours. The two columns cannot establish a shift over time or a cost per task.

**What about Anthropic?** I found no matching 18-way token split. Its [employment study](https://www.anthropic.com/research/employment-at-anthropic) identifies software as the dominant internal agent workload and describes work on scheduling, briefings and administrative work. [In its earlier survey](https://www.anthropic.com/research/how-ai-is-transforming-work-at-anthropic) of 132 technical staff, 55% reported daily debugging use, 42% code comprehension and 37% new features in August 2025. Users could select several tasks. These percentages cannot be added or treated as a 2026 budget.

[16 agent projects](Agent_projects.md) · [All 18 categories over time](data/openai_tasks.csv) · [Task group definitions](data/README.md)

## How far can a person delegate?

![Delegation in two different studies](figures/agency.svg)

**Anthropic measures who leads the work.** At automation level 4, a person can still give direction, intervene and decide whether to ship. In October, agents led 78% of analysis tasks and 74% of building tasks, versus 14% of decisions. At the broader workstream level the agent-led share rose from under 1% in February to 26% in August and about 51% by late November. The last measure covers 542 workstreams weighted using July staff time. A separate October sample found only about 14% of units proceeded end to end without a person stepping in. [Methods and figures 3–8](https://www.anthropic.com/research/ai-changing-ai-research)

**OpenAI estimates successful completion without intervention among tasks people chose to delegate.** Its updated August 1–November 24 estimates were 75.4% for monitoring runs, 66.0% for code review, 36.2% for inference software, and 32.7% for launching runs. The article’s original October text differs from its revised charts. This comparison uses the revision.

| Estimated human duration | Under 15 min | 30–60 min | 1–2 h | 2–4 h | 4–8 h | 8 h+ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| OpenAI, Nov 1–24 | 82.8% | 64.9% | 52.3% | 45.2% | 34.2% | 27.7% |

**Why a 61% success rate on decisions can coexist with very little decision-making.** Only about 0.4% of November’s charted OpenAI tasks fell in the Decide group. That small selected set can consist of routine choices. It tells us little about choosing the next model architecture. A [separate OpenAI audit](https://openai.com/index/human-oversight-of-ai-research/) found agent design decisions in one in five research conversations, with few of the most consequential judgments. Decisions appeared 16× as often in November as in April by count, while traffic rose 8×, excluding bulk workflows.

[OpenAI’s updated charts](https://openai.com/index/research-acceleration-jagged-frontier/) · [Success rates by task duration](data/duration.csv)

## The cost of running a digital research team

### Parallel work is already routine

In October, [Anthropic](https://www.anthropic.com/institute/scaling-agents) reported about 43,000 concurrent agents on its largest internal platform against roughly 5,300 employees that fall. The median research employee peaked at about ten simultaneous agents daily, up from three in March. The fraction of agents working in groups of ten or more rose from 1% to 72%. An agent is a running process. It can be short-lived, dependent on other processes, or waiting on a person.

[OpenAI’s December series](https://openai.com/index/research-acceleration-jagged-frontier/) defines one agent workday as eight hours of runtime. In the trailing 28 days to November 24 the research average reached 6.9 agent workdays per researcher per day, about **55 agent-hours**. These can overlap. A researcher does not necessarily save 55 hours or complete 6.9 times as much work.

| OpenAI research team | Jun 30 runtime days | Nov 24 runtime days | Nov usage value / non-equity pay |
| --- | ---: | ---: | ---: |
| Pretraining | 1.9 | 9.8 | 3.7× |
| Post-training | 1.6 | 9.7 | 3.9× |
| Scaling and infrastructure | 1.4 | 5.1 | 1.6× |
| Other | 0.6 | 2.0 | 0.4× |
| Research overall | 1.4 | 6.9 | 2.6× |

### A list-price bill can fall while usage rises

OpenAI’s median daily agent usage at public prices fell from about $2,453 to $1,365 between October 18 and November 24, down 44%. Blended token volume rose 3%. In September the price-based comparison was 2× non-equity pay, yet internal deployment used only 2% of research compute. Equity generally accounted for 70–80% of target researcher pay. The interactive usage charts exclude automated research fleets, which the company expects to grow.

[Anthropic’s median](https://www.anthropic.com/research/ai-changing-ai-research) reached about $23,000 daily and its 90th percentile about $252,000 through November 22, including apportioned team use. Some internal models lack prices. The lab’s alternative prices give roughly 60–350× growth since January. Coverage and prices differ too much to infer either lab’s cost advantage.

[Runtime and usage series](data/agent_usage.csv) · [Team details](data/runtime.csv)

## Does more agent work mean faster discovery?

**METR gives the most useful outside check.** Its [November assessment](https://metr.org/blog/2026-11-05-anthropic-ai-rd-acceleration-assessment/) estimated that Anthropic’s AECI trend after October 2025 was 1.9× the previous rate, with a 95% interval of 1.5–2.8× on the trend change. The team judged that AI likely accounted for much of the acceleration. Its rough 80% judgment concerns the **extra acceleration**, with substantial uncertainty. It is neither a measured share of R&D nor proof that automation caused a particular improvement.

METR had access to staff and nonpublic evidence, some of it redacted in the [detailed report](https://metr.org/anthropic-ai-rd-acceleration-assessment-oct-2026.pdf#page=2). Hiring, compute, data quality and research breakthroughs all changed. The method is strongest on work that can be checked against a clear answer. I found no equally detailed public METR assessment that establishes an equivalent lab-wide multiplier for OpenAI.

### Check every step between activity and progress

| Step | What the evidence says | What could break the connection |
| --- | --- | --- |
| Inputs | [Anthropic](https://www.anthropic.com/research/ai-changing-ai-research) estimates median agent use at API prices grew roughly 100× from January to October. | Prices, model choice and shared agents change. |
| Production | In the same comparison, code lines per contributor grew roughly 30×. | Generated code may duplicate or replace other code. |
| Useful output | The median workstream’s estimated completed work per person grew about 9×. The middle half ranged from about 3× to 25×. | Work that leaves records is easier to count. Its value varies. |
| Experiments | [OpenAI](https://openai.com/index/research-acceleration-jagged-frontier/) logged 2.83× its 2025 baseline per active experimenter in the four weeks to November 22. | More experiments can be redundant or too small to matter. |
| Capabilities | OpenAI’s revised internal index rose about 9 points in 2025 and 22 in 2026, after adding seven internal models and recent releases. | OECI and AECI use different tests and scales. Never splice the series. |

**A concrete example.** In [14 Anthropic tests](https://www.anthropic.com/institute/scaling-agents), teams of 100 agents reached 95% of their own final score about ten times faster than teams of ten while using about 14% more output tokens. At half that final score the large team used about 2.5 times as many tokens. Parallelism paid differently depending on how complete an answer had to be. The tests cannot establish a universal return to adding GPUs.

## Compute has several customers inside one lab

### A rough map for Anthropic

[Epoch AI’s analysis, page 17](https://epoch.ai/files/Scaling_for_Performance.pdf#page=17) uses approximately 26% for external inference and discusses a third-party estimate of 16% for internal inference. The latter relies on price assumptions that could be too high. Treat it as a scenario. Internal inference can include employee tools and automated research. Neither share is a direct measurement of agent-only power.

| Out of 100 units of compute | Lower internal-use example | Published high-use estimate |
| --- | ---: | ---: |
| External inference proxy | 26 | 26 |
| Internal inference assumption | 5 | 16 |
| Unassigned balance, including development | 69 | 58 |

I chose 5 to test sensitivity. Neither column is a measured chip-hour breakdown. The 26% estimate is consistent with the cost-of-revenue proxy above, so agreement between them is weak corroboration. Free use, evaluation and workload accounting complicate the residual. OpenAI’s 2% uses only research compute as its denominator and covers a specific internal deployment category. Dividing 16 by 2 would give a meaningless comparison.

### Why safety can absorb more time than computing power

In [Anthropic’s July 13–20 sample](https://www.anthropic.com/institute/measuring-pace-of-ai-development), safety accounted for about 6% of AI R&D compute and about 12% of AI-driven R&D compute. The classification credited work whose main purpose was safety and excluded safeguards classifiers. These shares can coexist with a much larger share of technical staff time devoted to risk work later in the year. Definitions, dates and resources all differ.

[OpenAI’s August estimate](https://openai.com/index/pacing-model-development-cyber-capabilities/) put monitoring overhead near 20% of the inference **being monitored**. If half of a workload needs that monitoring, the illustrative overhead is 10% of the original workload. That is a more defensible way to model demand than increasing the entire company’s compute forecast by 20%.

### Who can redirect scarce capacity?

Anthropic’s [December pilot](https://www.anthropic.com/news/piloting-a-speed-limit) restricted one new model’s use for capability improvements for 14 days. It estimated 0.3% of that model’s compute went directly to the covered work versus 12% for its predecessor’s first fortnight. Other models remained available. A lab can slow one kind of research while keeping the cluster busy.

## What each lab is preparing to do

### Anthropic is staffing the last step into the enterprise

The [prospectus](https://www.sec.gov/Archives/edgar/data/2130357/000162828026074944/anthropicpbc-424b4.htm) reports that customers generating at least $100,000 in trailing annual revenue accounted for about 74% of nine-month revenue. That is a customer-size measure. It does not identify every business subscriber. The firm’s [finance agents](https://www.anthropic.com/news/finance-agents) and [$100M training commitment](https://www.anthropic.com/news/claude-frontier-academy) point toward industry-specific rollout. The aim is to train 10,000 deployment engineers by the end of 2027, including people at partners. It does not imply 10,000 new Anthropic employees.

Its prospectus also describes **$900.9B of commitments**, substantially all tied to compute and infrastructure, including agreements entered after September 30 and leases yet to start. About $451.6B was expected before the end of 2030. About $70.7B was due in the twelve months after September 30, 2026. These amounts overlap. The narrower $320.0B obligations table on page 178 has different coverage. None of these totals equals annual cash spending or GPU sales.

### OpenAI is building a research system and a distribution business

In [its June plan](https://openai.com/index/built-to-benefit-everyone-our-plan/), OpenAI described the possibility that AI systems working alongside staff would perform a substantial portion of its research by March 2028. It set no numerical threshold. Its [December update](https://openai.com/index/research-acceleration-jagged-frontier/) anticipates larger automated research fleets. Meanwhile, [Frontier](https://openai.com/index/introducing-openai-frontier/) gives enterprises a way to manage agents, and [AWS Marketplace and Bedrock](https://openai.com/index/openai-aws-reinvent-2026/) extend distribution.

In [March](https://openai.com/index/accelerating-the-next-phase-ai/), OpenAI said enterprise represented more than 40% of revenue. In [November usage data](https://openai.com/index/enterprise-ai-in-2027/), agentic products accounted for 76% of the enterprise output tokens in its comparison, up from 38% six months earlier. This is product-level usage among selected enterprise customers, excluding other products. It cannot establish enterprise revenue share, net profit or how much work happened autonomously.

### Three milestones worth checking

| When | Evidence to seek | What would disappoint |
| --- | --- | --- |
| 2027 | Working [TPU capacity for Claude](https://www.anthropic.com/news/google-broadcom-partnership-compute) and actual deployments using the trained engineers | Capacity slips or pilots fail to expand. |
| Early 2028 | Accepted results from autonomous research projects and less review time per result | Agent sessions rise while accepted results stall. |
| Through 2030 | Contract costs track paid usage and incremental cash generation | Idle capacity, heavy discounts or repeated renegotiations. |

## A company organized around AI agents

**My base case is a company that expands its ambitions before it shrinks its staff.** When running an experiment becomes cheap, teams try more alternatives. When a promising result shows up, someone has to decide whether it is real, whether it can ship and whether a customer will pay. A mature AGI company could eventually automate more of those decisions. The following design is a testable inference from present labs.

[Anthropic’s employment study](https://www.anthropic.com/research/employment-at-anthropic) found that technical departments’ share of employees fell from 61% to 56% over a year even as technical hiring grew. Junior employees’ share within technical departments fell from 21% to 14% since early 2025. Demand for finance, sales and recruiting also grew. Growth-stage hiring and a changing product mix can explain some of these shifts.

### One possible operating model for a 100-person company

| People | Team and authority | What agents do | What the team is judged on |
| ---: | --- | --- | --- |
| 12 | Product leads choose the problems and spending limits. | Collect customer evidence and compare proposals. | Paid adoption and value of the next project |
| 24 | Research and engineering own the technical approach. | Generate candidates, run experiments and document results. | Reproduced gains per dollar |
| 16 | Compute and systems staff allocate scarce hardware. | Schedule workloads, recover failures and measure cost. | Useful output per megawatt-hour |
| 18 | Independent reviewers can stop a release. | Repeat tests, monitor live systems and flag anomalies. | Escaped errors, review delay and severity |
| 20 | Deployment and customer teams own implementation. | Integrate data, configure workflows and assist users. | Time to production, renewals and support cost |
| 10 | Finance, legal and operations set liability and capital limits. | Reconcile records and prepare decisions. | Cash recovery and losses avoided |

These are proposed roles and headcounts for a hypothetical technical business. A hospital, manufacturer or research lab would need a different mix.

### A limit on the number of useful agents

Suppose 100 agent projects each produce one candidate daily and 20% need a two-hour review. That requires 40 reviewer-hours per day. Doubling projects without improving review quality or speed creates an 80-hour requirement. Managers could improve screening, assign more reviewers or restrict what agents may release. This connects directly to [the physical implementation backlog](../post_asi/From_blueprint_to_production.md).

## What the two labs mean for the fund

**I would keep the existing allocation decision in place.** The evidence raises my confidence in multiple sources of compute demand. It also raises my confidence that buyers will try to move repeatable work to cheaper hardware. Those forces pull different parts of the fund in different directions.

### Three supplier relationships that matter

1. **NVIDIA has real commitments.** [OpenAI’s PORTS-Pike proposal](https://openai.com/index/openai-joins-ports-pike-project/) specifies about 8 GW of IT capacity and exclusive NVIDIA compute at that site, with capacity delivered over time under a 20-year lease. [Anthropic also works with Microsoft and NVIDIA](https://www.anthropic.com/news/microsoft-nvidia-anthropic-announce-strategic-partnerships). A site-specific hardware agreement is evidence of demand. It cannot guarantee future realized prices or gross margins.
2. **Custom chips are already a credible alternative.** OpenAI reports [nine months from design to tapeout](https://openai.com/index/jalapeno-first-results/) for Jalapeño. Production qualification was ongoing in August. Its [partners](https://openai.com/index/openai-broadcom-jalapeno-inference-chip/) include Broadcom and Celestica. Track sustained production volume, utilization and delivered cost. [Anthropic’s AWS agreement](https://www.anthropic.com/news/anthropic-amazon-compute) covers up to 5 GW and several chip types. [OpenAI’s Amazon arrangement](https://openai.com/index/amazon-partnership/) includes 2 GW of Trainium. These plans do not establish the mix of a future fleet.
3. **Distribution has value but fewer guarantees.** Under the [April Microsoft amendment](https://openai.com/index/next-phase-of-microsoft-partnership/), Azure remained the primary partner with conditional first availability. OpenAI can serve across clouds. Microsoft’s model and product IP license runs through 2032 on a nonexclusive basis. Revenue sharing to Microsoft continues through 2030 under a cap. Follow incremental gross profit after infrastructure costs.

### How I would monitor the target holdings

| Holdings | Reason to care | First warning |
| --- | --- | --- |
| VRT, NVT, STRL, NRG | New sites need cooling, connections, construction and power across chip types. | Projects fail to energize or cash collection lags orders. NRG needs exposure in the right market at the right price. |
| TSM, ASML, MU | Several competing chips can support fabrication, tools and memory. | Lower memory content, equipment deferrals or falling memory prices |
| AVGO, CLS, CRDO | Custom hardware and interconnects can benefit as buyers optimize systems. | Design wins fail to become profitable shipments. CRDO content needs separate verification. |
| NVDA, MSFT, META | Platform economics depend on switching costs and monetization. | Price erosion, high depreciation or weak conversion of usage to profit. META is an indirect read-through. |

[Tests for each of the 13 holdings](data/portfolio_checks.csv) · [Issuer evidence](../post_asi/compute/supplier_tests.csv)

## How much more hardware would agents need by 2030?

**The fund benefits if growth in useful work outruns efficiency gains and suppliers keep enough of the value.** A company can finish more research and spend less on chips. Use the [offline explorer](Lab_explorer.html) to change the assumptions independently.

### Three thought experiments from a 2026 starting point

| 2030 multiple of baseline | Efficiency wins | Broader adoption | Research race |
| --- | ---: | ---: | ---: |
| Accepted tasks | 4× | 10× | 25× |
| Model work per accepted task, including retries | 1.0× | 1.5× | 2.0× |
| Work per unit of installed capacity | 6× | 5× | 4× |
| Relative utilization | 1.10× | 1.10× | 1.00× |
| Required installed capacity | **0.61×** | **2.73×** | **12.50×** |
| Supplier share retained, relative to today | 80% | 70% | 60% |
| Price per capacity unit retained | 80% | 75% | 70% |
| Supplier value of that capacity | **0.39×** | **1.43×** | **5.25×** |

Required capacity equals accepted tasks times work per task divided by efficiency and relative utilization. Multiply by retained share and price for a supplier’s share of replacement value. A baseline 60% utilized becomes 66% at 1.10×. Efficiency includes algorithm and hardware improvements. Price compares equivalent physical capacity units, before applying productivity gains. The scenarios exclude changes in margins and replacement cycles.

**The middle case explains my caution.** Ten times as much useful work produces only about 1.43× as much supplier equipment value. Hold everything else fixed and cut retained share to 40%, and that figure falls to 0.82×. These examples describe a workload’s required stock of equipment. Annual orders, earnings, total data center GW and investment returns require additional assumptions.

### What I would request at the next review

Track actual compute expense relative to revenue, paid renewals, verified experiments per dollar, installed accelerators earning revenue, migration to custom silicon and cash returns after capital spending. Upgrade the thesis when these improve together. Revisit it if the labs keep announcing capacity while utilization and cash generation deteriorate.

[Scenario inputs and outputs](data/scenarios.csv) · [100 GW campus research](../datacenter_100GW/README.md) · [AECI forecast review](../AECI_data_graph/AECI_forecast_review.md)
