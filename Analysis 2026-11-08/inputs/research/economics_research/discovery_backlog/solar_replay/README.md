# What if a solar lab knew the next 20 years?

**The Discovery Backlog** · A historical simulation of photovoltaic research, 2006–2025

Suppose a lab enters 2006 with a folder of promising solar cell designs that would otherwise appear over the next twenty years. It can try a few itself each year. For the rest it can offer licensing rights to a partner, pay for an earlier test, wait or invest in another line. How much time could it buy?

> **The most interesting comparison is three years of advance access with eight outside slots versus twenty years with four.** In the central simulation the first lab brings the average milestone forward by 1.24 years. The second gains 1.09 years. The advantage depends on how often experiments work and what rivals bid.

![A plot of average years gained by maximum head start and validation capacity, alongside cash per attempt under different levels of competition.](head_start.svg)

**A · Earlier designs or more testing?** With four outside slots, going from three years of advance access to the entire roadmap buys 0.37 years per milestone. Starting with the full roadmap and doubling outside slots buys 1.03 years. These comparisons measure time saved. The costs of acquiring more designs and building more equipment could differ substantially.

**B · The price can reverse.** As the sole bidder, the lab receives cash for commercial rights. With one rival it pays on average. With three rivals it pays more per outside attempt and secures fewer of them. The lab can benefit while other research teams lose access.

The exercise uses actual measurement years for 155 technical milestones. The designs, bids, capacity, costs and attempt outcomes are hypothetical. Each of 312 scenarios averages 1,000 simulation paths. The experiment measures earlier technical results. It cannot tell us when households would have bought cheaper panels.

[Interactive explorer](Solar_explorer.html) · [Results](scenarios.csv) · [Replication guide](METHODS.md)

---

## What the historical data can test

**Why solar?** Two public workbooks from the National Laboratory of the Rockies (NLR) give us dated research-cell measurements and a second record of module performance. Cells are a useful test of technical feasibility. Modules add a distinct engineering challenge. Neither workbook identifies the complete set of attempted designs.

### Building a twenty-year roadmap

The [research-cell workbook](https://www.nlr.gov/pv/cell-efficiency) contains 338 measurements dated 2006–2025. Exclude nine rows marked off-chart. Within each material class and cell type, retain the highest combined efficiency each year only if it beats all earlier years, including the pre-2006 history. Count the first observed result in a category once. This yields **155 annual advances across 25 categories**. Eight categories first appear during the window.

The [cell data guide](https://www.nlr.gov/docs/libraries/pv/nrel-record-cell-efficiency-data-table-guide.pdf) dates a result by measurement. Invention may precede that date. Small changes can fall within measurement uncertainty. A design in this exercise is a hypothetical way to reach a milestone. Several underlying designs could deliver the same result.

| Threshold first reached in these tables | Research cell | Module | Calendar gap |
| --- | ---: | ---: | ---: |
| Perovskite at 15% | 2013 | 2017 | 4 years |
| Perovskite at 20% | 2014 | 2024 | 10 years |
| Perovskite/silicon at 25% | 2018 | 2024 | 6 years |
| Perovskite/silicon at 30% | 2022 | 2025 | 3 years |

The [module workbook](https://www.nlr.gov/pv/module-efficiency) has 109 measurements during the window, including small submodules. The table pairs technology labels at the same efficiency threshold. The devices and research teams can differ. A gap measures the distance between two recorded achievements. Using it as a particular product’s time to market would be misleading.

### A prediction we could check without an AI company

At the start of each year, use past measurements to pick three known technology categories likely to set a new high that year. In 2016–2025, ranking by the frequency of advances over the preceding three years scored **19.01 expected hits out of 30**. Ranking by the latest gain scored 12.25 and uniform selection scored 8.96. Fractional hits average over tied rankings.

This retrospective check favors recent momentum for predicting records. It does not establish which design deserves investment. The categories share common shocks, and the workbook can contain later revisions. A stronger test would freeze the prediction rules and the available data before observing a new period.

---

## How the lab decides what to test

At each annual checkpoint the lab gets credit for results history has already delivered. It knows the order of future milestones in each technology and can try one step per technology per year. In the full-roadmap case it can start immediately. In a limited-access case it can start only within a specified number of years of each original measurement. Each attempt has a 60% chance of success in the central case. Failure consumes a slot and permits a retry next year.

**The lab chooses.** It ranks projects by the previous efficiency gain in their category, capped at two percentage points. It puts the highest-ranked candidates in three internal slots and bids for four outside slots for the rest. A partner receives commercial rights worth 40% of expected project value. The lab retains 50%. The other 10% represents a cost of sharing. Rivals each bring four independent projects to the same auction.

**The facility allocates capacity.** Winners pay the value of the competing bids they displace, with a minimum price. Commercial rights count toward payment. For example, if a project offers rights worth 0.40 and the price rises from 0.25 to 0.60, the lab moves from receiving 0.15 to paying 0.20. The [auction rule](https://www.kellogg.northwestern.edu/faculty/weber/decs-452/vcg.htm) solves the annual bidding problem under private values. The firms make fresh decisions each year. They do not optimize an entire twenty-year rivalry.

| Scenario | Available by 2010 | Lab’s outside attempts | Cash per attempt | Mean years gained |
| --- | ---: | ---: | ---: | ---: |
| Historical dates | 31.0 | — | — | 0.00 |
| Sole bidder | 43.6 | 70.6 | +0.163 | 1.39 |
| One rival | 40.7 | 51.5 | −0.075 | 1.09 |
| Three rivals | 36.9 | 27.1 | −0.387 | 0.74 |
| One rival, rights only | 37.4 | 22.5 | +0.154 | 0.72 |
| One rival, eight slots | 49.7 | 105.4 | +0.072 | 2.12 |

Positive cash goes to the AI lab. Attempts span the full period. Years gained average over all 155 milestones, including zero for each that arrives on its historical schedule. In the one-rival case, the middle 90% of simulated paths average 0.85 to 1.36 years early.

**What did the cash buy?** With one rival, allowing cash gives the lab 29.0 more outside attempts and 17.5 more early milestones. The rival loses 29.2 attempts. The facility runs 79.3 attempts instead of 79.4. Nearly every extra slot was taken from someone else. To measure the impact on society we would need outcomes for the displaced projects too.

---

## How I would turn this into a paper

**Proposed title** · *Twenty Years of Ideas — The Value of Foresight When Validation Is Scarce*

My main question would be how much acceleration a longer research lead buys at different levels of testing capacity. The game adds a second question. When access to the same equipment is contested, does paying more create additional evidence or change who gets it first?

### When does the result change?

With one rival and the full roadmap, lowering success per attempt from 60% to 25% cuts the mean lead from 1.09 years to 0.28. Even with perfect replication, the same market gains 2.59 years. Some steps must wait for earlier ones. In the deliberately optimistic case with one internal slot per category and guaranteed success, the gain reaches 6.46 years.

The following table shows the advantage in average years gained of **three years of access with eight slots** over **the full roadmap with four slots**. A negative number favors the longer lead. The sign changes in three of the nine comparisons.

| Success per attempt | No rival | One rival | Three rivals |
| --- | ---: | ---: | ---: |
| 25% | −0.004 | +0.104 | −0.027 |
| 60% | +0.088 | +0.151 | +0.127 |
| 100% | +0.056 | +0.026 | −0.011 |

Small differences deserve little weight. At the central setting the middle 90% of paired differences span −0.14 to +0.41 years. That range describes individual simulation paths, with the economic assumptions held fixed.

**Should the firm invest?** A line delivering four extra internal slots a year from 2009 raises the one-rival lab’s discounted payoff by 32.63 model units. At an upfront cost of 20 it would build. At 40 it would keep buying access. The result assumes a 5% discount rate and holds rival behavior fixed.

### The research design worth pursuing

1. **Recover the missing attempts.** Obtain dated candidate registers, including failures, duplicate designs, inputs that were unavailable and projects screened out. Reconstruct what a lab could have attempted in each historical year.
2. **Test the mechanism.** Vary access to genuinely unseen designs and test slots independently in a paid experiment. Record all bids and displaced projects. Include an option to finance new equipment.
3. **Challenge the simulation.** Estimate costs, success rates and dependencies on early cohorts. Predict later bids and results against simple alternatives. Follow matched designs into module testing and orders before making claims about deployment or growth.

The simulation gives the lab a list of eventual successes. Repeated failed attempts add delay, but permanent dead ends are missing. Recovering those projects is the most important improvement for a credible industry study.
