# Solar replay · replication guide

Read the [four-page note](Solar_replay.pdf) and change assumptions in the [offline explorer](Solar_explorer.html). The experiment uses a separate solar example and leaves the battery proposal and earlier pricing model intact.

## Reproduce locally

Run these commands from this folder. The first two use Python 3.10+ and its standard library. The simulation requires NumPy. The renderer also uses the parent project’s figure helpers, Python Markdown, WeasyPrint, pypdfium2 and Pillow. Node runs an optional offline interface check. No web requests or human responses are needed.

```powershell
python history.py
python hindcast.py
python replay.py
python grid.py
python build.py
node check.cjs
```

## Historical inputs

NLR workbooks were downloaded on 28 December 2026, Chicago time. Each is pinned to the saved copy by a checksum in [history.py](history.py). New releases may change lines, definitions or measurement dates. The program reads cached spreadsheet values only.

- [Cell documentation](https://www.nlr.gov/pv/cell-efficiency) · [Source workbook](https://www.nlr.gov/docs/libraries/pv/cell-efficiency-data-table.xlsx) · [Frozen copy](nlr_cells.xlsx) · [Extract](cells_through_2025.csv). Sheet 1 uses columns D, G, H and M for year, class, type and combined efficiency. Within-category comparisons use the same column across decades. Source row numbers are preserved.
- [Module documentation](https://www.nlr.gov/pv/module-efficiency) · [Source workbook](https://www.nlr.gov/docs/libraries/pv/solar-module-efficiency-table.xlsx) · [Frozen copy](nlr_modules.xlsx) · [Extract](modules_through_2025.csv). Sheet 1 uses C, F, G and L. When L is absent, use revised field K. A fraction below 1 in K is multiplied by 100 to put it on the percent scale. The CSV preserves this decision for each row. See the [module guide](https://www.nlr.gov/docs/libraries/pv/solar-module-efficiency-data-guide.pdf).
- [Milestones](milestones.csv) are strict improvements in annual within-class-and-type maxima. The first observation counts. Exclude off-chart types and round efficiencies to five decimal places before comparisons. Keep the earliest source row for tied annual maxima. Changes in measurement precision, device area and test conditions can matter. The grouping does not imply a genuine technological dependency.
- [Threshold comparisons](thresholds.csv) cover seven explicitly aligned families in history.py and thresholds from 10% to 35% in steps of five percentage points. Retain thresholds first crossed by cells in 2006–2025. A blank means no qualifying module row through 2025. A single row may cross several thresholds, so these comparisons are dependent. The four examples in the note illustrate specific trajectories. There is no device-level or patent-level linkage.
- [Prediction audit](hindcast.csv) uses only types with a prior observation, with no requirement of a later record. For each year pick three by the last improvement, number of record years in the last three years or equal weight. A boundary tie is averaged over the available slots. First appearances and initial scores get 0.5, improvements are capped at two percentage points. The previous-gain rule initializes each track in 2006. Scores for 2006–2015 and 2016–2025 use rolling prior information. The audit was designed after seeing the file. Time ordering alone cannot remove retrospective selection or revisions.

## What is solved

Each checkpoint starts by crediting the lab with milestones reached in the observed historical sequence, which is assumed unaffected by the lab. A technology can be advanced at most once more at that checkpoint. Its next design can be tried if the permitted lead reaches its measurement date. The full setting allows all 20 years of designs from 2006, with the same within-type order constraint. The shorter settings use rolling availability. Capabilities, feasibility and ownership are all hypothetical. The lab never sees precise future dates for scoring. It sees the next eligible candidates, so it benefits from knowing that successful trajectories exist.

For each candidate let g be the last achieved efficiency improvement in percentage points capped at two, or 0.5 when no previous step size is available since 2006. Its one-round value is v = p × (1 + g), where p is the success probability. This pricing index is an illustrative payoff from technical learning. It does not measure revenue, and gives no reward solely for maximizing measured calendar acceleration. The score depends on the previous gain even if the next step has a different realized magnitude. The equal-score and known-next-gain cases test alternative rankings. Comparisons across scoring rules should use time outcomes because the objective changes. If an attempt fails it may be retried until the historical milestone arrives. There are no permanently invalid blueprints.

### Allocation and transfers

1. The lab sorts by v. Internal tests yield v and external tests yield at most 0.9v before bidding costs. For any given number of outside wins, exchanging a higher-valued outside project for a lower-valued internal one increases joint value by 0.1 times their value difference. This proves the internal-first ranking for the unrestricted stage. Internal equipment is sunk and outside tests compete at one facility.
2. The lab submits declining marginal bids of 0.9v for the remaining designs. The 0.9 combines retained benefit of 0.5v and partner commercial rights of 0.4v. Each rival submits four declining marginal values, obtained by sorting four independent uniform draws between 0.1 and 1.2. Rival opportunities are independent of the focal roadmap. Rivals compete for testing access, with no direct product-market preemption.
3. A [Vickrey–Clarke–Groves auction](https://www.kellogg.northwestern.edu/faculty/weber/decs-452/vcg.htm) awards the S highest bids, including S dummy reserve bids of 0.25. For q wins the lab owes the sum of the lowest q of the S best rival or reserve bids. This equals the value displaced by the lab. Its cash receipt is the value of rights less this price, which can be negative. The signed average divides total cash by total outside attempts across all runs. Zero attempts give an undefined price.
4. With private values and no strategic spillovers, the unrestricted lab maximizes one-round payoff by bidding its marginal values. In the rights-only comparison its bids are capped at 0.4v, a specified policy restricting cash outflows. Cash paid to the lab is still permitted. The model applies this policy directly. It does not solve for renegotiation or collusion. A fresh auction clears each year. No claim of a dynamic equilibrium or of optimal strategic delay across years is made.
5. The optional line investment compares average one-round expected payoffs, discounted to 2006 at 5%, with and without four additional internal slots from 2009 onward. Subtract the entire user-specified construction cost once in 2006. Under unchanged rival bids and the same annual policies the payoff difference is the maximum upfront price. Rivals never expand endogenously. Industry testing here covers just the modeled outside facility. Rival scientific outcomes are not simulated.

## Outcomes and checks

- [Named cases](settings.csv) · [Results](scenarios.csv) · [Annual checkpoints](annual.csv) · [Paired comparisons](paired.csv) · [By technology](technology.csv) · [Example run](first_run_choices.csv). Each scenario runs 1,000 paths using seed 282006 and matched draws by year and technology. The same random streams are reused across scenarios. A single path is for inspection only.
- **Mean years early** is the sum, across milestones, of historical measurement year minus the first year available in that path, divided by 155. For a milestone never reached early, this adds zero. The program checks equivalence to the area between the annual cumulative paths divided by 155. All paths meet in 2025 by construction. Early successes and cumulative availability by 2010 answer different questions.
- **Intervals** are 5th and 95th percentiles across simulation paths. A simulation standard error in paired.csv measures precision conditional on the model. No interval describes the uncertainty in market rules, costs or technical feasibility.
- [Dashboard results](grid.json) contain 312 unique settings and their annual paths. The six controls span four advance windows, three outside capacities, three bidder counts, three success rates, two internal schedules and two payment rules. With zero outside slots both market controls become irrelevant. The [interface](explorer.in) embeds the results at build time.
- [replay.py](replay.py) checks auction allocations against exhaustive quantity choices, optimal assignment against small enumerated portfolios, the sign of restricted payments, the total lead and the imposed calendar bounds. [check.cjs](check.cjs) exercises the HTML calculations for all 312 settings in Node. Changing inputs requires regenerating the written numerical examples as well as the tables.

