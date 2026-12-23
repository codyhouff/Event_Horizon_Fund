# Frontier training power through 2030 and AECI milestones

**Event Horizon Fund · 21 December 2026**  
[Read the 11-page study](AECI_training.pdf) · [Peak power at 12 milestones](evidence/at_milestones.csv) · [Sources and calculations](evidence/README.md) · [AECI calculator](AECI_training.html#calculator) · [Research fleet calculator](AECI_training.html#fleet) · [Original AECI paths](../../AECI_data_graph/README.md) · [100 GW design](../README.md)

For a comparison with whole campuses, see the [online and planned capacity tracker](../campuses/campuses.html) and [charts through 2032](../campuses/campuses.pdf). The campus rankings use IT power. The training estimates include facility overhead.

## How large could one frontier training run get?

Two projections from [Epoch AI’s model data](https://epoch.ai/data/ai-models-documentation/downloads) give **4.35 GW and 15.93 GW of peak facility power by the end of 2030**. The first fits the largest recorded run per year. The second projects training operations and throughput per watt separately and holds future runs at 120 days. They are alternative scenarios. AECI supplies the dates of interest, and the power estimates describe a potential run at those dates.

![Estimated peak facility watts for frontier models and two projections to 2030](evidence/training_power.svg)

| Fund milestone | Date | Peak power trend | Compute projection |
|---|---|---:|---:|
| 250 · Combined | Q4 2027 | 507 MW | 698 MW |
| 300 · Combined | Q2 2028 | 725 MW | 1.17 GW |
| 300 · Moderate | Q1 2029 | 1.24 GW | 2.57 GW |
| 300 · Linear | Q2 2030 | 3.04 GW | 9.46 GW |
| 450 · Combined | Q3 2029 | 1.78 GW | 4.33 GW |

**How much weight should we give the estimates?** Only 17 of 38 eligible records have power figures. Using data since 2021 instead of 2020 moves the direct end-2030 estimate to about 14.5 GW. A 100 GW IT fleet would still be much larger than either example for a single run. AI 2027 offers a useful workload comparison. In its [late-2027 racing scenario](https://ai-2027.com/research/compute-forecast), experiments and synthetic data take 57% of compute while training takes 20%.

**How much power does 300 AECI require?** Only two of the fund’s six models with both training operations and scores have power estimates. The [efficiency tests](evidence/README.md) show that the accelerated AECI dates and older scaling patterns disagree. That leaves the minimum power unresolved. See [quarterly projections](evidence/quarterly.csv), [historical checks](evidence/backtest.csv), [model records](evidence/sample.csv) and [AI 2027 evidence](evidence/README.md#ai-2027-and-the-difference-between-a-lab-and-a-run).

## Earlier IT budget for comparison

The figures below describe a hypothetical compute budget starting at 3 × 10²⁶ operations in November 2026. They use **installed IT power**. The projections above include facility overhead and use observed hardware estimates instead.

**The fund’s Combined path reaches 300 AECI in Q2 2028.** Moderate crosses in Q1 2029 and Linear in Q2 2030. These are the first quarter ends with a score of at least 300. At those dates the budget model gives **383 MW, 865 MW and 3.36 GW** of installed IT power for one 120-day run.

The [AECI forecasts](../../AECI_data_graph/README.md#forecast-assumptions) supply the dates. The training model independently estimates how much power a run with that quarter’s compute budget would use. Whether the resulting model can achieve the score remains an open question.

![Combined, Moderate and Linear crossings of 300 AECI and the corresponding installed power budgets for one run](power_to_450.svg)

### Installed IT at each forecast date under the earlier budget

The [table in CSV](AECI_power_by_level.csv) includes site electricity in TWh. The [underlying data](scenarios.csv) also show operations, average meter power and sensitivity to the starting budget and growth rate.

| AECI | Illustrative comparison | Combined | Moderate | Linear |
|---:|---|---|---|---|
| 195 | AGI | Q1 2027 · 99 MW | Q1 2027 · 99 MW | Q1 2027 · 99 MW |
| 211.3 | Average tech company (US) | Q2 2027 · 129 MW | Q2 2027 · 129 MW | Q3 2027 · 170 MW |
| 220 | Strong AGI | Q3 2027 · 170 MW | Q3 2027 · 170 MW | Q4 2027 · 223 MW |
| 250 | ASI | Q4 2027 · 223 MW | Q2 2028 · 383 MW | Q4 2028 · 659 MW |
| 270.7 | Top tech company | Q1 2028 · 292 MW | Q3 2028 · 503 MW | Q3 2029 · 1.49 GW |
| 297.9 | All U.S. tech companies | Q2 2028 · 383 MW | Q1 2029 · 865 MW | Q2 2030 · 3.36 GW |
| **300** | Extreme ASI | **Q2 2028 · 383 MW** | **Q1 2029 · 865 MW** | **Q2 2030 · 3.36 GW** |
| 323 | Entire U.S. workforce | Q3 2028 · 503 MW | Q3 2029 · 1.49 GW | Not by 2030 |
| 345 | Entire global workforce | Q4 2028 · 659 MW | Q4 2029 · 1.95 GW | Not by 2030 |
| 375 | Civilization-scale intelligence | Q4 2028 · 659 MW | Q2 2030 · 3.36 GW | Not by 2030 |
| 400 | Post-human intelligence | Q1 2029 · 865 MW | Q4 2030 · 5.79 GW | Not by 2030 |
| 450 | Beyond human comprehension | Q3 2029 · 1.49 GW | Not by 2030 | Not by 2030 |

Each date comes from [the crossing file](../../AECI_data_graph/AECI_crossings.csv) and is checked against [the quarterly scores](../../AECI_data_graph/AECI_quarterly.csv). A quarter maps to a single training budget. For example, Combined jumps from 330 to 375 in Q4 2028, so 345 and 375 have the same date and power. “Not by 2030” leaves power and energy blank because the forecast has ended. Labels are speculative, particularly above 300.

## Why did the other table show 2030, 2031 and 2033?

The [constant-rate test](constant_rate_by_level.csv) asks what would happen if AECI grew by 32, 26.5 or 18.4 points each year from 186.3 in November 2026. Those assumptions put 300 in Q2 2030, Q1 2031 and Q1 2033. The fund’s Combined forecast allows acceleration. Reaching 300 by June 2028 takes an average gain of about 69 points a year over that interval.

The Linear path and the 32-point test both cross in Q2 2030. The fund table uses the **quarter end** and gets 3.36 GW. The constant-rate test uses the **fractional year** of its crossing and gets 3.05 GW. The appendix retains the [constant-rate graph](constant_rate_power.svg) and [444 sensitivity cases](crossings_by_efficiency.csv) separately. They have no probability weights.

## Does the first 300 AECI model need a 100 GW campus?

The fund’s dates alone cannot answer that. For the Combined crossing, changing the assumed starting run from 10²⁶ to 10²⁷ operations moves the estimated 2028 budget from **128 MW to 1.28 GW**. Even the central 383 MW example would score only about **217** if we imposed the separate five-point scaling test with 10× annual software gains. An early 300 would require faster effective progress, a larger run or a different relationship between training and capability. The [campus tests](sensitivity.csv) let you compare 1, 10 and 100 GW at each available forecast date.

## From one training run to the whole research program

**What the paper can tell us.** [Figure 2](https://www.anthropic.com/research/working-papers/2026-04/recursive-self-improvement-and-the-pace-of-ai-progress.pdf#page=5) shows how soon research might deliver 300 AECI. Its 216 cases share input growth assumptions across the first two panels. The 5× input on [page 13](https://www.anthropic.com/research/working-papers/2026-04/recursive-self-improvement-and-the-pace-of-ai-progress.pdf#page=13) applies to research compute. It cannot be assigned directly to the final training run or to electrical demand. [Table 1](https://www.anthropic.com/research/working-papers/2026-04/recursive-self-improvement-and-the-pace-of-ai-progress.pdf#page=29) is particularly informative. Freezing research compute and researcher counts from January 2027 delays 300 by a median of 12.6 months across all cases, with sharply different results by feedback regime. Even with a freeze, a lab can change which jobs get its compute. The study does not identify a physical requirement.

**What labs observed.** [METR, pp. 2–3 and 7](https://metr.org/anthropic-ai-rd-acceleration-assessment-oct-2026.pdf#page=2) found AECI growth accelerated without a corresponding acceleration of training-compute growth. This still allows substantial growth in training FLOP. METR flags uncertainty and redactions. [OpenAI’s November report](https://openai.com/index/research-acceleration-jagged-frontier/) reports experiments per active experimenter. Their count cannot tell us the energy per experiment. [Scaling for Performance](https://epoch.ai/files/Scaling_for_Performance.pdf#page=5) explains why improvements in a training metric cannot by themselves establish how much research output is available on fixed hardware.

**How to read the fleet estimates.** [Denain and Wu](https://epoch.ai/gradient-updates/r-and-d-vs-training-compute) estimated the fraction of R&D compute spending devoted to final training runs for released models at OpenAI (2024), Z.ai (H2 2024–H1 2025) and MiniMax (Q4 2024–Q3 2025). The comparison is across all qualifying releases over each interval. A single run-equivalent means the year's final runs together used as many IT GW-days as one reference run. A research program may support many future releases. No fraction of all R&D has been causally allocated to a particular model.

The [108 sensitivity cases](research_fleet.csv) vary capacity, the number of run-equivalents, the spending share and other workloads’ price per IT GW-day. If final runs occupy F = capacity × days × runs / 365 annualized GW, their spending share is s and other R&D costs k times as much per reserved IT GW-day, the total annualized R&D capacity is F × [1 + (1 − s)/(s × k)]. One active run plus uniformly scheduled other work gives the concurrent IT column. The CSV assumes sequential final runs fit within one year. The calculator flags overlap if that is impossible. Energy assumes all workloads share the study's duty cycle and PUE. Underutilization, older chips, geography or different hardware prices can change these results materially. Customer inference is excluded.

## Inputs and units

The comparison starts at the fund’s November 2026 internal model observation of 186.3 at decimal year 2026.857. [Anthropic’s Figure 2](https://www.anthropic.com/research/measuring-capabilities-pacing-frontier) gives no corresponding run size. The 3 × 10²⁶ FLOP proxy sits roughly halfway on a logarithmic scale between 10²⁶ and 10²⁷. The low value is informed by Anthropic's group disclosure. The high value is close to [Epoch’s GPT-6 Astra estimate](https://epoch.ai/models/gpt-6-astra). Neither identifies the actual internal run. The energy comparisons assume the successful training workload is spread evenly over the window. Different stages may need different hardware, peak capacity and serial time.

| Symbol | Default | Meaning |
| --- | --- | --- |
| F₀ | 3 × 10²⁶ FLOP | Starting physical operations in one successful run |
| g | 4× a year | Budget of operations per run. Compare the 3.25× GPT pair and [Epoch’s broader 5× trend](https://epoch.ai/trends). |
| h | 1.35× a year | Growth in delivered FLOP per IT joule, a scenario informed by GPU history |
| η₀ | 0.50 TFLOP/J | Useful training operations per joule on the IT side, already allowing for computational inefficiency |
| a | 10× a year | Equivalent gain at fixed training compute, informed by [Ho’s judgment](https://epoch.ai/gradient-updates/the-least-understood-driver-of-ai-progress) |
| b | 5 | Points per unit of natural log effective compute. [Jones et al., pp. 16–17](https://www.anthropic.com/research/working-papers/2026-04/recursive-self-improvement-and-the-pace-of-ai-progress.pdf#page=17) discuss older public ECI estimates. Transferring them to AECI is a stress test. |
| D, u, PUE | 120 days, 90%, 1.15 | Duration, average electrical load divided by installed IT power, and facility energy per unit IT energy |

**Forecast calculation.** Set t to the first qualifying quarter end minus 2026.857. Q1 through Q4 end at year plus 0.25, 0.50, 0.75 and 1.00. After t years the physical budget is F = F₀ × gᵗ. Software and slope do not set the forecast date or this budget.

**Independent test only.** The hypothetical gain in the older scaling test is b × ln[(F / F₀) × aᵗ]. Therefore the crossing time is (target − 186.3) / [b × ln(g × a)]. In the 32-point case it is simply (target − 186.3) / 32. Software is already included in an observed pace. Adding it again would double count. A doubling in software task duration per five AECI points has no role in these equations.

Rated IT GW = F / [D × 86,400 × u × η₀ × hᵗ × 10²¹]. Site TWh = rated IT GW × u × PUE × D × 24 / 1,000. The electrical load factor is distinct from GPU throughput utilization. Doubling the time halves required power at fixed hardware and FLOP. Electricity stays the same. Hardware gains only improve this conversion. The assumptions ignore downtime beyond the efficiency allowance, communication losses at novel scales, and any effect of changing the training duration on capability.

**100 GW in the independent test.** At 4× annual run growth, the implied power grows 4 / 1.35 ≈ 2.96× per year. It reaches 100 GW after 6.77 years. A mean gain faster than 16.8 points per year crosses 300 first under these particular assumptions. With 5× annual run growth, a = 10 and b = 5, the first crossing requires about 130 GW. With 2× annual run growth and otherwise identical assumptions, the crossing is later at about 1.27 GW. Either extrapolation requires sustained efficiency gains even as research budgets diverge. A site that cannot fit the run might take longer, split work, change algorithms or never attempt it.

For a separate example, the [100 GW fleet](../README.md) could allocate 5 GW to the largest run, 15 GW to other research and 80 GW to inference. No installed-base forecast follows from AECI alone. The initial successful training run excludes parallel exploration, prior checkpoints outside that run, lab overhead, deployment and repeated inference. Neither a synchronized 100 GW machine nor profitable demand for a 100 GW fleet is established.

## Historical audit

[Training inputs](runs.csv) are selected, rounded fields from the [Epoch AI notable models dataset](https://epoch.ai/data/ai-models-documentation/downloads) retrieved on 21 December 2026. [Live CSV](https://epoch.ai/data/notable_ai_models.csv) may change. Confidence labels refer to Epoch’s estimates. We use the June GPT-4 entry to match the chart and exclude its earlier release from the comparisons. The earlier GPT-4.5 number in some dated Epoch articles differs from the current CSV. We use the CSV. [History](history.csv) joins only matched scores from [Figure 2 data](../../AECI_data_graph/data/figure2.csv). Closed-model FLOP may be uncertain by multiples. Training stages differ and some models reuse earlier training. The sources are a convenience sample.

[Epoch’s peak facility power](https://epoch.ai/data/ai-models-documentation/estimation#estimating-power-draw) uses chip count, rated chip watts, server overhead and PUE. Historical GWh uses 75% of that power for the hours shown, borrowing the average-to-peak assumption from [Epoch’s Grok 4 study](https://epoch.ai/data-insights/grok-4-training-resources). For GPT-6 Astra, the notes give roughly 5 × 10²⁶ to 2 × 10²⁷ FLOP assuming about 100,000 GB200s for around 90 days. The power and FLOP estimates share those assumptions. We use 1.08 as an approximate historical PUE solely to illustrate IT-side efficiency. At 75% of peak, the 2026 GB200 examples imply 0.28, 0.52 and 0.75 TFLOP/J. They are not measured efficiencies. Different numerical precision, model architectures and counting conventions matter.

[Matched comparisons](pairs.csv) annualize the ratio of physical FLOP using the score dates. The residual per year equals exp[(score gain / b − ln(F₂/F₁)) / elapsed years]. The 8.44× GPT estimate at b = 5 ranges from 4.86× to 19.31× just by changing b from 6 to 4. Score gains include post-training, inference-time computation, evaluation changes and noise. They do not isolate the causal effect of software. The [Anthropic working paper](https://www.anthropic.com/research/working-papers/2026-04/recursive-self-improvement-and-the-pace-of-ai-progress.pdf#page=13) models the feedback of AI on research, including compute for agents and experiments. Its paths cannot identify the hardware assigned to one training job.

## Rebuilding the files

Run `python -B -X utf8 build.py` in this directory with Python 3.10+ and WeasyPrint installed. [build.py](build.py) reads the saved model inputs and the sibling AECI files, checks the crossings and energy identities and fills [brief.in](brief.in) to make the offline report and PDF. It also rebuilds the forecast summary, the SVG charts and the separate sensitivity tables. The [empirical section](evidence/README.md) uses frozen Epoch files and [trend.py](evidence/trend.py). The prose and benchmark examples refer to the December 2026 snapshot. The calculator changes only its results panel.
