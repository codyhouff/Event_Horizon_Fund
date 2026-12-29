# The discovery backlog

**Ten economics papers on AI, invention and growth**  ·  Event Horizon Fund  ·  28 December 2026

> **I would write paper 1.** Give a research team enough AI to generate five times as many promising ideas. Should its next dollar buy another idea, a better way to pick winners, or another test? The most revealing evidence comes from independently checking the ideas it set aside.

For a PhD student, this has an unusual combination of advantages. It tackles the economics of a possible post-ASI world, has a measurable outcome today and can produce a dataset other researchers will want to use. A finding that the backlog contains almost nothing valuable would matter too.

| Rank | Proposed paper | What a reader would learn | Points |
| ---: | --- | --- | ---: |
| 1 | [The Discovery Backlog](#1-the-discovery-backlog) | What valuable ideas get left behind? | **19** |
| 2 | [The Cost of Getting the Job Done](#2-the-cost-of-getting-the-job-done) | How fast is reliable work getting cheaper? | **17** |
| 3 | [Who Trains the Next Expert?](#3-who-trains-the-next-expert) | Does delegation weaken future judgment? | **13** |
| 4 | [Who Pays for Compute That Never Arrives?](#4-who-pays-for-compute-that-never-arrives) | Who bears the cost of unused grid upgrades? | **11** |
| 5 | [What Does an AECI Point Buy?](#5-what-does-an-aeci-point-buy) | Can a score predict useful work out of sample? | **10** |
| 6 | [Does AI Research Compound?](#6-does-ai-research-compound) | Does today's work accelerate the next team? | **9** |
| 7 | [After the Idea Boom](#7-after-the-idea-boom) | When would discoveries raise productivity? | **8** |
| 8 | [The Cost of Thinking Alike](#8-the-cost-of-thinking-alike) | Are independent teams making the same bets? | **6** |
| 9 | [When Cheaper AI Uses More Compute](#9-when-cheaper-ai-uses-more-compute) | Does efficiency increase total energy use? | **4** |
| 10 | [Who Gets to Build the Discovery?](#10-who-gets-to-build-the-discovery) | Can access to a pilot line change a deal? | **3** |
| | **Total** | | **100** |

**For citations alone, I would pick 2.** A maintained cost series could become a standard input across labor economics, growth, industrial organization and AI evaluation. **For a job talk, I would pick 1.** It can identify a causal effect and change a real budget decision. Paper 5 offers the fastest start with these files.

The points express my priorities for an economics PhD with modest research funding and no guaranteed lab access. Citation counts and job offers are inherently uncertain. See [how I ranked them](#how-the-100-points-work) and [a first-year plan](#a-dissertation-that-can-start-now).

[PDF edition](Discovery_backlog.pdf) · [Offline reader and calculators](Discovery_backlog.html) · [Ranking data](ranking.csv)

---

## What the research folder can establish

**The archive has unusually good records of forecasts and assumptions. Its most valuable missing table would follow every proposed project through selection, testing and actual use.** Building that table could be the PhD contribution.

### Three different clocks

**Capability.** AECI is Anthropic’s version of the Epoch Capabilities Index. [Jones and coauthors](https://www.anthropic.com/research/working-papers/2026-04) use it to study how automating research might accelerate AI progress. The local [history](../AECI_data_graph/AECI_history.csv) lists 21 models. Twenty use internal dates. The [threshold review](../AECI_data_graph/AECI_threshold_review.md) explains why 250 cannot establish artificial superintelligence (ASI). The [technology list](../AECI_data_graph/AECI_technology_benchmarks.csv) contains 50 subjective scores and eight open questions. None is an observed discovery date.

**Access.** A model can exist inside a lab weeks before an outside team can buy it. Record the first usable date, contract terms, tool access and actual adoption separately. The [lab tables](../AI_companies/data/README.md) give activity snapshots and selected assignments. Of 162 task rows, 72 concern tokens and 90 concern counts. Combining the two into one productivity series would change units midstream.

**Use.** A verified method may sit for years before a second firm adopts it. Even the [campus tracker](../datacenter_100GW/campuses/README.md) separates operating capacity from planned expansion. Record the first independent check, first use and repeat use at a different site.

### Where the economics frontier actually is

| Existing evidence | What I would still want to know |
| --- | --- |
| [AI in R&D](https://www.nber.org/books-and-chapters/economics-transformative-ai/artificial-intelligence-research-and-development) models task shares, productivity and bottlenecks. [The Verification Bottleneck](https://arxiv.org/abs/2611.02265) studies peer review in equilibrium. | How many high-return projects would an independent audit find in a real queue? |
| [Writing Code vs. Shipping Code](https://www.nber.org/papers/w35275) follows intermediate work through finished releases. [DeepMind’s science survey](https://institute.deepmind.com/essays/bending-the-curve-of-discovery-ai-in-science-today-and-tomorrow/) reports downstream constraints. | Would an extra testing budget improve the final choice enough to pay for itself? |
| [Research on AlphaFold2](https://www.nber.org/papers/w36045) examines whether AI changes which scientific questions get studied. | Did an idea disappear because it was weak, redundant, unfunded or waiting for a scarce test? |

**A live example of the missing denominator.** [Anthropic reports](https://www.anthropic.com/conjectures) tens of thousands of candidate findings and a public catalog of several hundred. The grant ceiling of $100 million tells us neither how much was spent nor how many viable projects are waiting. Following the catalog alone misses everything filtered out before publication.

These are targeted comparisons with close substitutes, including working papers, preprints and lab reports. The strongest opening I found is randomized capacity combined with a blind audit of discarded alternatives.

---

## How many years of discovery could pile up?

The [blueprint note](../post_asi/From_blueprint_to_production.md) assumes 500 distinct, funded, test-ready projects and 100 tests per year. Start empty. Each year, retire obsolete waiting projects, add arrivals and test up to capacity. Here every project uses one slot. For unequal projects, track remaining test hours. A second queue can form when verified discoveries wait for factories or customers.

| Five years of inflow | Arrivals / yr | Tests / yr | Waiting | Years of work |
| --- | ---: | ---: | ---: | ---: |
| Designs accelerate | 500 | 100 | 2,000 | 20.00 |
| Testing capacity doubles | 500 | 200 | 1,500 | 7.50 |
| Only 30% qualify after review | 150 | 100 | 250 | 2.50 |
| Testing keeps pace from day one | 500 | 500 | 0 | 0.00 |
| 20% of old projects expire each year | 500 | 100 | 1,345 | 13.45 |

**What “20 years” means.** Divide the remaining stock by current annual capacity. Clearing it in exactly that time requires arrivals and expiration to stop. With continued arrivals of 500, adding enough capacity to test 500 a year freezes the stock at 2,000. Expanding to 600 clears it in 20 years. At 100, the stock keeps growing. A shorter queue caused by obsolescence can mean lost opportunity.

### A new calculation using the AECI paths

Suppose, purely for illustration, that arrivals jump to 500 at score 220 and capacity rises from 100 to 600 at 300. With continuous flows and no expiration, the buildup equals **400 × the gap in years**. I subtracted the two crossing dates within each [reconstructed case](../AECI_data_graph/AECI_reconstructed_cases.csv) before taking medians.

| Scenario | Cases | Median gap | Middle half | Waiting at 300 | Years to clear at 600 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Rising elasticity | 108 | 6.9 mo | 3.8–10.4 | 230 | 2.30 |
| Constant elasticity | 108 | 17.6 mo | 12.3–21.8 | 586 | 5.86 |
| Pooled | 216 | 11.3 mo | 7.0–18.0 | 376 | 3.76 |

**The faster AI path gives a smaller backlog here** because it also brings the assumed testing expansion forward. If building facilities takes five calendar years regardless of AI progress, both paths give 2,000 waiting. Moving the assumed start to 250 cuts the pooled median stock to 203. Which activities actually speed up is the question to estimate.

The dates are scenario markers. The cases carry no probability interpretation. No evidence ties either score to either flow. [Timing calculations](timing.csv) · [Annual stocks](backlog.csv) · [Original forecast review](../AECI_data_graph/AECI_forecast_review.md)

---

## 1. The Discovery Backlog

**19 points · Innovation economics · My choice for the job market**

> **Proposed question** — When AI makes research proposals cheap, does an extra dollar spent testing them create more value than an extra dollar spent generating them?

Imagine 50 proposed fixes to a firm's inventory forecasts. It can seriously test four. One of the remaining 46 would cut shortages by half. A study of funded projects alone could never tell you that. In another firm the other 46 might be minor variations on methods already rejected. The queues look identical. The returns to expanding capacity are completely different.

### The experiment I would run

Use teams solving independent demand-forecasting problems. Start with historical data and a hidden future period. Give every team the same base resources. Randomly assign two equal-cost additions in a factorial design. Block by prior skill and problem difficulty.

| Assigned budget | Ordinary validation | Extra validation |
| --- | --- | --- |
| Ordinary generation | Base case | More independent checks |
| Extra AI generation | More candidate methods | Both additions |

**Set the sequence before starting.** First assign AI credits usable only for generating methods. Freeze the methods, duplicates and initial rankings. Then reveal the randomized validation allowance, such as extra analyst time to check performance on a second historical window. Each team chooses one method. Log a deadline and a fallback forecast for noncompletion. Keep audit staff and final outcomes hidden until every choice is locked.

**Primary outcome.** Score the chosen method on fresh data using a prespecified cost for stockouts and excess inventory. Report savings against a common baseline per assigned team, including failures. Use the same unit cost schedule across arms and subtract research costs separately. With synthetic prices, label the savings simulated.

**Economic test.** Compare the extra gain from testing in the high-generation arm with its gain in the ordinary arm. This difference of differences measures complementarity. Compare each arm’s net gain per dollar to recommend a budget. The interaction alone cannot tell a manager which expense pays more.

**Why this could travel.** Growth economists need a way to measure research productivity. Firms and grant agencies need to value a rejected alternative. A public dataset of candidate histories, choices, test costs and hidden outcomes could support both. [Research on scientific risk taking](https://www.nber.org/papers/w31409) and [AI idea generation](https://arxiv.org/abs/2607.27553) make the selection question especially important.

---

## How to find the valuable ideas that got away

**Audit the entire candidate pool when scoring is cheap.** Otherwise, draw a random sample of deferred projects within prespecified score bands. Save inclusion probabilities and pay for the audit outside each team's budget. Evaluate chosen and deferred candidates to the same standard. Hide treatment, author and initial rank from evaluators.

Estimate how many distinct shelved candidates would beat the team's choice by a meaningful margin. Weight sampled wins by inverse selection probability. That estimates a count under the audit protocol. It cannot recover the very best missed idea from a sparse sample. For rare winners, report uncertainty and validate apparent gains on another holdout. Multiple good alternatives to the same decision cannot all be cashed in.

**What is one more test worth?** Suppose a test costs $5,000 and a win saves a net $100,000 over the current best option, excluding the test fee. With no other benefits or costs, break-even is a 5% chance of winning. The relevant chance belongs to the next candidate in line. A 20% success rate among the projects selected first could coexist with a 1% chance for that candidate.

### I tried a miniature version on the fund's forecasts

Each of three [historical cutoffs](../AECI_data_graph/AECI_backtest.csv) has six forecast methods. Rank them by error at the next observation, admit either one or four for further review, and pick the finalist with the smallest error at the first observation at least 90 days out. Check that choice at 180 days or more. Lower absolute error wins.

| History available | First / review / final days | Shortlist of 1 | Shortlist of 4 | Best of six in hindsight |
| --- | --- | ---: | ---: | ---: |
| 8 observations | 31 / 128 / 195 | 4.35 | 4.35 | 4.35 |
| 9 observations | 36 / 97 / 197 | 9.22 | 3.86 | 1.86 |
| 10 observations | 61 / 100 / 219 | 10.37 | 10.37 | 10.37 |

In the middle row, the eventual winner ranked fifth at day 36. Even reviewing all six at day 97 would have selected the pooled method over that winner. **A bigger shortlist can help while the screening test itself remains poor.** All of the gain comes from one row. These windows overlap, use a later data vintage and were explored after the fact. This is a demonstration, with no causal evidence about AI. [Every shortlist size](screening.csv)

### What would change my recommendation?

A nearly empty pool of valuable omissions plus tight bounds on gains from extra tests would favor better generation, or smaller budgets. Many omissions and no gain from extra tests would point toward poor selection. In that case, randomize the screening rule next. If a digital tournament cannot reproduce costly review, seek an engineering partner with an oversubscribed test facility before claiming anything about physical science.

---

## 2. The Cost of Getting the Job Done

**17 points · Economic measurement and labor · Best citation prospect**

A model provider halves the token price. Its new model thinks longer, makes a different mix of mistakes and requires a senior employee to sign off. Did the price of a finished task go down? A reliable, regularly updated answer could anchor many other papers.

### Build a price series for a fixed service

Start with three families of paid work a small university team can verify independently. Reconcile a ledger, reproduce a statistical table and check a vendor’s invoice against a contract. Use synthetic or licensed records, rotating unseen variants and a fixed deadline. Define acceptable accuracy and a ceiling on serious errors before collecting results.

**Unit cost** equals total spending on attempts, tools, retries, paid review, corrections and human fallback divided by the number of jobs delivered to standard on time. Include spending on failed attempts. Report completion and error rates alongside cost. A workflow below the reliability floor is ineligible for the main comparison. Publish the failures and the all-human fallback price.

| Worked example for 100 assignments | First model | Later model |
| --- | ---: | ---: |
| Machine charges, including retries | $200 | $100 |
| Review, correction and fallback | $300 | $550 |
| Delivered to standard | 100 | 100 |
| Cost per delivery | **$5.00** | **$6.50** |

Machine charges halve and the service becomes 30% more expensive. This is illustrative. The [fund's site scenarios](../post_asi/compute/site_cases.csv) make a related point. Raising assumed review from 20% to 50% takes infrastructure cost per net hour from $9.37 to $14.98. That calculation excludes the full payroll cost needed here.

### How it improves on a benchmark

[GDPval](https://arxiv.org/abs/2510.04374) evaluates outputs on professional tasks. [Epoch](https://epoch.ai/publications/the-plunging-price-of-thought) estimates falling prices at comparable capability. [Gans](https://www.nber.org/papers/w34712) shows how average performance can misstate value in a specific workflow. Measure the procurement cost of meeting a service guarantee, with independent reviewers randomized across blinded outputs.

Publish the cost of the same base-period quantities over time, with overlap tasks when forms rotate. Vary wages and task weights. If rankings reverse across reasonable baskets, release sector series. **Career value** comes from defensible measurement, a public data release and maintenance. A leaderboard alone would be a thin job talk.

---

## 3. Who Trains the Next Expert?

**13 points · Labor economics and education · Best alternative job talk**

A junior analyst learns by doing work a senior analyst later checks. Once an agent can draft the analysis, a firm can save money by skipping that first step. Five years later, where will it find someone who can catch the agent’s most consequential mistake?

### The missing price of delegation

[Anthropic’s coding study](https://www.anthropic.com/research/AI-assistance-coding-skills) examined mastery minutes after practice. [An apprenticeship field experiment](https://www.iza.org/publications/dp/18999/task-expansion-with-generative-ai-experimental-evidence-on-middle-skilled-early-career-workers) studies which tasks trainees can perform with AI. The open question I would pursue is **how much a firm has to spend today to produce a competent independent reviewer later**.

Recruit paid research assistants or business analytics trainees. Randomize teams to three equal-time training protocols over six weeks. Block by a baseline skills test and give everyone the same feedback budget.

| Practice regime | Training assignment | Economic purpose |
| --- | --- | --- |
| Independent | Draft an analysis, then receive feedback | Cost and skill baseline |
| Delegation | Start from an AI draft, then correct it | Current output gains |
| Protected practice | Commit a prediction and reasoning before seeing the draft | Estimate the cost of preserving judgment |

Measure training output, supervisor minutes and corrections. Six and twelve weeks later, test everyone on unfamiliar reports from another team. Include correct reports and realistic errors such as a changed denominator or a misleading sample. Score the cost of missed errors **and** false alarms. Hold tool access fixed within each follow-up test, including one unaided assessment.

### What would make this a labor paper?

Translate the experiment into the number of paid practice hours per trainee reaching a prespecified reviewer standard. Estimate assignment effects, account for team clustering, pay for follow-up and bound what missing trainees could change. Promotions and wages require a longer employment panel.

The [lab activity data](../AI_companies/Agent_projects.md) help design the work sample. They do not show skill loss. If protected practice delivers the same delayed performance at lower cost, firms have a concrete training policy. If full delegation performs equally well with tight uncertainty, the feared apprenticeship loss is smaller in this setting. This is a strong labor, education and people-analytics signal.

---

## 4. Who Pays for Compute That Never Arrives?

**11 points · Energy and public economics · Best regulatory and policy option**

A utility builds a substation for a promised customer. The customer delays opening, draws half its contracted load or abandons the site. The incidence of that missing demand depends on the tariff, collateral and the ability to reuse the equipment.

### Why a fresh paper could matter

An [MIT CEEPR working paper](https://ceepr.mit.edu/workingpaper/who-pays-for-growth-evidence-from-datacenters-and-the-grid/) finds higher retail rates following entry. [A separate instrumental-variables study](https://arxiv.org/abs/2606.19777) estimates a modest average decline over a different sample and design. Both signs are economically plausible. Extra sales can spread fixed costs. A load that fails to materialize can leave costs behind.

The [campus file](../datacenter_100GW/campuses/campuses.csv) gives 79 US leads, including 18 awaiting first capacity. It records about 13.55 GW of online US IT capacity and 21.47 GW of scheduled additions. The global [phase file](../datacenter_100GW/campuses/phases.csv) mixes 519 historical estimates and 106 projections. **None of those quantities establishes contracted utility demand or an unpaid bill.** Freeze the announced schedule now. A tracker that overwrites prior dates will hide the very delays this paper needs.

### Follow the dollars through one rate case

Build a dated panel of electric service agreements, committed upgrades, actual draw, minimum payments, cancellations, reuse and commission cost recovery. Start with [AEP Ohio’s tariff process](https://www.aepohio.com/company/about/rates/data-center-tariff/). Match each facility to its actual utility. Use [EIA-861](https://www.eia.gov/electricity/data/eia861/index.php) and [monthly data](https://www.eia.gov/electricity/data/eia861m/) as utility-level cross-checks. Audit household tariffs at fixed consumption.

**First result.** For each delayed project, compute the present value of dedicated costs net of contributions, enforceable payments and reuse. Trace the fraction the regulator actually assigns to other customers. Treat unrecovered developer or shareholder losses separately. Report bounds when terms are confidential.

**Causal extension.** If a binding eligibility date creates comparable projects on both sides, test for strategic filing, other tariff changes and pre-existing trends. Examine neighboring systems exposed to shared transmission costs. A date chosen by developers may defeat that design. Then publish the accounting bounds and leave the tariff effect open.

A positive net exposure despite strong guarantees would be especially informative. The paper ranks fourth because new rules need time to generate observed losses. Its painstaking institutional work would be valuable to regulators and energy economists.

---

## 5. What Does an AECI Point Buy?

**10 points · Forecasting and economic measurement · Fastest start with this archive**

> The most useful AECI paper would publish a forecast before the next model is available and say how much better it expects that model to perform on work nobody has shown it.

The archive’s [four curves](../AECI_data_graph/AECI_crossings.csv) put score 300 anywhere from January 2028 to June 2030. Even a perfect prediction of the score leaves open whether a firm will save time. [Anthropic](https://www.anthropic.com/research/measuring-capabilities-pacing-frontier) discusses measurement limitations, and [Epoch’s benchmark review](https://epoch.ai/publications/what-do-economic-value-benchmarks-tell-us) asks what real-work scores convey.

### First, audit the apparent sample size

| [Backtest](../AECI_data_graph/AECI_backtest.csv) | Forecast rows | Distinct target dates | Actual lead |
| --- | ---: | ---: | ---: |
| Next observation | 10 | 10 | 3–61 days |
| At least 90 days | 6 | 4 | 91–128 days |
| At least 180 days | 3 | 3 | 195–219 days |

At 90 days, some predictions are scored against the same realization. Even distinct dates share training histories. The archive uses a later index vintage. A large panel of tasks cannot manufacture independent model releases.

### Make providers compete against a calendar

For each newly accessible model, timestamp the first public score, release, price and available tools. Freeze unseen assignments across several occupations. Fix the per-task budget and predict the fraction passing blind review by the deadline. Use a model’s **then-available** score only. Record missing or revised scores as such.

Compare a calendar trend, the last model’s success rate, a score-only prediction and one using task-specific results. Separate the error in predicting a future score from the error in translating a known score into work. Score probabilities by mean squared prediction error, rotating whole releases out in time order. Check held-out occupations, sustained performance and uncertainty across releases.

**A publishable failure** would show that the index adds little beyond date and price, or only predicts specific tasks. If almost no new releases have comparable public AECI, broaden the study to separately reported indices with their own scales and preserve the original AECI test. A data archive with timestamped misses could outlive the index itself. The economic signal is weaker if the paper stops at curve fitting.

---

## 6. Does AI Research Compound?

**9 points · Research productivity and growth · Highest upside with a lab partner**

A research agent might finish twice as many experiments this month. It might instead discover a way to halve the cost of every experiment next month. A growth model treats these gains very differently. This paper would separate them.

### The open parameter is a spillover across rounds

[Jones and coauthors](https://www.anthropic.com/research/working-papers/2026-04) connect research inputs to capability growth. [The economics of recursive self-improvement](https://arxiv.org/abs/2609.15802) traces feedback through elasticities. [Anthropic's team experiments](https://www.anthropic.com/institute/scaling-agents) examine how much sooner larger groups of agents reach a given result. Estimate how much of a first team's gain survives transfer to a second, independent team.

Use a university computing cluster and a fixed set of numerical forecasting or data-processing tasks. Randomly assign teams extra AI assistance or ordinary tools. Require each team to leave a reproducible package, including abandoned attempts and execution costs. Archive empty packages as outcomes too.

| Round | Randomization | Key measure |
| --- | --- | --- |
| 1 | Added AI assistance | Cost and time to hit a held-out accuracy target |
| 2 | No package, ordinary-team package or AI-team package | Cost to reach the same standard on a new problem |
| Transfer check | New team and unfamiliar data family | Whether time savings survive another setting |

Match packages to downstream teams by lottery within task family, including failed efforts. Give recipients identical time and computing budgets and mask provenance. Estimate success by the deadline and capped spending. Excluding failures would reward methods that occasionally work cheaply. Compare receiving an AI-assisted package with an ordinary one to isolate the added value of upstream assistance.

### What would settle the narrower question?

A large first-round gain that disappears on transfer supports faster one-off execution. Persistent spillovers after paying for documentation and review support compounding. The strongest version repeats the transfer for several rounds.

The [fund's matched model data](../datacenter_100GW/training/evidence/paired_models.csv) give six score–compute pairs, only two with peak power. That is too little to estimate a feedback elasticity. A controlled transfer effect is publishable in its own right. Inferring an economy-wide acceleration would require evidence on adoption, replication and how gains evolve as methods accumulate.

---

## 7. After the Idea Boom

**8 points · Macroeconomics and growth · The most ambitious post-ASI paper**

Imagine two economies with the same burst of ideas and similar growth five years later. One has a warehouse of excellent inventions waiting for tests. The other has already discarded almost all its new designs. Only the first has a strong case for a crash program to build testing facilities. How could a policymaker tell them apart?

### Build a model in which ideas can go stale

Track three stocks by the year projects enter. Each year, researchers decide what to propose, a testing sector decides what to validate, and producers decide what to install. Investment expands testing capacity after a delay. Let expected value decline with age, duplication and rival entry. Allow successful inventions to improve the testing technology itself.

| Stock | Evidence that identifies the transition | Most important rival explanation |
| --- | --- | --- |
| Test-ready proposals | Dated entry, withdrawals, wait time, audit yield by age | Duplicate or deteriorating ideas |
| Validated designs | Independent pass, time to first paid installation | Low demand or financing constraints |
| Productive installations | Second user, operating costs, realized output | Learning, maintenance or local subsidies |

[Idea productivity](https://www.nber.org/papers/w23782), [innovation networks](https://www.nber.org/papers/w35155), [weak links](https://www.nber.org/papers/w36050) and [diffusion lags](https://www.nber.org/papers/w12314) are established areas. Make the new contribution a test of whether vintage-specific decay and observed capacity investment improve predictions of adoption after a surge in ideas.

### Make the model risk being wrong

Begin with one class of industrial automation projects. Obtain dated intake, acceptance tests and installations from an integrator. Use early cohorts to estimate waiting, exit and adoption. Predict a later cohort’s repeat installations before fitting it. Compare a model with no queues and one with fixed capacity. Treat unavailable projects as censored where appropriate. Explicit cancellations are exits.

Use [the delivery scenarios](../post_asi/delivery_scenarios.csv) as a check. A tenfold speedup in design, where design takes 20% of a year, still leaves 9.84 months. Doubling the speed of the rest cuts that to 5.04. Many teams working in parallel can raise throughput even when an individual project takes months.

**Why seventh?** It could become the dissertation’s big synthesis. Without measured waiting times, abandonment and new capacity, very different growth paths can fit the same observations. Report ranges for output and the value of faster testing, conditional on those inputs.

---

## 8. The Cost of Thinking Alike

**6 points · Economics of science and organizations · Best small-team experiment**

A lab director can fund ten teams using the strongest model or spread them across models and independent human starts. The weaker individual researcher can be worth hiring if that person succeeds in cases where everyone else fails.

### Price the value of an independent attempt

[Research on creative writing](https://doi.org/10.1126/sciadv.adn5290) studies individual creativity and collective diversity. [A many-analyst study](https://arxiv.org/abs/2606.11456) investigates whether coding agents make empirical methods converge. The question for a research manager is what an extra independent approach buys at a fixed budget.

Create portfolios of teams tackling the same forecasting or statistical inference problem. Randomize portfolios to one shared model, a mix of model families, or independent human plans followed by the same model. Rotate providers across the shared-model arms so differences in average model quality can be measured. Equalize total spending and information. Keep teams separate until submission.

**Primary outcome.** Score the method the portfolio actually selects using an identical review procedure. Test it on unseen outcomes. Also publish the best available performance in each portfolio. The gap between these two measures tells a director whether the missing input is variety or selection skill.

| If each of five teams succeeds 20% of the time | Chance at least one succeeds |
| --- | ---: |
| Perfectly shared success and failure | 20.0% |
| Independent outcomes | 67.2% |

The independence calculation is one minus 0.8 to the fifth power. Both rows have one expected success. Neither assumption describes a measured team. A selector can still miss the winner.

### Stress tests and payoff

Use multiple problems with known outcomes. Measure joint failures within problems so that a few universally hard cases do not masquerade as shared reasoning. Remove near-duplicates, adjust for common training examples and compare equal-time with equal-cost portfolios. Infer uncertainty at the randomized portfolio level, allowing for repeated problems.

The [16 agent assignments](../AI_companies/data/agent_projects.csv) are a menu of settings. They contain no independent attempt histories. This could make a good experimental economics paper if diversity changes realized returns. A finding about different wording alone is unlikely to be durable.

---

## 9. When Cheaper AI Uses More Compute

**4 points · Industrial organization and energy · Strongest with a platform partner**

A firm doubles the number of jobs it can complete per unit of computing. Engineers then decide to try more things. How much of the initial saving survives after users change the scale and type of work?

### Separate price, efficiency and total demand

[Demirer and coauthors](https://www.nber.org/papers/w34608) already study API prices, switching and short-run demand using two platforms. The [fund’s inference scenarios](../post_asi/inference_scenarios.csv) convert completed jobs into equipment needs. The open measurement problem is to connect a change in efficiency to spending and metered resource use for complete customer workflows.

**A useful identity.** With consistent units, total energy equals completed jobs multiplied by energy per completion, including the energy spent on failures. If energy per completion halves, a 50% increase in volume leaves total use 25% lower. Tripling volume raises total use 50%. A token price cut tells us neither quantity.

### A field experiment that separates the channels

Within a consenting platform or campus computing service, randomize eligible accounts to different marginal prices and, independently, a more efficient execution option. Verify comparable quality, latency and availability on a fixed basket first. Separate the customer’s bill from the actual resource cost. Fix or record usage caps and examine whether the experiment changes queue times for other customers.

| Channel | Log per randomized account and week |
| --- | --- |
| Existing jobs | Comparable deliverables, retries, delay and paid review |
| New demand | New workflows, active days and previously inactive accounts |
| Substitution | Other providers, self-hosted runs and moves across time |
| Physical input | Accelerator time and metered energy with stated boundaries |

Follow usage beyond the promotion. Include zero-use accounts and compare totals by assignment. A discount may simply shift traffic between providers or weeks. Without external spend records, report a platform response. Without meters, report computing time and avoid a claim about electricity.

**What would move it up the ranking?** An agreement covering account histories, independent efficiency changes and facility measurement. Few students will have all three. With only public list prices and token totals, the best version of this project is out of reach.

---

## 10. Who Gets to Build the Discovery?

**3 points · Industrial organization and innovation · A high-value option if data open up**

A patent owner can license a design to the highest cash bidder or to a manufacturer with a pilot line available next month. If competitors can rediscover the idea soon, speed may be the most valuable term in the deal. What is early access worth?

### Put the contract and the factory in one dataset

The fund’s [commercialization note](../post_asi/Who_gets_to_build.md) offers a useful set of routes from idea to production. [Gans, Hsu and Stern](https://www.nber.org/papers/w7851) studied cooperation with incumbents, and [work on patent delays](https://www.nber.org/papers/w13234) examines the timing of licensing. The proposal here is to estimate whether scarce implementation capacity changes who wins a deal and how fast a product arrives.

Start with one university technology transfer office or manufacturing consortium. Seek a complete cohort of eligible disclosures, including abandoned inventions and negotiations without a deal. Link competing offers to the dates when pilot capacity was actually available.

| Stage | Variables that matter |
| --- | --- |
| Disclosure | Technology class, maturity, AI use recorded at entry, other known teams |
| Offer | Upfront payment, royalties, exclusivity, capacity commitment, delivery date |
| Implementation | Test booking, verified run, first customer, repeat order, lapse |

### The hard part is selection into early access

Fast builders may receive the best inventions. Look first for an existing lottery for scarce pilot slots, or offer additional slots by lottery among equally eligible applicants with the partner’s agreement. Estimate how winning access changes the chance of a signed deal and first paid production by a fixed horizon. Include projects with no buyer. Check whether winners displace other projects.

An offer lottery identifies the effect of access. Estimating willingness to pay also needs competing bids or defensible price variation. Pre-existing AI use is a source of heterogeneity. A causal statement about AI use requires its own design.

**Why last?** Public deal announcements omit most failed negotiations. Without the denominator and credible variation, a striking case study would have limited force in an economics interview. With complete rival bids and slot allocation records, I would move it into the top tier. Its strength is the connection between bargaining, investment and diffusion.

---

## How the 100 points work

I allocated three budgets across the ten proposals. They reflect my judgment about a student aiming for a research career in economics, with an interest in industry and policy jobs. A one-point gap is a close call. The points are priorities, with no conversion to expected citations, acceptance odds or salary.

| Paper | Reach | Hiring | Feasibility | Total |
| --- | ---: | ---: | ---: | ---: |
| 1 · Discovery backlog | 9 | 8 | 2 | **19** |
| 2 · Cost of a finished job | 10 | 4 | 3 | **17** |
| 3 · Training the next expert | 5 | 6 | 2 | **13** |
| 4 · Unused grid upgrades | 4 | 5 | 2 | **11** |
| 5 · AECI and economic work | 4 | 2 | 4 | **10** |
| 6 · Research compounding | 4 | 4 | 1 | **9** |
| 7 · Growth after the idea boom | 4 | 2 | 2 | **8** |
| 8 · Independent approaches | 2 | 2 | 2 | **6** |
| 9 · Compute demand | 2 | 1 | 1 | **4** |
| 10 · Rights to build | 1 | 1 | 1 | **3** |
| **Budget** | **45** | **35** | **20** | **100** |

**Reach** rewards a question several fields care about, a reusable measure and a result others will need to cite even if AI progresses more slowly. **Hiring** rewards a clear contribution the student can own, credible identification, economic reasoning and an informative null. **Feasibility** rewards a quick first result, affordable data and an independent fallback. A complete dissertation need not pursue all three goals in equal measure.

### What if the priority changes?

| Emphasis | Reach / hiring / feasibility | Top three papers, in order |
| --- | --- | --- |
| Balanced | 45 / 35 / 20 | 1, 2, 3 |
| Citation potential | 75 / 15 / 10 | 2, 1, 3 |
| Job-market signal | 20 / 65 / 15 | 1, 3, 2 |
| Fastest credible start | 15 / 15 / 70 | 5, 2, 1 |

Each proposal keeps its share of each column when column budgets change. For example, paper 1 gets 9/45 of any new reach budget. [All scores](priorities.csv) · [Editable inputs](ranking.csv)

**The biggest swing factor is data access.** A utility regulator could reasonably start with 4. A frontier lab able to randomize resources across teams could start with 6. A student with no partner should start recording releases for 5 immediately, even while testing 1.

---

## A dissertation that can start now

**Start paper 5 as a short measurement project, make 1 the main job-market paper and earn the right to write 7 with real data.** Together they ask what the technology can do, which discoveries survive selection and how much faster the economy can use them. If aiming for a measurement job, put sustained effort into 2 instead of running two data projects.

### The first 90 days

**Days 1–14.** Reproduce the [screening example](screening.csv). Create a timestamped ledger of forecasts, first accessible models, prices and outcomes. Draft a one-page protocol specifying the economic cost function, meaningful improvement, review budget, deadline and primary comparison. Start the institutional review process for work with participants.

**Days 15–45.** Rehearse the selection and scoring process on [public M4 forecasting materials](https://github.com/Mcompetitions/M4-methods). Use genuinely unseen outcomes or newly generated environments for inference because public answers may have entered model training. Log one row for every eligible proposal, including failures. Keep model, team, project, round and audit IDs separate.

**Days 46–90.** Once cleared, pilot the process with paid teams. Verify that extra credits change the number of distinct candidates and that reviewers face a binding constraint. Check whether lost records, leakage or trivial scoring defeat the design. Quote a cost per independent team and preregister the minimum economically relevant effect before the main study.

### The risk that could sink the best paper

Interactions need substantial power. For N independent teams in four equal cells with equal outcome variance, the standard error of the interaction in standard deviations is **4 / √N**. At 5% two-sided size and 80% power, a rough detectable effect is **11.2 / √N**. With 400 teams that comes to 0.56 standard deviations. Simulate power from pilot variance, attrition and task correlations before treating repeated tasks as additional evidence.

**If the factorial experiment is too expensive**, keep generation fixed and randomize extra validation alone. That estimates the return to testing at a given volume. It leaves open whether AI caused congestion. Release the selection protocol, outcome definitions, permitted data and failed predictions alongside the paper.

### Reproduce this note

Run `python analyze.py` from this folder for the CSV calculations and source counts. Run `python publish.py` with Markdown and WeasyPrint for the offline editions. The local evidence is a December 2026 snapshot. The rankings, study designs and scenarios are proposals. No prospective study has run.
