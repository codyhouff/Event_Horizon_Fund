# What should the first AI lab do?

**Research review** · The Discovery Backlog in the Age of ASI

My recommendation is to make the twenty-year solar replay the paper’s central method. Give a hypothetical AI company early access to designs, vary who controls the equipment, and ask when it should license, sponsor a trial or build. The economic payoff to knowing what comes next depends on what the company can do with that information.

### Research priorities and the evidence each requires

| Importance | Research question | What would answer it? |
| ---: | --- | --- |
| **25%** | What is the optimal strategy for an AI company possessing decades' worth of potential discoveries, designs and inventions? | Compare the firm’s discounted gains from each strategy under the same constraints. |
| **20%** | Who captures the economic value of innovation when scientific ideas become abundant but validation and deployment capacity remain scarce? | Measure transfers, production costs, retained rights, sales and customer benefits. |
| **15%** | Under what conditions do AI companies transition from charging others for discoveries to paying others to validate and implement them? | Hold rights fixed. Change the lab’s alternatives and competing bids. |
| **15%** | How does competition between multiple ASI companies change the incentives to commercialize, disclose, withhold or accelerate discoveries? | Observe disclosures, rival entry, reservations and investment over time. |
| **10%** | How quickly do unimplemented discoveries lose economic value through technological obsolescence, independent rediscovery and competition? | Estimate how a delay changes bids when a rival can catch up. |
| **10%** | How much of an increase in scientific discovery translates into actual economic productivity and growth, and with what delay? | Link test results to repeat orders, unit costs, adoption and displaced output. |
| **5%** | Under what conditions would investing in additional validation and deployment capacity generate greater economic returns than investing in additional AI capabilities? | Compare the next dollar spent on AI, testing or production on the same time horizon. |
| **100%** | **Total** | |

**What one paper can establish.** Lead with the firm’s strategy and which side pays. Test whether the winner buys additional experiments or displaces rival work. Use the results to inform a wider study of growth. The model alone cannot identify the share of industry profits that will accrue to future ASI companies.

---

## My strategy for the company in January 2006

Assume the firm wants to maximize long-run private returns. It possesses a research roadmap. It still needs materials, equipment, skilled operators, financing and customers. I would use early partnerships to secure manufacturing access and learn which parts of the roadmap are ready for a factory.

### The first three decisions

1. **Secure a production partner.** Offer a nonexclusive license for a near-term silicon improvement. Ask for a dated pilot run, access to failed as well as successful results and a royalty tied to production. Make continued access conditional on milestones. Use the first receipts to finance further tests.
2. **Protect the experiments with the highest strategic value.** Keep sensitive process knowledge inside the firm. Sponsor an outside trial when the value of an earlier answer plus the value of the internal slot it frees exceeds the fee, leakage risk and work displaced.
3. **Decide whether to own the next line.** Compare expansion with contracting for the same work. Reserve capacity while a new line is under construction. If licensing revenue arrives too late, price the capital needed to bridge that gap.

| Candidate | What I would try first | Evidence that would change the decision |
| --- | --- | --- |
| PERC silicon | Work with an existing producer on the cost of adding process steps. | Poor yields or reliability outweigh the extra watts. |
| TOPCon and silicon heterojunction | Run parallel pilots before committing to one production process. | One route achieves repeatable output using equipment the partner already has. |
| Perovskite and silicon tandems | Start durability and scale-up tests early. Protect process details until results are reproducible. | Stable module output and credible production costs justify a larger line. |

### Why foresight has limits

[PERC was described well before 2006](https://www.sciencedirect.com/science/article/pii/S0927024815003244). The opportunity was to bring an economical manufacturing process forward. The [IEA PVPS industry survey](https://iea-pvps.org/wp-content/uploads/2020/01/tr_2006.pdf#page=22) and [SunPower’s silicon supply agreement](https://www.sec.gov/Archives/edgar/data/867773/000119312506144102/dex991.htm) show why input access belongs in the reconstruction. For perovskites, [durability and scaling](https://www.energy.gov/cmei/systems/perovskite-research-directions) are separate research problems.

These are proposed strategies. The workbook records efficiency achievements. It cannot tell us which designs were patentable, which steps could be skipped or whether a particular 2006 factory could make them. The simulation currently assumes that each technology must follow its recorded sequence.

---

## When a rival makes ownership worthwhile

**The most revealing choice is whether to build a pilot line.** Suppose the lab can pay 30 model units in 2006 to add four annual internal test slots starting in 2009. It has three internal slots to start, access to the full roadmap and a 60% success probability per attempt. Discount annual expected payoffs at 5%.

| Rival labs | Maximum build cost with 4 outside slots | Decision at 30 | Maximum build cost with 8 outside slots | Decision at 30 |
| ---: | ---: | --- | ---: | --- |
| 0 | 28.58 | Contract | 21.06 | Contract |
| 1 | 32.63 | Build | 24.55 | Contract |
| 3 | 36.51 | Build | 31.80 | Build |

The maximum cost is the discounted payoff with the new line less the payoff without it. With one rival and four outside slots, that difference is 105.16 − 72.53 = **32.63**. Doubling outside capacity lowers it to 24.55. At the same price, greater access to independent facilities can reverse the investment decision. The [scenario data](solar_replay/grid.json) hold rival behavior fixed. The [interactive explorer](solar_replay/Solar_explorer.html) lets the reader change the price and conditions.

### How the annual game works

Each year, the lab first receives milestones already observed in history. It can try the next step in each eligible category once. The model values a test at its success probability times one plus the last efficiency gain in percentage points, capped at two points. An unknown prior gain starts at 0.5. The highest values go in-house.

An outside deal gives a partner rights worth 40% of expected value. The lab keeps 50% and loses 10% through sharing. Each rival brings four independent projects. A [Vickrey–Clarke–Groves auction](https://www.kellogg.northwestern.edu/faculty/weber/decs-452/vcg.htm) charges the lab for the competing bids it displaces, subject to a reserve of 0.25 per slot. If rights worth 0.40 buy a slot priced at 0.25, the lab collects 0.15. If competition raises the price to 0.60, it pays 0.20.

### Can the lab buy progress for the whole industry?

With one rival and four outside slots, allowing the lab to add cash increases its outside attempts from 22.5 to 51.5. Rival attempts fall from 56.9 to 27.7. The facility runs 79.3 attempts instead of 79.4 across the period. The lab reaches 17.5 additional milestones early. Assessing the social gain requires measuring which rival projects lost their slots.

The game solves annual bidding and compares two investment strategies. It leaves strategic disclosure, rival responses to expansion and a joint twenty-year equilibrium for further research.

---

## How to put the solar simulation to a test

### Reconstruct the opportunity set

From the [NLR cell workbook](https://www.nlr.gov/pv/cell-efficiency), retain each year’s best efficiency by material class and cell type if it beats every earlier year, including pre-2006 observations. Include first appearances. Of 338 measurements in 2006–2025, nine marked off-chart are excluded. The remaining rows produce [155 milestones](solar_replay/milestones.csv) across 25 categories. Eight categories first appear during the window.

The largest bias is access to eventual winners. Add failed candidates and abandoned paths from project registers. For each potential shortcut, ask which earlier tools or discoveries were indispensable. Compare the ordered sequence with designs that can skip steps. Test whether the results survive alternative groupings and measurement uncertainty.

**An initial check.** Using only earlier years, pick three known technologies each year to predict new records. Over 2016–2025, the [retrospective comparison](solar_replay/hindcast.csv) gives 19.01 expected hits out of 30 for recent frequency, 12.25 for the previous gain and 8.96 for random selection. Tied ranks receive fractional credit. The replay uses the previous gain. Recent frequency is a serious alternative to test on a new period. Correctly predicting a record need not maximize profits.

### How sensitive is the headline?

For each milestone, subtract its simulated year from its recorded year. Average these differences across all 155 milestones, including zeros. The middle 90% of one-rival runs with the full roadmap and four outside slots span 0.85 to 1.36 years. This range describes variation across simulations under the same assumptions.

| Change one assumption | Mean years gained |
| --- | ---: |
| Success probability falls to 25% | 0.28 |
| Central case at 60% | 1.09 |
| Every attempt succeeds | 2.59 |

The three-year lead with eight outside slots beats the full roadmap with four in six of nine combinations of rivalry and success rates. In the central comparison its advantage averages 0.15 years. The middle 90% of paired paths span −0.14 to +0.41. The shorter lead can lose.

**The investment comparison needs prices.** Starting with three years of foresight and four slots, the full roadmap buys 0.37 additional years per milestone. Doubling slots instead buys 0.52. To rank returns per dollar, estimate what each change costs, translate earlier results into revenue or cost savings and discount both streams over the same horizon. The [full simulation note](solar_replay/Solar_replay.pdf) documents the comparisons.

---

## The evidence that would change my mind

**The contribution.** [Teece](https://doi.org/10.1016/0048-7333(86)90027-2) explains why complementary assets affect who profits. [Jones](https://www.nber.org/papers/w34312) studies bottlenecks in AI-assisted R&D. [Deals Not Done](https://www.nber.org/papers/w19679) examines failed licensing negotiations. The opportunity here is to measure how early access to additional designs changes the terms offered for the same project, whose work gets displaced and whether a firm then pays to expand capacity.

### A paid experiment with competing labs

Randomly assign entire markets to early or late access to a pool of equivalent designs and to few or many test slots. Put the same benchmark design in every portfolio. Fix its intrinsic quality, first available internal date, commercial rights and available information. Hold the rival count constant initially. Give each firm a financial incentive to maximize its portfolio payoff.

**Primary comparison.** For each capacity level, estimate how earlier access to competing designs changes the share of assigned benchmark projects receiving a lab-funded result by the deadline. Compare those effects across capacity levels. Keep declined and skipped offers in the denominator. Report 95% intervals accounting for assignment by market.

| Prediction | Test that could overturn it |
| --- | --- |
| Scarce slots cause cash sponsorship. | Add the same number of designs that use unrelated equipment. A similar effect would suggest attention or framing. |
| Paying buys priority. | Randomly permit cash alongside fixed rights. If total useful reports rise with little displacement, cash may activate idle capacity. |
| Competition encourages ownership. | Vary entry and construction costs. Compare take-up at each cost. Allow rivals to expand and respond to disclosure in later rounds. |

### Connect decisions to economic outcomes

Track time to the next competing design, revisions to bids, abandonment and the value of surviving contracts. Separate delayed tests from weaker projects by exploiting randomized access where possible. Compare disclosure rules and quantify the private cost of losing a lead. Use a matched human-generated pool to distinguish AI authorship from volume.

Follow designs through module production, first paid use and repeat orders. Measure output, yield and cost per watt, including displaced sales. Aggregate only after estimating adoption and substitution. A shorter research delay alone cannot establish GDP growth.

The [practice task](Pilot.html) tests report timing. This market experiment needs new tasks and a new power calculation. The [pilot budget](Research_plan.md) covers the earlier design. No participant or confidential firm data have been collected.

---

## A second reason why the lab might pay

The solar auction shows how rivals can bid up the price of an outside slot. The earlier [portfolio model](proposal/pipeline.py) isolates what happens when the lab’s own queue lengthens, even with no rival. Here twenty years means internal workload. In the solar study it means advance access to a sequence of designs.

**A one-off decision.** Suppose an early result is worth 6 units to a lab, including the value of its retained rights. Waiting is worth 4. It should surrender up to 2 units for certain early delivery, all else equal. If moving the test outside also lets another project earn 1 extra unit, the ceiling rises to 3. The actual offer can be lower because a partner may accept less.

### A portfolio the lab can optimize

All N designs arrive together and have equal prospects. The lab can run K internal tests per year. A design tested after t years is worth 12 × 2^(−t/5) to the lab. Publication is worth 1.5 and shelving is worth zero. If q designs remain after contracting, the value of the last one is **W(q) = max{1.5, 12 × 2^(−q/(5K))}**. Call the sum of these values over the queue H(q), using the integral from 0 to q for a large batch.

The lab can invite m ≤ N distinct partners at 0.1 per invitation, one partner per design. It offers a common fee f and commercial rights worth 3. Positive f is cash to the lab. A partner with private cost c, uniform from 0 to 10, accepts when c ≤ 3 − f. Outside results arrive immediately. Each is worth 6 to the lab. Let x be the cost cutoff between 0 and 10. Then f = 3 − x and expected outside volume z = mx/10.

> **The lab maximizes H(N − z) + (9 − x)z − 0.1m.** More outside work frees internal slots. Improving the terms to attract one more partner also improves the terms for everyone already willing to accept.

For fixed z above zero, use m = 10z/x. Minimizing x + 1/x subject to enough invitations gives x = max{1, 10z/N}. If everyone receives an offer and the solution is interior, **9 − 20z/N = W(N − z)**. To prohibit cash sponsorship, also require x ≤ 3. The solver checks its optimum against a direct search over fees and invitations.

### When the direction of payment reverses

At zero cash, 30% accept, so 70% remain. The last internal design must be worth 9 − 20 × 0.30 = 3. That takes ten years of decay. The initial workload at the crossover is therefore **10 / 0.70 = 14.3 years**. A single design would cross at its own ten-year wait.

**Which assumption matters most?** If the value of an early result falls from 6 to 2, the fee stays positive even with an arbitrarily long queue. If the half-life doubles, the crossover moves to 28.6 years. At a given workload, the ability to reuse evidence or retain rights can decide the direction of payment.

This solution assumes a common price, reliable delivery and enough independent partners. It optimizes a fixed batch. New arrivals, negotiation, secrecy, heterogeneous designs and investment during the queue could all change the decision.

---

## Who gains when the lab can pay cash?

This separate benchmark starts with 2,000 equivalent designs and 100 internal tests a year. The [scenario table](proposal/pipeline_scenarios.csv) shows rounded expected counts. Its payoff scale differs from the solar auction. A positive fee means the lab collects. In the third row the partner gives up alternative work worth 1.5, reducing its net benefit from 3 to 1.5. In the fourth, the lab’s retained value falls from 6 to 2.

| Case | Fee to lab | Outside now | Internal | Public | Internal work left |
| --- | ---: | ---: | ---: | ---: | ---: |
| Base case | −0.51 | 702 | 1,298 | 0 | 13.0 yr |
| Lab cannot pay cash | 0.00 | 600 | 1,400 | 0 | 14.0 yr |
| Busier partners | −1.41 | 582 | 1,418 | 0 | 14.2 yr |
| Less valuable feedback and rights | +1.25 | 350 | 1,500 | 150 | 15.0 yr |
| Value halves in 2.5 years | −0.75 | 750 | 750 | 500 | 7.5 yr |
| Internal capacity doubles | +0.59 | 481 | 1,519 | 0 | 7.6 yr |

**Build or buy?** Doubling capacity immediately raises the lab’s modeled payoff from 10,878.45 to 14,243.78 before expansion costs. The lab would pay up to 3,365.33 units for that package. It keeps more work in-house and still clears it sooner. Delayed construction requires recalculating the gain. A shorter queue can also reflect giving up on private development, as in the faster-decay case.

### Which comparison measures value capture?

In the base case, the accepting partner’s gain over its alternative is x − c. Its average is x/2, so all partners together earn zx/2. The lab’s payoff already includes transfers and posting costs. Compare the same base case with two alternatives.

| Starting point | Lab gains | Partners gain | Partner share of joint gain |
| --- | ---: | ---: | ---: |
| No outside contracts | 2,554.3 | 1,230.7 | **32.5%** |
| Outside contracts allowed, lab cannot pay cash | 65.2 | 330.7 | **83.5%** |

The lab pays about 0.51 on **all 702** outside tests, including 600 already attractive for the rights alone. This explains much of the second share. If the lab knew each partner’s cost and could offer exactly its minimum, partners could earn zero above their alternative. The split depends on information and bargaining. It says nothing about all future industry profits or consumer benefits.

**What reaches customers?** In this example, 102 additional tests happen earlier. If 20% pass and a successful design can launch in its test year, 40 annual production slots limit both cases to 200 first uses by year five. Raising that limit to 60 lets sponsorship lift first uses from 220 to 240. This [deployment example](proposal/pipeline_use.csv) holds bids fixed as production capacity changes.

[Three-page brief](Proposal_brief.md) · [Solar methods](solar_replay/METHODS.md) · [Portfolio calculations](proposal/README.md)
