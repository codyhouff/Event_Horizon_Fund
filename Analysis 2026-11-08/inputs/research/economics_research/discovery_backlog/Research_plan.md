# Who pays to prove an idea?

**The discovery backlog and the market for validation**  
Economics PhD research plan · 28 December 2026

> **Recommendation — run the pilot.** The tractable paper asks whether losing access to in-house testing makes an owner pay someone else for evidence, and what that payment buys. The much larger question about growth after artificial superintelligence (ASI) motivates the study.

Imagine an AI company designing cooling systems. It receives an offer for its best prototype. Another proposal looks less commercially attractive, but a failed test could prevent a mistake at ten future sites. The company might charge for the first design and pay to test the second. A third design might be profitable but never get a test. A ledger of successful licenses misses two-thirds of this story.

### Proposed abstract

When proposing designs becomes cheap, the ability to test them may command a larger share of innovation returns. This paper would examine how firms respond when timely internal validation becomes scarce. A model of posted offers links payment direction to the owner’s fallback, the tester’s commercial rights and the value of early information. A randomized market experiment would vary the timing of an internal report and the outside tester’s alternative work. It would measure sponsorship and the quality of subsequent decisions for every assigned project. A historical replay and a public contracting case demonstrate why more offers, more testing and better decisions need separate measures.

### What can one paper establish?

| Claim | Feasibility today |
| --- | --- |
| Contract terms can reverse in equilibrium. | Solved below under stated assumptions. |
| People respond to scarce evidence by changing offers. | Testable with a budgeted, randomized study. |
| Actual AI firms are already changing contract terms because of AI. | Requires records of offers, delays, ownership and project outcomes. Public announcements leave crucial gaps. |
| A future ASI boom will create a specific backlog or GDP path. | Scenario analysis only. Arrival rates, project quality and capacity investment remain unknown. |

**Decision for an adviser.** Authorize a pilot once the task, payment and review arrangements are ready. Reserve the full study budget until the pilot shows that the choices are understood and the information has measurable value.

---

## The contribution an economics referee will look for

The question sits between the economics of ideas and the economics of markets. A model that produces a queue by assumption is easy to write. A convincing paper must separate the price of scarce testing from the value of the information it delivers.

| Closest work | What it already addresses | Increment this study would seek |
| --- | --- | --- |
| [AI in Science](https://www.nber.org/papers/w34953) and [Cheng and Zhang](https://www.mdpi.com/2079-8954/14/11/1432) | Stages of research, AI tools and specialist allocation. | Put a transaction between idea generation and validation. Follow the next decision. |
| [Gans, Hsu and Stern](https://www.nber.org/papers/w7851) and [Deals Not Done](https://www.nber.org/papers/w19679) | Cooperation, commercialization and failed licensing negotiations. | Observe the full set of eligible projects, even when no offer is made. |
| [Bargaining power in licensing](https://ideas.repec.org/a/wly/empleg/v21y2024i1p109-173.html) and [university contracts](https://www.nber.org/papers/w11128) | Royalties, redaction, effort and shelving. | Hold commercial rights fixed while allowing the cash transfer to change sign. |
| [Field experiments in the science of science](https://www.nber.org/papers/w34811) and [a grant lottery study](https://academic.oup.com/spp/article/51/6/1042/7729313) | Randomized evaluation and downstream research outcomes. | Connect assignment, alternative access, price and decision quality. |

### The hardest objection

**“You made the fallback worse. Of course people buy more help.”** The response has to be empirical. A worse fallback may induce a firm to cut its asking price, sponsor testing, abandon an idea or tolerate uncertainty. The test of economic significance is whether the extra evidence improves its decision enough to justify the cost. A computer that automatically buys or sells at the optimum could never answer that behavioral question.

**Why AI belongs in the paper.** AI makes a large, inexpensive supply of candidates plausible. [DeepMind’s validation report](https://storage.googleapis.com/deepmind-media/DeepMind.com/Public-Policy/conjecture-machines-ai-agents-and-the-new-validation-bottleneck-in-science/conjecture-machines-ai-agents-and-the-new-validation-bottleneck-in-science.pdf) and [Anthropic’s public catalog](https://www.anthropic.com/conjectures) provide motivation. The proposed experiment isolates the effect of access to evidence. Measuring a causal effect of AI itself would require the additional variation on page 12.

This is a targeted review of close alternatives. Claims of priority should wait for a fresh literature search before registration and submission.

---

## How scarce is validation capacity?

![Allocated shares for five facility periods.](proposal/allocation.svg)

**Figure 1 · Observed allocations.** The common measure is shifts allocated divided by shifts requested within a facility and period. At Diamond, the share fell from 67.9% to 60.9% between 2022/23 and 2023/24. Requested shifts rose from 24,252 to 26,211 while allocated shifts fell from 16,478 to 15,972. Both sides of the ratio changed.

### What a request does and does not count

A rejected request could be weak, duplicated, postponed, partially filled or tested elsewhere. A valuable project might never apply. One shift may support several related projects. The unallocated amount cannot be converted directly into a number of discoveries, their economic value or their waiting time.

The three Diamond years include pandemic disruption and changes in instrument coverage. The [2024/25 review](https://www.diamond.ac.uk/docroot/flippingbooks/DiamondAnnualReview2025/6/) gives **delivered** shifts without a matching request count on its summary page. I excluded it from this ratio. The ESRF and ALS rows are separate snapshots. The semiannual ALS allocation covers a future operating period.

**Sources.** Diamond reviews for [2021/22](https://www.diamond.ac.uk/dam/jcr%3A282b7044-b51b-45f5-bd56-24279531bae8/DiamondAnnualReview2022_concise.pdf#page=6), [2022/23](https://www.diamond.ac.uk/dam/jcr%3A0e186532-e38c-4fef-bfc7-0c7d5bf74d23/DiamondAnnualReview2023_concise.pdf#page=8) and [2023/24](https://www.diamond.ac.uk/docroot/flippingbooks/DiamondAnnualReview2024/8/), [ESRF’s 2017 totals](https://www.esrf.fr/home/news/general/content-news/general/esrf-2017-beamtime-allocation-sets-new-record-high.html) and [Berkeley Lab’s ALS allocation table](https://als.lbl.gov/general-user-proposal-score-statistics/). Exact inputs, proposal counts where available and measurement notes are in [facilities.csv](proposal/facilities.csv).

**Use in the paper.** Establish that equipment time is rationed in several settings. A claim that AI created the shortage would require comparable histories of AI use, applications, capacity and rerouting over time.

---

## Can we observe who pays?

**Sometimes, and the hardest cases are the most informative.** I traced one engineering partnership across two public disclosures. The record contains a pilot line, technical milestones and a commercial licensing path. It also shows why a researcher should preserve every version of a deal.

### A worked case from public filings

| Evidence date | What the companies disclosed | How to code it |
| --- | --- | --- |
| July 2025 | PowerCo would contribute up to $131 million over two years. QuantumScape gave priority to joint work on its pilot line. | Cap on additional contributions. Separate the earlier conditional $130 million licensing amount. |
| July 2026 amendment | A revised program with cell delivery and validation milestones had a $75.4 million maximum including amounts already paid. | A new version of the same agreement. Do not add the two caps. |
| Nine months to September 2026 | QuantumScape received $28.9 million from PowerCo, including $18.5 million in the third quarter. | Cash received from a related party, recorded as a capital contribution. Cash cannot be isolated as a test fee. |
| October 2026 amendment | The parties removed $7 million of transition payments and paused milestone payments during negotiations. | Keep the revision and pause dates. Future receipts are uncertain. |

Sources include the [July 2025 letter](https://www.sec.gov/Archives/edgar/data/1811414/000095017025097898/qs-ex99_1.htm) and [September 2026 Form 10-Q, Note 10](https://www.sec.gov/Archives/edgar/data/1811414/000119312526430428/qs-20260930.htm). The evidence cannot establish a fee reversal or identify the effect of an AI backlog.

### Build a comparable sample

Use [EDGAR full-text search](https://www.sec.gov/edgar/search/) to screen engineering agreements for pilot lines, validation milestones, test costs and licensing options. Record the search date, issuer, accession and exact section. Link amendments by parties and original agreement date. Double-code an initial 30 agreements. Report the share with missing terms before expanding.

Contrast [Arm’s design licensing](https://www.sec.gov/Archives/edgar/data/1973239/000197323926000097/arm-20260331.htm) with [Comstock’s research funding commitment](https://www.sec.gov/Archives/edgar/data/1120970/000143774925032230/lode20250930_10q.htm). They illustrate two payment arrangements. Different rights, services and counterparties prevent a causal comparison. If most fees are bundled, use the filings for case studies and avoid an estimated market price.

---

## Why the price might cross zero

A lab’s fallback is worth W. An accepted contract gives the lab value R from the early result and retained rights. The tester gets commercial use worth V and gives up an alternative worth λ. Its private cost c is uniform on [0,C]. The lab pays setup cost k for making an offer. Positive f means the tester pays the lab.

The tester accepts if c ≤ V − λ − f. Calling this cutoff x and writing D = R + V − λ − W, the lab maximizes (D − x)x/C − k against a gain of zero from walking away. The best x is D/2 bounded between 0 and C. In the interior the fee is **(V − λ + W − R)/2**. The lab pays when R exceeds W + V − λ and the gain covers setup.

![Model terms and contract probability by treatment.](proposal/payment.svg)

**Figure 2 · Conditional prediction.** These four cells assume R = 6, V = 3, C = 10 and k = 0.1. Early and late fallbacks are worth 4.5 and 1.5. The alternative is worth 0 or 1.5. The owner is risk neutral. The experiment will let the value of evidence depend on the decision. The numbers above provide a benchmark, with no calibration to company accounts or human behavior.

**Two distinct tests.** A weaker fallback should reduce the asking price and increase uptake for a fixed tester. A better alternative for the tester lowers both the price offered and the acceptance rate. The model predicts equal increases of 15 percentage points across the two delay comparisons here. A smaller effect with busy testers would need extra mechanisms, such as entry costs, binding limits or different beliefs.

When two labs bid for a single fixed slot, prices can rise while output stays at one test. The earlier [auction example](README.md#what-if-two-ai-labs-want-the-same-slot) isolates that case. It is a separate mechanism from the single posted offer above.

---

## A test a PhD student could run

**One owner makes eight decisions.** Randomly assign owners in equal groups after a practice round and comprehension check. Keep each person in one group. Give all four groups the same distribution of tasks, stakes, time budgets and rights. The computerized tester follows a disclosed rule. This makes its behavior reproducible and isolates the owner's choices.

| Owner’s internal report | Available evaluator · λ = 0 | Busy evaluator · λ = 1.5 |
| --- | --- | --- |
| Early | Two internal checks before choice | Same checks, costlier outside alternative |
| Late | Internal checks arrive after choice | Late checks and costlier outside alternative |

### One round, from offer to decision

1. **Screen.** Show a lab owner six forecasting rules and their errors on week A. The internal report covers the top two from A on week B. The full outside report covers all six on B. Only the timing of the internal report varies.
2. **Offer.** Skip or propose a signed fee from −4 to +3 in quarter-point steps. Posting costs 0.1 points even if declined. The computer receives an induced reuse credit of 3 points, representing commercial rights. It accepts if its hidden cost, drawn independently and uniformly from 0 to 10, is no greater than 3 − λ − f.
3. **Learn.** An accepted offer reveals all six B scores before the choice. Otherwise the early group sees two B scores and the late group sees none. Every group can still choose any method. Hold all unrevealed outcomes until the end.
4. **Choose.** Lock a final rule. Evaluate on unseen week C. Give 12 quality points to the best and zero to the worst, interpolating linearly in error. Give equal points for equal performance. Use six points each if all tie.

Round payoff is **5 + quality + signed fee if accepted − 0.1 if offered**. The five-point endowment prevents losses. Pay a fixed attendance amount plus a bonus based on average round payoff. Record the underlying C error separately so money transfers cannot make a bad forecast look good.

The accompanying [offline prototype](Pilot.html) lets a reader try eight rounds. It uses historical practice tasks. Real collection needs fresh locked tasks, centrally recorded assignments, consent, secure storage and a test of whether the reports offer useful variation.

---

## A working replay with public data

![Historical third-week error by number of forecasting methods reviewed.](proposal/selection.svg)

**Figure 3 · Retrospective exercise.** Each of 56 cases covers one US electricity region and three consecutive weeks. Rank six methods on week A. For a shortlist of size k, select the lowest-error finalist on B and score it on C. The dashed line uses C to select the best finalist in hindsight. Its improvement is mechanical because larger shortlists include the earlier ones.

**The result.** Keeping the initial winner gives 30.91% mean error. Reviewing two finalists gives 29.67%. Reviewing all six and selecting solely on B gives 31.25%. The six-rule choice changed in 45 cases, improving 19 and worsening 26. An exploratory rule averaging A and B scores for all six gets 29.82%. Reviewing more methods can expose a better alternative without making it easy to identify.

### How the numbers were constructed

The [project’s EIA-930 file](../../datacenter_100GW/model/eia_hourly.csv) contains 35,040 hourly records for ERCO, MISO, PJM and SWPP. Forecast combined wind and solar generation at each hour by its same-hour average over the preceding 1, 2, 3, 7, 14 or 28 days. Update daily using past observations only. Each weekly score is 100 times total absolute error divided by total absolute generation. Lower is better.

Use 28 days for history, then 16 nonoverlapping three-week blocks per region. Leave one day unused. Exclude eight blocks missing any required hour or lag. Average the remaining blocks equally. A sensitivity check on 58 blocks with at least half of each week available gives 30.70% for one finalist and 31.14% for six. [US EIA source](https://www.eia.gov/electricity/gridmonitor/about) · [Complete results](proposal/replay_summary.csv)

These are simple analyst-defined rules and retrospective data. Cases share weather and lag histories. No one was paid, no human behavior was observed, and no claim about the effect of AI follows.

---

## What the replay changes about the design

**The evidence may be worth less than the model assumes.** This is the most important risk to resolve before paying for a large study. In the replay, a simple two-method policy earned 8.68 quality points on average. Taking the winner of week B across six earned 6.95. Even combining weeks A and B across six earned 8.41. These are scores for specific policies, not estimates of the optimal use of a report.

### Why a useful experiment is still possible

A full report contains everything in a partial one. A careful owner can ignore extra scores. Someone who chases the most recent winner can do worse. The experiment separates whether an owner **buys** more information from whether they **use** it well. For a new task set, estimate the gain to prespecified policies on development cases only. Keep the eventual evaluation period sealed.

| Potential failure | Action before the main study |
| --- | --- |
| Almost all methods give the same final answer. | Vary task difficulty using new development cases and retest the score distribution. Report selection criteria. |
| Extra information is consistently unhelpful. | Retain it as a low-value condition. Add a distinct informative condition with a known signal process. Test whether bids track that difference. |
| An owner can earn money by granting rights even without using a report. | Measure positive fees, accepted subsidies and test usage separately. Include a neutral-rights robustness round in the pilot. |
| Participants misunderstand the sign of the price. | Label both the payer and recipient, check both directions before assignment and provide a worked practice case. |
| A public answer can be looked up. | Use a fresh period or a privately generated evaluation set and store it on the study server. |

### A single decision from the exercise

In the first Texas case, week A ranks the 28-day rule first. Week B favors the one-day rule across all six. Their errors on week C are 26.51% and 31.78%, respectively. The seven-day rule scores 25.37%. Knowing that later does not mean it was identifiable earlier. [Six scores per case](proposal/weekly_scores.csv)

The public exercise is exploratory. Freeze new tasks, payout rules, hypotheses and exclusions before collecting confirmatory data. Report any tuning done on historical data.

---

## Estimation and the figure that decides the paper

**Primary endpoint.** For each owner average eight indicators equal to one when the owner pays a strictly positive amount for a delivered outside report. The lab’s signed fee is then negative. Skipped, rejected, zero-fee and incoming-payment rounds are zero. A missing record is missing. Preserve the original assignment regardless of the chosen contract.

**Primary contrast.** Subtract the early-group mean from the late-group mean when λ = 0. Report the difference in percentage points with a two-sided 95% confidence interval. This isolates sponsorship when the tester has no competing work. The earlier design emphasized any outside report. That endpoint now serves as a secondary check because a free exchange and a paid test have different economic meanings.

### Estimator

Fit the owner-level mean to a constant, late access L, busy tester B and their interaction L × B. The coefficient on L is the primary effect. Block randomization by task set and experience, include block indicators and use heteroskedasticity-robust standard errors. As a check, permute assignment within blocks. If estimating at round level, cluster by owner. Generalizing to new tasks requires additional task sets and inference that accounts for shared cases.

| Final figure panel | Response for each of four randomized cells | What would change my mind |
| --- | --- | --- |
| A · Payment direction | Shares receiving a fee, trading for free, sponsoring a test or making no deal | Uptake moves entirely through waived fees. |
| B · Evidence | Share getting the full report, with confidence intervals | Sponsorship changes while total access stays flat. |
| C · Decision quality | Week C error and extra reports per 100 assigned cases | More purchases give no useful improvement in accuracy. |

**A sign reversal is a stronger claim.** Show accepted transfers per assigned project with zero for no transaction. Require evidence of positive mean net cash to the lab in the early group and negative mean in the late group. A higher sponsorship rate alone cannot establish that. Display offer terms separately and retain no-offer probabilities.

Predeclare one primary contrast. Adjust for multiple tests within confirmatory secondary outcomes. Report attrition and sensitivity bounds for unfinished rounds. Never estimate the causal effect of purchasing by comparing buyers with nonbuyers. Timing changes owners’ information directly even without a trade, so it is a poor instrument for purchase.

---

## Sample size, cost and a reason to stop

![Sample size and cost to detect different effects.](proposal/power.svg)

**Figure 4 · Planning assumptions.** The primary comparison uses two of four equal groups. For eight binary decisions per owner and within-owner correlation ρ, the conservative variance of an owner's mean is v = 0.25 × (1 + 7ρ) / 8. At 5% two-sided size and 80% power, approximate completers per group are 2v × (1.96 + 0.84)² divided by the squared target difference. Use fractions for the difference.

At ρ = 0.20, a 10 percentage point target gives **118 completers per group**. Allowing 10% attrition and rounding each group up gives 132 recruits per group, 528 total. This is an allowance, not a promise of 472 completions. A four-cell interaction of about 14.1 points is detectable under the same approximation.

A [2,500-run check](proposal/power_check.csv) using correlated binary rounds gave 80.1% rejection for a 40% versus 50% contrast and 5.5% under equal means. Those are hypothetical event rates. With ρ = 0.05 or 0.40 the same target budgets for 300 or 832 people. Estimate variance anew from the pilot and simulate actual randomization before committing.

### The quote to take to a department

Allow $18 for 45 minutes, an expected $6 bonus and a 25% recruitment and administration allowance. That is $30 per recruit. At $0.50 per average payoff point the maximum bonus is $9.95, so reserve more for high scores. The **48-person pilot costs about $1,440**. The main study would add about $15,840, or $17,280 together. Staff, software, review and field access are extra. These are budgeting choices, without vendor quotes.

Pilot 12 people per group. Review comprehension, noncompletion, time, fee choices, actual bonus distributions and task variance. If the interface confuses the payer, outcomes are nearly constant or information is worthless across conditions, revise and repilot. Do not require a statistically significant pilot.

---

## Field evidence that would strengthen the paper

**The best first inquiry is about random ordering at Berkeley Lab.** Its [general user rules](https://als.lbl.gov/general-user-proposals/) specify random order for proposals tied at the cutoff. The [2027-1 table](https://als.lbl.gov/general-user-proposal-score-statistics/) marks a partial tie on beamline 8.3.2. It does not publish the applicants or the random draws. A single flagged group cannot support the proposed analysis.

### First request a feasibility count

Ask the user office for the number of partially served ties by beamline and cycle, their size distribution, whether random order was saved, and whether the office could link future use while retaining identifiers. Ask about changes in allocation policy, overrides, multiple applications, partial grants and how it handles requests larger than remaining time. No contact or data agreement has occurred.

If enough groups survive, obtain deidentified proposal and team keys, exact tied scores, request sizes, original random rank, offered shifts, accepted shifts, actual use, subsequent proposals and cancellations. Establish whether the draw selected projects or merely assigned scheduling order. Determine access requirements and obtain institutional approvals before any linkage.

### A credible analysis

Within identical-score groups, compare the first randomly ranked proposal against the last. Use draw assignment as the treatment, preserving refusals. Measure actual access in the first cycle and outside testing within 12 months. Repeat the allocation algorithm under permuted orders if the full rule is available. Use group-weighted estimates, track repeated teams and account for dependence inside the lottery.

Unsuccessful first-cycle applications may receive a score improvement of 0.2. Later catch-up is part of the effect of losing early access. Observe later awards, alternative providers, abandonment and a dated decision outcome. Outside activity needs an additional survey or linked facility records. Zero in one facility's database cannot establish no test anywhere.

**If access fails.** Retain the facility totals as context, report which information was unavailable and pursue the controlled study. A successful lottery analysis could identify substitution after rationing. Payment direction still requires agreements or a separate experiment. Comparable [ESRF](https://www.esrf.fr/UsersAndScience/UserGuide/Applying/scientific-use-of-esrf) or Diamond records need their own policy audit.

---

## How this becomes an AI and growth paper

A useful result about scarce testing would survive a slower AI trajectory. A paper about **AI-induced** congestion needs one more experiment. Give independent teams the same anchor project and randomly vary how many additional AI-generated candidates enter alongside it. Cross that variation with fixed versus expanded test capacity.

### A direct test of the backlog mechanism

Produce a frozen pool with a documented model, access date, prompt family and generation cost. Remove duplicates before drawing extra candidates from comparable quality bands. Retain rejected candidates for a blind audit. Randomly allocate whole markets, keep staffing and time fixed where intended, and log arrivals, offers, queues, expired projects, test hours and final error.

Estimate whether extra arrivals delay testing of the fixed anchor and whether added capacity offsets that effect. Measure total verified output as well. A worse result for the anchor could reflect efficient replacement by a better design. Add a matched human-generated pool to test a distinct claim about the source of ideas. More AI candidates alone identify a volume effect.

### From test slots to long-run productivity

| Mechanism | Observable input | Calculation or test |
| --- | --- | --- |
| Arrival | Distinct funded candidates ready for a named test | Researcher and compute hours per candidate |
| Waiting | Start and exit timestamps, hours required | Next stock = surviving stock + arrivals − completed tests |
| Replacement | Cancellation date and reason | Audit valuable exits separately from stale duplicates |
| Deployment | Independent pass, first customer, second installation | Estimate adoption lags by cohort and realized cost per use |

The [earlier scenarios](../timing.csv) give median gaps between AECI 220 and 300 of 6.9 and 17.6 months across the two model families. Those are scenario dates, with no validated mapping to ASI or project arrivals. Five years at 500 arrivals and 100 tests per year gives 2,000 waiting without exits. Raising capacity to 500 stabilizes the stock. At 600 it drains in 20 years if arrivals continue at 500.

Use measured stage durations and survival to forecast subsequent cohorts. Compare predictions with and without capacity expansion on held-out sites. [Technology diffusion](https://www.nber.org/papers/w12314) and [innovation networks](https://www.nber.org/papers/w35155) offer starting points. A numerical GDP estimate would also require adoption weights, market demand and displacement effects.

---

## What the paper might ultimately find

**My prior.** The clearest result is likely to be a change in terms, especially more free exchanges and occasional sponsorship. The hardest result to obtain is a material improvement in the owner's next decision. The replay gives a reason to take that distinction seriously. No effect size has been measured in participants.

| Observed pattern in a future study | Defensible conclusion | What remains unresolved |
| --- | --- | --- |
| Sponsorship rises, net transfers reverse and errors fall | Owners buy useful evidence when their internal option weakens. | Whether gains exceed the full social cost of a test |
| More deals arrive mostly through waived fees | The lab trades away revenue for access. | A broad payment reversal |
| Owner spending rises, total reports stay flat and errors are similar | Contract terms shift more than measured output. | Rent capture versus selection or imperfect learning |
| Reports increase and errors worsen | More available evidence can encourage poor selection. | Whether a different decision protocol fixes it |
| Small estimates with narrow intervals | Rule out large effects in this market at the reported precision. | Generalization to new tasks and physical facilities |
| Wide intervals or weak manipulation | The study is inconclusive. | Redesign or a larger sample |

### The figures to submit

1. **Opening fact.** Requested and allocated shifts by setting, accompanied by one audited contract timeline. Keep separate denominators.
2. **Theory.** Regions in which the lab waits, charges, trades free or funds the test. Show how results change with the outside cost and the value of feedback.
3. **Main empirical result.** Four randomized cells with participant-level uncertainty for sponsorship, full reports and final error. Show assignment counts, no offers, free trades and rejections. Do not substitute model predictions for missing results.
4. **Mechanism.** Compare paid access with the value of the best overlooked alternative using locked outcomes. Add total test throughput only in the multi-owner study.

**What would persuade a skeptical reader?** A randomized change in terms plus a result that remains meaningful after accounting for failed offers and decision quality. The signed cash transfer is redistribution. The value of the information depends on what improves and what other work it displaces.

---

## The first 90 days and the data package

| Period | Work product | Decision before proceeding |
| --- | --- | --- |
| Weeks 1–2 | Reproduce the historical replay. Walk through the prototype and audit the sign convention. Ask about tie counts and access conditions. | Decide whether the field component has an observable outcome. |
| Weeks 3–4 | Write the protocol, participant payment plan and data protections. Prepare new tasks. Seek the applicable institutional review. | Keep evaluation cases separate from development data. |
| Weeks 5–8, once cleared | Test 48 participants, log confusion and missingness, and estimate cost, variance and within-owner correlation. | Revise using feasibility criteria. Preserve pilot results separately. |
| Weeks 9–12 | Update power and budget, freeze scripts, preregister outcomes and exclusions, and document who owns the data. | Commit to the full sample only if the scientific and funding conditions hold. |

### Minimum records for each project

- **Assignment.** Pseudonymous owner, market, task set, case, round, assigned timing, alternative payoff and assignment timestamp.
- **Terms.** Offer flag, signed fee, commercial rights, cost draw, acceptance, actual delivery and time. Distinguish a zero, an inapplicable field and an unknown.
- **Outcome.** Scores visible when the decision was made, final choice, held-out error, performance points, signed transfer, timeouts and realized payment. Keep audit outcomes for unchosen methods.

### Working files

Start with [the three-page brief](Proposal_brief.pdf) or [try the offline pilot](Pilot.html). The prototype keeps results in the browser until export or reset. It contains answer keys for testing. Do not use it for paid collection. The [source register](proposal/source_register.csv) lists access and limits. The [analysis guide](proposal/README.md) explains every dataset and how to regenerate the exhibits.

[OSF Registries](https://www.cos.io/products/osf-registries) can timestamp a protocol and analysis plan. Disclose the historical replay, any pilot changes and the date on which confirmatory materials were frozen. Release only data permitted by agreements.

**Bottom line.** The project is feasible as an experimental economics paper on who pays for information. A broader claim about actual AI labs needs the candidate-volume extension, commercial data or both. The most useful first investment is the pilot.
