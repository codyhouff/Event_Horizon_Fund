# The Discovery Backlog in the Age of ASI

**The market for validation and deployment** · Economics research proposal

> On January 1, 2006, an AI company receives the blueprints for twenty years of solar cell advances. It still has to build and test them. Which projects should it keep, which should it license, and when should it build its own pilot line?

## 1. Potential abstract

Artificial superintelligence (ASI) could give firms more promising designs than they can test. We study the value of that head start by replaying photovoltaic research from 2006 to 2025. A hypothetical lab can test designs internally, trade commercial rights for outside experiments, offer cash, wait or invest in equipment. Rival labs bid for the same facilities.

In the central simulation, a lab with three years of advance access and eight outside test slots a year reaches milestones earlier on average than a lab with the full roadmap and four slots. Cash buys priority but adds little testing across the facility. We propose to test these predictions using bids, unsuccessful projects and manufacturing records.

## 2. Main research questions

| Importance | Research question |
| ---: | --- |
| **25%** | What is the optimal strategy for an AI company possessing decades' worth of potential discoveries, designs and inventions? |
| **20%** | Who captures the economic value of innovation when scientific ideas become abundant but validation and deployment capacity remain scarce? |
| **15%** | Under what conditions do AI companies transition from charging others for discoveries to paying others to validate and implement them? |
| **15%** | How does competition between multiple ASI companies change the incentives to commercialize, disclose, withhold or accelerate discoveries? |
| **10%** | How quickly do unimplemented discoveries lose economic value through technological obsolescence, independent rediscovery and competition? |
| **10%** | How much of an increase in scientific discovery translates into actual economic productivity and growth, and with what delay? |
| **5%** | Under what conditions would investing in additional validation and deployment capacity generate greater economic returns than investing in additional AI capabilities? |
| **100%** | **Total** |

---

## 3. Data sources

**Solar cells provide the historical test case.** The National Laboratory of the Rockies (NLR) records when researchers measured a device. We also need to know when a factory could reproduce it at an acceptable cost.

| Evidence | How the paper uses it |
| --- | --- |
| [NLR research cells](https://www.nlr.gov/pv/cell-efficiency) · 338 measurements in 2006–2025 | Reconstruct 155 annual efficiency advances in 25 categories. The [measurement dates](https://www.nlr.gov/docs/libraries/pv/nrel-record-cell-efficiency-data-table-guide.pdf) anchor the historical comparison. The blueprints are hypothetical. |
| [NLR photovoltaic modules](https://www.nlr.gov/pv/module-efficiency) · 109 measurements | Compare technical progress at two scales. Perovskite cells first reached 20% efficiency in these tables in 2014 and modules in 2024. Different devices and teams may account for the two records. |
| [IEA PVPS industry report](https://iea-pvps.org/wp-content/uploads/2020/01/tr_2006.pdf#page=22) and [SunPower’s supply agreement](https://www.sec.gov/Archives/edgar/data/867773/000119312506144102/dex991.htm) | Reconstruct constraints on silicon supply, factory capacity and equipment. The pilot uses assumed capacity and prices. |
| Lab and manufacturer records needed | Recover failed attempts, rejected offers, licensing terms, equipment costs, pilot yields, delivery dates and repeat orders. These would let us estimate who earned the returns. |
| [Anthropic’s AECI](https://www.anthropic.com/research/working-papers/2026-04) and [battery research](https://web.mit.edu/braatzgroup/Attia_Nature_2020.pdf#page=3) | Use AI capability paths for timing scenarios. Use battery testing to study how firms screen weak designs. Neither source establishes the number of valuable solar ideas. |

## 4. Analysis and methodology

1. **Reconstruct the roadmap.** Compare advance access of 3, 5, 10 or 20 years. Allow one step per technology each year. Historical milestones enter on their recorded dates if the AI lab has yet to reach them.
2. **Model the game.** The lab reserves three internal slots for its highest-ranked designs each year. An outside facility auctions additional slots. Commercial rights count toward payment. When rivals bid up the price, the lab may have to add cash.
3. **Compare strategies.** Run 1,000 paths for each of 312 settings. Vary rivals, success rates, outside slots, cash payments and investment in a new line. Measure time saved across all 155 milestones, including zero for each that arrives on schedule.
4. **Test the predictions.** Vary access to designs and test slots independently in a paid experiment. Count displaced projects. Follow matched designs into production to estimate costs, adoption and productivity.

**A first historical check.** In 2016–2025, picking three technologies each year by frequency of recent advances predicted about 19 new records in 30 selections. The replay’s ranking by the size of the last gain predicted about 12. The paper should compare both rules on fresh data.

---

## 5. Main graph and expected results

![Solar simulations. Earlier designs and more outside tests both accelerate research. Adding rival bidders reverses the direction of cash payments.](solar_replay/head_start.svg)

**A · How much time does foresight buy?** With one rival and a 60% success probability, the full roadmap and four outside slots save **1.09 years** per milestone. Three years of advance access and eight slots save **1.24 years**. The full roadmap with eight slots saves **2.12 years**. The ranking changes under some assumptions.

**B · Who pays?** With four outside slots and the full roadmap, the lab receives 0.163 model units per outside attempt as the only bidder. With one rival it pays 0.075 on average. With three it pays 0.387. These are simulated transfers. Profit shares require costs and the value of retained rights.

## 6. Expected principal findings

- **Company strategy.** License designs that existing factories can use. Negotiate access to test results, including failures. Keep sensitive projects in-house. Test whether licensing revenue can finance a pilot line.
- **Competition and investment.** With four outside slots and a construction cost of 30 model units, the lab relies on existing capacity when bidding alone and adds its own line when one rival enters.
- **Priority and progress.** With one rival, allowing cash buys the lab 29 more outside attempts over twenty years. Its rival loses about 29. Faster progress for one firm can leave total testing almost unchanged.

The sample favors eventual successes. The model omits permanent dead ends. Ranking investments in AI and equipment requires comparable costs and the value of earlier output. Estimating GDP effects also requires adoption data.

## 7. The potential headline conclusion

> **A company with three years of foresight can beat one with twenty if it can test more designs. Competition for scarce facilities can turn an inventor into a buyer of validation.**

[Research review](Proposal_review.md) · [Interactive solar simulation](solar_replay/Solar_explorer.html) · [Solar study](solar_replay/Solar_replay.pdf) · [Methods and data](solar_replay/METHODS.md)
