# Replication guide · Who pays to prove an idea?

Read the [short proposal](../Proposal_brief.pdf) and its [seven-page review](../Proposal_review.pdf). The [solar replay](../solar_replay/METHODS.md) supplies the main figure and the historical simulation. The [detailed pilot plan](../Research_plan.pdf) and [eight practice decisions](../Pilot.html) cover the original single-project experiment. For sensitivity to those assumptions, open the [earlier contract calculator](../Who_pays_to_prove_an_idea.html). All materials stay local.

## Reproduce the files

From this directory, run the following in order. The calculations below use the Python standard library. Rendering uses Markdown, WeasyPrint, pypdfium2 and Pillow. The original study's Python modules supply the graphic and page styles. Rendering the brief uses the saved [solar chart](../solar_replay/head_start.svg). To recalculate the solar scenarios, follow the separate [solar instructions](../solar_replay/METHODS.md). The PDFs and self-contained practice file can be shared separately.

```powershell
python analysis.py
python pipeline.py
python charts.py
python render.py
node check.cjs
```

The final command is an optional offline check of the practice market. It uses Node's built-in modules. The first four commands regenerate the analysis, figures, PDFs and practice HTML. They leave the manually transcribed inputs and proposal text in place.

## Which model produced which result?

The [revised model](pipeline.py) chooses how many comparable designs to offer outside and the common price for the entire batch. A partner that accepts releases an internal slot for the remaining designs. At zero cash, the 14.3 years in the [new figure](pipeline.svg) measure the **initial stock divided by annual capacity**. The earlier [single-project model](../model.py) prices a particular project's own delay and allows different prices down a priority list. Its ten-year threshold measures **that project's wait**. The earlier model does not value the slot freed for subsequent projects. The two portfolio totals answer different questions.

The new figure's second panel starts at 2,000 projects and pauses arrivals. Outside tests finish immediately, internal tests proceed at 100 per year, 20% of all tests pass and each pass can launch the same year. The calculation assumes identical pass rates, no withdrawals and distinct projects. The two launch limits are alternative cases. The figure shows changes relative to allowing commercial rights without cash sponsorship. The lab takes the value of a test as given, so the launch constraint affects measured uses and does not feed back into bids. Treat the launch counts as conditional scenarios.

## Data map

| File | Status and unit |
| --- | --- |
| [Sources](source_register.csv) | Availability, limitations, links and optional sources. No restricted data have been acquired. |
| [Facility records](facilities.csv) · [Ratios](allocations.csv) | Five reported facility periods and arithmetic based on them. Missing proposal counts are unknown. The original [ALS table](../als_2027_1.csv) lists 19 beamlines. |
| [Contract records](contract_events.csv) | Manual coding of two dated SEC sources. Rows overlap and must never be summed. |
| [Local electricity series](../../../datacenter_100GW/model/eia_hourly.csv) | Archived public EIA input, with gaps, from the [regional study](../../../datacenter_100GW/model/README.md). |
| [Weekly scores](weekly_scores.csv) | 56 complete historical cases × 6 rules. One row per rule with the start timestamp of the first hourly endpoint in each week. |
| [Choices](selection_replay.csv) · [Summary](replay_summary.csv) | Every shortlist size within case and aggregate results. Equal weight per case. Ties favor the shorter lookback. |
| [Partial weeks](partial_weeks.csv) | Rerun requiring at least 84 matched hours per week. No imputation. |
| [Combined review](combined_review.csv) | Exploratory selection by lowest mean of A and B over the shortlist. Also shows average rule-based scores on the 12-point scale. |
| [Model cells](model_cells.csv) | Optimal posted offers on the quarter-point grid under the specified fixed values. These are theoretical reference points. |
| [Portfolio decisions](pipeline_scenarios.csv) · [Fee curve](pipeline_curve.csv) | Revised brief. One row per assumption set or workload. Prices and outcomes are calculated in model units. A blank fee means no offer. |
| [Gains](pipeline_gains.csv) · [Launch scenarios](pipeline_use.csv) | Joint private gains with two different comparison groups. Annual tests, passes, first uses and waiting stocks by capacity. |
| [Earlier deployment scenarios](deployment.csv) | Separate benchmark without outside contracting. The left panel of [the earlier figure](strategy.png) uses the independent-partner case from [the original contract model](../figure_1.csv). The right panel separately varies tests and launch slots. |
| [Power estimates](power.csv) · [Monte Carlo check](power_check.csv) | Budgets, effects and simulated rejection frequencies under stated assumptions. No human outcomes. |
| [Practice template](pilot.in) | Source for the browser rehearsal. Uses a computer tester, random or manual settings and local CSV export. It includes answer keys. |

## Interpretation and implementation

The scoring demonstration looks at the same clock hour over the previous 1, 2, 3, 7, 14 or 28 days to forecast combined wind and solar. Week A screens rules, B provides evidence and C evaluates the final choice. Test outcomes are held back in the interface until the eighth choice. Repeated rehearsal can reveal cases, which is another reason to reserve different data for real collection.

Each CSV exported by the prototype records one run with eight rows. The fields include the area and block keys, treatment settings, offer flag, signed price (blank if skipped), simulated cost, delivery, sponsorship, signed transfer, posting cost, final rule, held-out error, quality points and payoff. A zero transfer can arise from a rejected, skipped or free offer. Use the flags to distinguish them. No personal identifier is generated or requested.

A production protocol would assign a random pseudonymous owner ID, log the randomization block and timestamps, precommit the random cost draws, secure the answer key outside the client, preserve missed rounds and collect payment information separately. Never analyze practice exports as randomized participant data. The registration draft is in the detailed plan, and no trial has been registered or run.
