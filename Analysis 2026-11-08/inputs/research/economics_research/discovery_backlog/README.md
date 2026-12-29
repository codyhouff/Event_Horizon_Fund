# Who pays to prove an idea?

**The discovery backlog and the market for validation** · Economics PhD research proposal · 28 December 2026

> **My recommendation** — Study the point at which an AI company that normally sells technology starts paying outside firms to test it. The paper’s most interesting prediction is that paying more can still yield fewer tests when rival labs are chasing the same scarce facilities.

Picture an AI lab with two promising designs for a cooling system. A manufacturer offers to pay for the first design because it sees a new product line. The lab offers to pay the same manufacturer to test the second because even a failed test would rule out a costly mistake across its next ten facilities. The lab owns both designs. The difference is **who benefits most from finding out whether they work**.

### Which version deserves the dissertation?

| Candidate paper | My judgment |
| --- | --- |
| How many years of discoveries will ASI create? | An effective opening illustration. The answer depends almost entirely on assumed flows and what counts as a discovery. |
| Are high-value ideas being overlooked? | The original [blind audit](../README.md#how-to-find-the-valuable-ideas-that-got-away) is the strongest independent fallback. It measures what selection misses. |
| Who pays for the next test, and does it happen? | **My first choice for this question.** Incentives, competition and a measurable outcome fit in one study. |
| What would unlimited intelligence do to GDP? | A follow-up after measuring delays, replacement and the effects of new capacity. |

**My bet about the real world.** The first visible change will be more outside trials with deadlines and rights to inspect the results. I would expect outright cash sponsorship mainly where the lab can reuse what it learns. For many ordinary designs I would expect reduced fees, options or no deal. A universal shift toward giving discoveries away looks unlikely.

This is a proposed paper. The figures distinguish a solved example from published facility data. The central causal effect remains unmeasured.

[PDF](Who_pays_to_prove_an_idea.pdf) · [Interactive model](Who_pays_to_prove_an_idea.html) · [Main figure](who_pays.png) · [Original ranking](../README.md)

### New study materials

Start with [The Discovery Backlog in the Age of ASI](Proposal_brief.md) ([three-page PDF](Proposal_brief.pdf)) for the seven research questions, strategy and deployment scenarios. The [14-page research plan](Research_plan.pdf) develops the narrower test of who pays for validation and adds a historical replay, power analysis and field alternatives. [Try the eight-round practice market](Pilot.html) · [Data and replication guide](proposal/README.md) · [Source register](proposal/source_register.csv)

---

## What would the company actually do?

**The first decision is which ideas deserve a place in the queue.** I expect an AI company to cluster near-duplicates, discard weak claims, check who controls the rights and ask who could act on the answer. Only distinct, feasible projects with a funded next test belong in the original twenty-year calculation. Verified designs awaiting installation need a separate clock.

| For this kind of candidate | I would expect the lab to… | A revealing observation |
| --- | --- | --- |
| An improvement to its own inference systems | Reserve an internal slot or use a tightly controlled supplier. | The first result appears inside its own infrastructure. |
| A transferable industrial design with a ready buyer | Sell a time-limited right to test it, with an option to commercialize. | A partner pays and commits a dated test slot. |
| An uncertain design whose test informs many other designs | Co-fund independent tests and require usable results, including failures. | Money flows out before any product sells. |
| A general-purpose idea with weak private returns | Release it selectively, or openly if feedback and adoption justify the cost. | A registry records outside follow-up and reuse. |
| A weak, redundant or fast-expiring idea | Archive it, merge it or allow the option to expire. | There is an exit code and no capacity reservation. |

### What we can already see

[OpenAI and Broadcom](https://openai.com/index/openai-and-broadcom-announce-strategic-collaboration/) illustrate internal design combined with external production. [Arm’s annual filing](https://www.sec.gov/Archives/edgar/data/1973239/000197323926000097/arm-20260331.htm) shows how an established design business collects licensing fees and royalties. [OpenAI’s CFO](https://openai.com/index/a-business-that-scales-with-the-value-of-intelligence/) has discussed several such revenue models.

At the other end, [Anthropic](https://www.anthropic.com/conjectures) reports tens of thousands of candidate findings, a public selection of several hundred and a grant program of up to $100 million. The ceiling does not measure disbursements. The public list cannot tell us how many ideas were independently testable.

**These examples establish possible arrangements.** They involve different firms, technologies and objectives. They cannot demonstrate that a backlog caused anyone to switch contracts. That requires observing the same class of project facing different access to testing.

---

## The graph I would put in the job talk

![Two simulated curves for net fees and the share of projects reaching a partner as the internal wait increases.](who_pays.svg)

**Figure 1 · Model predictions.** With outside capacity available, the lab charges 1.5 units at a five-year delay, offers a free deal at ten, and pays 0.75 at fifteen. The share contracting rises from 15% to 30% to 37.5%. At very short waits, approaching a partner is not worth the fixed cost.

**The dashed curve is the interesting test.** If a longer wait also means the partner has other customers bidding for its time, the lab may pay more but secure fewer agreements. Here contracting peaks near 16% and eventually stops. The reversal depends on outside scarcity rising enough. Exact dates, slopes and heights come from chosen assumptions.

In real data I would expect scattered observations and many zero-fee contracts. Plot all eligible projects in the lower panel. Record missing offers separately in the upper one. A signed agreement is a test commitment in the model. In the field, follow it through to a usable result.

---

## A small game with a clear prediction

**Players.** An AI lab controls a candidate. A partner has the equipment and knows its own incremental cost. The lab can make one binding offer. Both know the payoff rules. No partner can resell the information before deciding. Results are verifiable and delivered on acceptance in this baseline.

**1 · The lab can walk away.** Let t be years until this specific candidate could get an internal test. Its fallback value W is the best of internal testing, public release and shelving. In payoff units, W = max(12 × 2^(−t/5), 1.5, 0). Waiting halves internal value every five years through delay, imitation or obsolescence. The public option provides a floor.

**2 · The lab offers a bundle.** The partner gets certain commercial rights worth V = 3 in expectation. The lab gets the timely result, retained rights and follow-on learning worth R = 6 after leakage. Hold these rights fixed. The lab pays a setup cost k = 0.1 to tender a contract. A positive fee f goes to the lab. A negative fee goes to the partner.

**3 · The partner decides.** Its alternative use of the slot is worth λ and its additional cost c is private, uniformly distributed from 0 to C = 10. Acceptance requires c ≤ V − λ − f. Write x for the cost cutoff and D = R + V − λ − W. For 0 ≤ x ≤ C, the lab’s gain over walking away is

> **(D − x) × x / C − k.** The lab earns D − x on acceptance, which occurs with probability x / C. It pays k even if the partner declines.

The best cutoff is D/2 clipped to [0, C]. Offer only for a positive expected gain. In the interior this requires D > 2√(Ck). Otherwise take the fallback. When a deal is offered,

| Quantity | Interior solution |
| --- | --- |
| Probability of contracting | (R + V − λ − W) / (2C) |
| Net fee to the lab | (V − λ + W − R) / 2 |
| Lab pays the tester when | **R > W + V − λ** |

These are expected private values. The partner’s commercialization upside is separate from the lab’s retained benefit. Moving royalties between columns without repricing the rights would create a spurious sign change.

---

## The result worth testing

**The price and quantity of outside validation can move in opposite directions.** That gives the researcher a way to distinguish a lab that needs help from a market in which everyone needs help.

As an internal wait grows, call the fall in the lab’s fallback value per year a, and the rise in the outside opportunity cost per year b. Assume both are nonnegative and hold the project, commercial rights and learning benefit fixed. For an interior offer, differentiate the two expressions on the previous page.

| Increasing delay by one year, locally | Change in fee to the lab | Change in probability of a deal |
| --- | ---: | ---: |
| Lab falls behind on its own | −a / 2 | +a / (2C) |
| Partners get busier too | −(a + b) / 2 | (a − b) / (2C) |

In the second row, **the lab offers better terms even when fewer partners accept** if b exceeds a. Figure 1 uses λ = 0.30t in that case. Once public release is as valuable as waiting, a falls to zero. The lab eventually stops making offers as the cost of a partner continues to rise. The jumps at entry and exit come from the fixed setup cost.

### How much of this is game theory?

At a 20-year internal delay with available partners, D = 7.5. A fully informed pair maximizing their joint gain would contract whenever cost falls below 7.5, or 75% of the time. The lab knows only the distribution. It chooses a cutoff of 3.75, leaving some mutually valuable tests undone because inducing more participation requires improving terms for everyone. The feasible one-price offer closes 37.5% of cases. Barring subsidies reduces this to 30%.

These are model benchmarks. A private joint gain omits learning that benefits other firms and consumers. A subsidy can also move another lab’s test to the back of a shared queue.

### Where the prediction could fail

Many competing testers could bid away their information advantage. The cheapest capable tester might pay to participate even after a long delay. If outcomes are hard to verify, a lab may prefer milestone payments or its own facility. A rival lab could shorten the commercial lead for **both** parties, weakening V as well as W. Measure those margins before attributing every falling fee to congestion.

---

## What if two AI labs want the same slot?

**This is the game I would use to open the seminar.** A manufacturer has one pilot line. Two labs can each offer commercial rights plus cash. What changes when the second lab enters? Is anyone actually learning faster?

### An auction for one test

Consider a separate mechanism with no setup cost. The manufacturer commits to a [second-price auction](https://www.nobelprize.org/uploads/2020/09/advanced-economicsciencesprize2020.pdf#page=9) with a published reserve equal to its testing cost. Each bid combines the manufacturer's independently appraised value of the offered rights with a cash transfer. Cash can flow either way. The manufacturer can honor the promised slot and the result is verifiable.

For each lab, the most it would pay in cash is **R − W**, the gain from getting the outside result instead of taking its fallback. Add the value of its rights V to get its maximum total bid. With private values, no direct harm from losing to a rival and fixed rights, bidding that total is weakly dominant. The winner pays a total equal to the higher of the reserve and the next bid. Deduct its rights contribution to find the cash it owes.

| Same design, same provider | Only lab A | A and rival B |
| --- | ---: | ---: |
| A's value of a result less fallback | 3 | 3 |
| Commercial rights offered by A | 3 | 3 |
| A's total bid | 6 | 6 |
| Cost reserve | 2 | 2 |
| B's total bid | Absent | 5 |
| Total price for A | 2 | 5 |
| **Net cash** | **A collects 1** | **A pays 2** |
| Tests performed | 1 | 1 |

**The second bidder reverses the payment and adds zero tests.** A's gain falls from four units to one. The manufacturer captures the other three. That is a change in bargaining power with no increase in physical output.

### What I think the AI company would do next

If rivals keep bidding up prices, I would expect the lab to reserve recurring slots, co-finance equipment or bring strategically important tests inside. Look for minimum volume commitments, priority scheduling and rights to failed-test data. A long-term reservation could block rivals. New equipment can expand output. The distinction matters for welfare.

This example isolates competition. If a rival's win destroys the loser's lead, bids can also include the value of blocking it. The simple bidding result then needs a different game.

---

## Where would 2,000 projects go?

The [original exercise](../../post_asi/From_blueprint_to_production.md) adds 500 funded, distinct, test-ready projects each year and tests 100. After five years, 2,000 remain. That is **twenty years of work at the initial rate**. The next item in line could be tested immediately.

I treated those 2,000 as a single batch, paused arrivals and walked down a fixed priority list. As each candidate goes outside or becomes public, everyone behind it moves forward. The next offer uses that shorter wait. The illustration assumes each external partner can take one job now and the lab makes decisions one project at a time. It ignores the value of freeing a slot for later projects.

| Scenario | Internal | Partner pays | Free contract | Lab pays | Public | Work left |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Baseline | 1,500 | 170 | 0 | 286 | 43 | 15.0 yr |
| No subsidies allowed | 1,500 | 170 | 249 | 0 | 81 | 15.0 yr |
| Lower lab benefit | 1,500 | 156 | 0 | 0 | 344 | 15.0 yr |
| Outside cost rises by 3 | 1,500 | 0 | 0 | 228 | 272 | 15.0 yr |
| Internal value halves in 2.5 years | 750 | 85 | 0 | 518 | 647 | 7.5 yr |
| Twice the internal slots | 1,757 | 243 | 0 | 0 | 0 | 8.8 yr |

**Illustrative expected counts, independently rounded.** The four external columns distinguish signed two-party commitments from public release with no guaranteed test. Internal means retained for future testing. No project is shelved here because public release always pays 1.5. The excluded raw proposals could have very different fates. See [portfolio.csv](portfolio.csv) for unrounded counts.

### What I would take from this

The first four rows give the same queue length because after 15 years the public option beats waiting. Yet lowering R from 6 to 2 eliminates every lab-funded deal. R includes learning from negative results, early access and retained rights. A researcher needs to measure all three.

The model gives no empirical basis for estimating a real lab’s percentages. It shows why **a backlog census alone cannot identify the business strategy**. Faster internal testing can even raise the number of projects kept inside while shortening the wait.

---

## A real place to look for the effect

The [Advanced Light Source at Berkeley Lab](https://als.lbl.gov/general-user-proposal-score-statistics/) reports requests and allocations for scarce instrument time. In the January–June 2027 allocation cycle it allocated **2,005 of 6,442 requested shifts**, or 31.1%. The median across 19 beamlines was 25%. Nine received less than one-quarter of requested time.

![Percentage of requested shifts allocated across 19 Advanced Light Source beamlines.](equipment_time.svg)

**Figure 2 · Published allocations, retrieved 28 December 2026.** The gap of 4,437 shifts is unmet demand in this round. Requests can be partial, repeated, withdrawn or pursued elsewhere. These data cannot establish an AI effect or the stock of worthwhile discoveries. The [data snapshot](als_2027_1.csv) preserves the cycle as published.

### The detail that makes this useful to an economist

The [allocation rules](https://als.lbl.gov/general-user-proposals/) say proposals tied at the cutoff are put in random order. The table flags one partial tie, at 8.3.2. Seek historical tie groups, requested shifts, draw order, awards and project-level follow-up under an access agreement. One flagged cutoff is insufficient for a serious causal paper.

Compare early and late random draws within beamline, cycle and tied score. Measure alternative facilities, outside collaborations and a verified result within 12 months. Track the next cycle because first-round misses can get a score improvement. Confirm how partial awards and request size affect offers before using award status as treatment.

This could identify how teams respond to scarce access. [Open and proprietary users face different terms](https://als.lbl.gov/users/users-from-industry/). These public figures alone cannot identify private fees, the effect of AI or the returns to expanding total capacity.

---

## The experiment I would actually run

**Start with a paid market for testing forecasting methods.** This keeps the first study feasible without a frontier lab. Teams get the same pool of frozen, AI-assisted inventory forecasting methods. A separate evaluator can test a method on withheld demand records. Pay participants for the quality of actual decisions using a stated schedule of shortage and storage costs. Use new, unseen tasks and obtain appropriate participant review.

### Randomize the two sources of scarcity separately

| Assigned condition | Available outside evaluators | Evaluators with valuable competing work |
| --- | --- | --- |
| Short internal wait | Baseline | Does the lab keep the project? |
| Long internal wait | More favorable offers and more outside tests predicted | More favorable terms can coexist with fewer outside tests |

Vary the internal wait through randomized access to evaluator time before a decision deadline. Give outside teams genuinely paid alternative jobs. Assign those conditions to separate markets to contain spillovers. Keep project quality, rights, budgets and deadlines comparable. Elicit offers before testers reveal whether they accept.

**Measure the value of learning.** In a separate randomized block, allow structured test feedback to improve a later paid decision on a related problem. Compare with a block receiving only the initial decision outcome. Hold the tester’s commercial rights fixed. Does the lab pay more for a reusable report even when the first candidate fails? Analyze the assignment before exploring responses conditional on failure.

### What the empirical figure should show

Plot mean outcomes by assigned delay, with separate curves for outside availability and uncertainty intervals clustered by independent market. Use four or more delay levels if powered to estimate curvature. With two, report four cell means and their interaction.

**Primary outcome** — a usable outside result by the deadline per candidate assigned, including no offers and failures. **Secondary outcomes** — the offer rate, offered fee distribution, cash paid by the lab per eligible candidate, and all-source completions including internal tests. Report payments on completed deals separately to reveal selection.

The slope reversal in Figure 1 describes rising scarcity on both sides. A fixed high outside cost can simply lower the second line. Test the joint shock with a prespecified comparison that raises both delay and outside cost. A negative interaction is not guaranteed by the linear interior solution. Track displaced work across the entire market to see whether more contracting creates more information.

---

## What would make this a publishable paper?

**The strongest result would show that a loss of internal testing time causes a firm to buy outside evidence, then establish whether that evidence improves the next decision.** A zero effect on total output alongside more outsourcing would also matter. It would show scarce testing slots being reallocated among firms.

### The existing literature sets a high bar

- [DeepMind’s Conjecture Machines](https://storage.googleapis.com/deepmind-media/DeepMind.com/Public-Policy/conjecture-machines-ai-agents-and-the-new-validation-bottleneck-in-science/conjecture-machines-ai-agents-and-the-new-validation-bottleneck-in-science.pdf) identifies the validation problem. [Cheng and Zhang](https://www.mdpi.com/2079-8954/14/11/1432) model specialist allocation. A prediction of bottlenecks alone is unlikely to distinguish this paper.
- [Gans, Hsu and Stern](https://www.nber.org/papers/w7851) study cooperation with incumbents. [Deals Not Done](https://www.nber.org/papers/w19679) examines failures and congestion in technology licensing. [Work on shelving](https://www.scheller.gatech.edu/directory/research/strategy-innovation/thursby_m/pdf/ijiojan2009.pdf) shows why a license does not guarantee development.
- [Experimentation, Patents, and Innovation](https://www.nber.org/papers/w14408) and [research on contracting over disclosure](https://www.nber.org/papers/w19560) connect experimentation, incentives and information sharing. The proposed contribution is measuring two sources of scarcity, transfers in both directions, and follow-on learning on the same projects.

### The minimum dataset

For every candidate, record the pre-decision quality score, duplicate family, internal availability, outside slot availability, offer or reason for no offer, acceptance, payment direction, rights, delivery, failure, time to reuse and downstream decision payoff. Preserve rejected candidates with a random audit. Track a fee of zero separately from missing terms. A grant ceiling, equity stake and royalty rate cannot simply be added as cash.

**A practical stopping rule.** If the pilot cannot induce genuine variation in outside work or measure reuse, switch to the blind audit of shelved ideas in the [original proposal](../README.md). If the tie records are accessible but commercial contracts are missing, write the narrower capacity paper. Keep AECI as a timing scenario until score changes predict actual arrivals.

### Reproduction

Run `python model.py`, `python figures.py` and `python publish.py` in this directory. The first two use the standard library. The last uses Markdown, WeasyPrint, pypdfium2 and Pillow. [Model data](figure_1.csv) · [Portfolio](portfolio.csv) · [Facility data](als_2027_1.csv) · [Model code](model.py). The simulation uses no private lab records.
