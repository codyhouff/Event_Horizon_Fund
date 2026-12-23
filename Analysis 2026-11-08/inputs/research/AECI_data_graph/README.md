# AECI through 2030

## Which forecast to use · 23 December 2026

**The pooled median reaches 250 in December 2027 and 300 in June 2028.** The rising and constant cases reach 300 about 13 months apart. Continuing the 2026 pace takes until June 2030. The timeline runs through December 2030. The two fastest paths pass the chart’s reporting limit of 650 before then.

[Open the dashboard](AECI_2030.html) · [Full research review and tests](AECI_forecast_review.md) · [Download the comparison chart](AECI_outlook.png) · [All quarterly values](AECI_quarterly.csv) · [All threshold dates](AECI_crossings.csv) · [Review of all 14 labels](AECI_threshold_review.md)

![Four AECI paths through December 2030 with dashed extrapolations above 300 and shaded case ranges up to 300.](AECI_outlook.png)

| Path | Dec 2027 | At 250 | At 300 | Use |
| --- | ---: | --- | --- | --- |
| Rising elasticity | 287.4 | Oct 2027 | Jan 2028 | Faster scenario if AI can take over more research tasks |
| **Pooled median** | **250.9** | **Dec 2027** | **Jun 2028** | Working line across all 216 reconstructed cases |
| Constant elasticity | 236.2 | Apr 2028 | Feb 2029 | Slower scenario with a stable research contribution from compute |
| Steady 2026 pace | 221.5 | Nov 2028 | Jun 2030 | Continuation after the fitted 2025 change in slope |

**How to read the chart.** Blue and orange trace the [published family medians](https://www.anthropic.com/research/working-papers/2026-04/recursive-self-improvement-and-the-pace-of-ai-progress.pdf#page=5). The green path uses the median time to each score across [216 reconstructed cases](AECI_reconstructed_cases.csv). Gray continues the fitted 2026 pace. Each solid line ends at 300. The dashed curves continue the same fitted cases above 300. These extrapolations go beyond the source figure. The [year-end table](#year-end-forecasts) shows the assumptions and results.

**How much confidence to place in the dates.** The two families are conditional scenarios. The pooled median is consistent with [the authors’ June 2028 result](https://www.anthropic.com/research/working-papers/2026-04/recursive-self-improvement-and-the-pace-of-ai-progress.pdf#page=30). Only six [historical tests](AECI_backtest.csv) reached the 90-day minimum and three reached 180 days. Anthropic has already [delayed a pretraining run](https://www.anthropic.com/news/risk-report-updates) and [tested a 14-day wait](https://www.anthropic.com/news/piloting-a-speed-limit). Their effect on the crossing date is unknown. The paper’s case shares are not measured probabilities.

## Model history and four forecasts through 2030

Open [AECI_2030.html](AECI_2030.html) in a browser. It works offline. Choose **100–450** to zoom in on the thresholds, **Tall chart** to see the paths up to 650 with more model labels, or **History** to see all 21 labeled models. The longer views label selected models to leave space for forecasts. Toggle **Model names** to hide the labels. Hover over or tap a name for its date and score. Select a reference label to edit its score. Changes last until reset or reload. Save a PNG or CSV to keep a snapshot.

[All 21 labeled models](AECI_history.png) · [Full chart](AECI_2030.png) · [100–450 detail](AECI_100-450_four_forecasts.png) · [Tall chart](AECI_2030_detail.png) · [History](AECI_history.csv) · [Quarterly scenarios](AECI_quarterly.csv) · [Threshold crossings](AECI_crossings.csv)

[Technology benchmarks by AECI](AECI_technology_benchmarks.html) · [Download the 58 research tests](AECI_technology_benchmarks.csv). This separate comparison uses no forecast dates. Its 50 scores are subjective estimates of the difficulty of leading a research program. Eight questions remain unscored. The bands move each judgment one level up and down to show how sensitive it is to the choice of level.

### 100–450 detail · Four forecasts through 2030

[![Four AECI forecasts over 14 thresholds. Rising elasticity crosses 450 in March 2028 and the pooled median in May 2029.](AECI_100-450_curves.png)](AECI_100-450_four_forecasts.png)

The arrows mark the extrapolated dates at 450. [View up to 650 AECI](AECI_2030_detail.png) · [Open the high-resolution detail chart](AECI_100-450_four_forecasts.png)

## What each horizontal line means

**Does 250 mean ASI?** We have no validated score for ASI. The line at 250 falls in October 2027 for rising elasticity, December 2027 for the pooled median, April 2028 for constant elasticity and November 2028 at the steady 2026 pace. Choosing 225 or 275 instead moves the pooled crossing from August 2027 to April 2028. These are dates for scores. The labels below are the dashboard's current assumptions.

**[Review of all 14 lines · 23 December 2026](AECI_threshold_review.md)** recommends keeping 300 as Anthropic's research target, using measured models for reference and separating the human and workload comparisons. [Anthropic reports](https://assets.claude.com/5138206ba4bff1f425c849a6198b806a4d962ad5.pdf#page=42) that its tests distinguish models best near 150 AECI, with about a quarter of that sensitivity near Model 7. To track progress toward ASI, follow [how often autonomous systems outperform elite teams on unfamiliar work](AECI_threshold_review.md#what-i-would-track-alongside-the-chart).

Dates indicate the first observed month or an approximate crossing month on the continuous forecast. **Every date above 300 uses an extrapolation.** The examples describe what we mean by each label. AECI alone cannot establish those abilities or predict when they will appear.

**[How powerful is 190–220 AECI?](AECI_190-220_Singularity_Index.md)** The [Singularity Index](https://singularityindex.xyz/#news/si-to-2030) uses a different scale. Its 190 coding line is a fitted 50% score on one difficult benchmark. [Opus 5.6, near 183 on Anthropic's newer chart](https://assets.claude.com/7996e9381a207d0a7254bfc3aa6d8a39cb4f5fa9.pdf#page=220), already matched or exceeded the human reference on [52.92% of Remote Labor Index projects](https://labs.scale.com/leaderboard/rli). That makes the 195 prototype example below a modest illustration. The review checks all 15 labels in the image, compares [23 models and two additional releases or previews](AECI_SI_models_2026-12-23.csv), and tests [how much the benchmark estimates vary](AECI_SI_benchmarks_2026-12-23.csv).

**What “accessible” means here.** One AI agent leads a research team with funding, equipment and access to experiments. The question is whether it could **solve the underlying scientific and engineering problems** and have independent teams verify the solution. Clinical trials, manufacturing and deployment can take longer.

The last column gives examples from the [technology benchmarks](AECI_technology_benchmarks.html). **Bold numbers** are the estimated AECI for each example. At 270.7, for instance, a net-electric fusion pilot (250) falls within the estimate, while competitive fusion power (275) is still above it. These estimates are speculative and assume a physically feasible solution exists.

| Horizontal line | AECI | Rising | Pooled | Constant | 2026 pace | What the comparison looks like | Technologies potentially accessible by this AECI |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| Average human | 120 | Feb 2024 | Feb 2024 | Feb 2024 | Feb 2024 | Handle familiar everyday tasks. Read two phone plans, calculate the monthly bills and explain which plan is cheaper. | No scored technology yet. An example of research support is comparing specifications for solar panels. |
| Human expert | 170 | Jul 2026 | Jul 2026 | Jul 2026 | Jul 2026 | Solve difficult problems in one specialty. A senior engineer could trace an intermittent outage, fix its cause and design a test that catches it next time. | No scored technology yet. An expert could diagnose a fault in a prototype and design a test to catch it. |
| AGI | 195 | Jan 2027 | Jan 2027 | Feb 2027 | Mar 2027 | Match a typical skilled adult across many kinds of work. Learn an unfamiliar tool, analyze customer complaints, build a prototype and explain the costs. | **195** · Real-time translation across many languages, AI-generated feature films and autonomous labs that replicate experiments. |
| Average tech company (US) | 211.3 | May 2027 | May 2027 | Jun 2027 | Sep 2027 | **32 person-weeks.** Picture a small software company spending one week building, testing and releasing a feature. | **195** · A brain–computer interface that restores reliable communication at home for people with severe paralysis. |
| Strong AGI | 220 | Jun 2027 | Jul 2027 | Sep 2027 | Dec 2027 | Perform near the top 10% of skilled adults across many fields. Find subtle errors in a product design, a statistical study and a budget, then repair each one. | **220** · AI scientists that produce reproducible discoveries, personalized cancer therapies, improved hair regrowth treatments and autonomous construction. |
| ASI | 250 | Oct 2027 | Dec 2027 | Apr 2028 | Nov 2028 | Consistently surpass leading specialists across fields. For example, invent a faster algorithm and a better chip design, then demonstrate both gains in independent tests. | **250** · A fusion pilot that exports net electricity, robots that handle unfamiliar homes, autonomous factories and regrowth of adult teeth. |
| Top tech company | 270.7 | Dec 2027 | Mar 2028 | Aug 2028 | Jul 2029 | **121,000 person-weeks.** Imagine one week of Microsoft’s U.S. workforce spread across cloud infrastructure, software releases, support and other operations. | **250** · Artificial photosynthesis, high-bandwidth brain–computer interfaces, orbital solar power stations and permanent lunar outposts. |
| All U.S. tech companies | 297.9 | Jan 2028 | Jun 2028 | Feb 2029 | May 2030 | **5.2 million person-weeks.** Picture a week of work across the U.S. tech industry, from maintaining networks to designing chips and shipping applications. | **275** · Cost-competitive fusion power, lasting reversal of pattern baldness, replacement kidneys on demand, slower aging and durable remission in one advanced cancer. |
| Extreme ASI | 300 | Jan 2028 | Jun 2028 | Feb 2029 | Jun 2030 | A speculative step beyond ASI. Imagine developing a new computing architecture, inventing the tools to build it and producing evidence that independent teams can verify even if they could not devise it themselves. | **300** · Cures for several hard-to-treat advanced cancers, molecular manufacturing and autonomous factories in space. |
| Entire U.S. workforce | 323 | Feb 2028 | Sep 2028 | Jul 2029 | Not by 2030 | **163.5 million person-weeks.** Picture one week of work across all U.S. industries, including teaching, building homes, delivering goods and developing software. | **300** · Large rotating space habitats and robotic probes that reach 10% of light speed. |
| Entire global workforce | 345 | Feb 2028 | Oct 2028 | Nov 2029 | Not by 2030 | **About 3.6 billion person-weeks.** Imagine the combined work of everyone employed worldwide for one week, including farming, manufacturing and services. | **325** · Human age reversal, full artificial gestation, fully immersive virtual reality, self-replicating space factories and probes that reach 20% of light speed. |
| Civilization-scale intelligence | 375 | Mar 2028 | Dec 2028 | Apr 2030 | Not by 2030 | Imagine designing a new electricity system for several continents, coordinating generation, storage and transmission while accounting for materials and local constraints. | **350** · An early Dyson swarm and regional terraforming on Mars. **375** · A swarm capturing 1% or more of the Sun’s output, crewed interstellar flight and extraction of material from stars. |
| Post-human intelligence | 400 | Mar 2028 | Feb 2029 | Sep 2030 | Not by 2030 | Imagine discovering a physical principle that experts had missed and designing experiments that let independent labs test it. | **400** · A stellar engine that changes a star’s trajectory and a Matrioshka brain that uses sunlight and waste heat for computation. |
| Beyond human comprehension | 450 | Mar 2028 | May 2029 | Not by 2030 | Not by 2030 | Imagine a system whose scientific predictions repeatedly pass independent tests while its underlying theory remains too complex for people to follow. | No additional technology has a score above 400. Warp drives, traversable wormholes and faster-than-light travel remain unscored. |

The rising extension crosses 450 in March 2028 and the pooled extension in May 2029. **Not by 2030** means the curve stays below that threshold through December 2030.

### How much weight to give the labels

**Human comparisons.** [Claude 3 Opus at 124.2 and Opus 5 at 170.7](AECI_history.csv) were the first Claude observations above 120 and 170. The [separate ECI-H study](https://github.com/GPAI-Lab/Multiaxis_ECI/blob/a923a1162b329ead3dbafc713c8e019c98af38b8/5_outputs/data20261215/canonical_humanmerge/human_groups_eci.csv) estimates 94.2 for its average-human group, 119.3 for skilled generalists and 151.3 for domain experts. The first rests on just three benchmark results. See [the human evidence](AECI_threshold_review.md#what-the-human-evidence-supports) and [30 model comparisons](AECI_model_comparison.csv) for why these values cannot be copied directly onto the AECI chart.

**AI milestones.** AGI means artificial general intelligence. ASI means artificial superintelligence. The examples borrow the breadth and skilled-adult comparisons in [DeepMind’s Levels of AGI, Table 1](https://arxiv.org/pdf/2311.02462#page=5). This project chose the scores and the labels “Strong AGI” and “Extreme ASI.” [Anthropic studies 300 as a research milestone](https://www.anthropic.com/research/working-papers/2026-04/recursive-self-improvement-and-the-pace-of-ai-progress.pdf#page=6) and describes its meaning as highly uncertain. The names at **375, 400 and 450** are speculative examples chosen for this chart. Anthropic’s shaded ranges end at 300.

**Company and workforce comparisons.** Each line counts one week of work per person. The 32-person company has five doublings of one person-week, giving **186.3 + 5 × 5 = 211.3 AECI**. This arithmetic treats the workload as a single software task. It ignores parallel work, nontechnical roles, judgment and coordination. The line cannot tell us whether an AI could run a company or replace its staff. Using Census figures for both the average and the total shifts the industry illustration from 297.9 to 300.7. [See the sensitivity tests](AECI_threshold_review.md#company-arithmetic-and-sensitivity).

- **Average tech company (US)** uses the [Census Bureau’s high-tech industries series](https://www.census.gov/data/experimental-data-products/bds-high-tech.html). The [2023 economy-wide file](https://www2.census.gov/ces/bds/experimental/bds2023_ht.csv) reports 7,769,229 jobs across 243,414 firms in the High Tech row. The arithmetic mean is 31.92, rounded to 32 jobs per firm. Census classifies industries by their share of STEM jobs. Large employers can pull the mean above the median.
- **Top tech company** uses [Microsoft’s U.S. full-time headcount in June 2026](https://www.microsoft.com/investor/reports/ar26/index.html) as an example of a large firm.
- **All U.S. tech companies** uses [CompTIA’s February 2026 estimate](https://www.prnewswire.com/news-releases/modest-job-growth-signs-of-future-hiring-intent-highlight-latest-tech-employment-data-comptia-analysis-reveals-302706904.html), rounded to 5.2 million jobs. CompTIA and Census use different industry definitions and dates, so multiplying the Census average by its firm count will give a different total.
- **Entire U.S. workforce** uses the [Bureau of Labor Statistics 2025 employment average](https://www.bls.gov/opub/ted/2026/serving-up-employment-data-on-pi-day.htm) of 163,493,000 people. The survey covers 11 months and excludes October. One week gives 322.7 points, rounded to **323**.
- **Entire global workforce** uses about 3.6 billion employed people, estimated from the [ILO’s 2026 projections](https://www.ilo.org/sites/default/files/2026-01/9789220430569_WOW-Trends_2026.pdf) of 3.8 billion people in the labor force and 186 million unemployed. One week gives approximately **345** points. The global total includes the U.S. workforce.

The dashboard uses `186.3 + 5 × log₂(people × weeks per person)`. Company scores round to one decimal. The two workforce scores round to whole points. [The working paper, pp. 5–6](https://www.anthropic.com/research/working-papers/2026-04/recursive-self-improvement-and-the-pace-of-ai-progress.pdf#page=6) describes a historical doubling of software task duration per five points at 50% success. [METR explains the limits of this measure](https://metr.org/time-horizons/). Assigning one person-week to 186.3 and adding up employees’ time are project assumptions. Editing a workload score overrides the formula until you edit that headcount or select **Recalculate all five**.

## Anthropic’s forecast ranges

[Side-by-side chart](AECI_anthropic_ranges.png) · [Quarterly ranges](AECI_anthropic_ranges.csv) · [Source figure, page 5](https://www.anthropic.com/research/working-papers/2026-04/recursive-self-improvement-and-the-pace-of-ai-progress.pdf#page=5)

Use the four color-coded checkboxes to show or hide individual forecasts. The separate **Anthropic ranges** controls toggle the shading for rising and constant elasticity. Hover or tap a date to see a quarter’s scores. An asterisk marks extrapolated values. **Compare side by side** opens the source panels, including three examples of uneven progress. Hover over any forecast to align the quarter across the panels.

![Anthropic case ranges and uneven progress examples](AECI_anthropic_ranges.png)

| Compute elasticity | Median date at 300 | Share reaching 300 by end of 2028 |
| --- | --- | ---: |
| Constant, orange | February 2029 | 44% of 108 cases |
| Rising, blue | January 2028 | 94% of 108 cases |
| Uneven progress, green | Three individual paths | 1 of 3 examples |

In [Jones et al., Figure 2 and accompanying text](https://www.anthropic.com/research/working-papers/2026-04/recursive-self-improvement-and-the-pace-of-ai-progress.pdf#page=5), the authors model progress without deliberate pacing. The dark band spans the middle half of the cases at each date, and the light band spans the full range. The percentages describe the chosen cases. They cannot be interpreted as estimated probabilities. The original source panels end at 300. The two extended charts use dashed lines above that score.

The values come from the plotted paths in the December 10 paper. The [extracted coordinates](data/anthropic_figure2.json) retain the paper’s own historical dots and projected 2025 and 2026 pace lines for the comparison panels. Each curve ends where it intersects the chart’s upper boundary at 300. The CSV gives approximate quarter-end scores interpolated from these paths and rounded to one decimal. `300+` means a boundary or example had already reached the chart ceiling, so the figure no longer gives its score. Changes to the dashboard forecasts do not move these ranges.

## What the data show

The 18 December 2026 snapshot uses [Anthropic’s Figure 2](https://www.anthropic.com/research/measuring-capabilities-pacing-frontier#loss-and-eci-trends-over-time) from 4 December. [The embedded data](data/figure2.csv) preserve decimal years, displayed months and scores for 21 Anthropic models and 13 optional OpenAI comparisons. The series codes are `ant` for top released, `oth` for other released, `int` for internal and `oai` for OpenAI. Anthropic used different evaluation settings for the two labs.

The Anthropic series runs from Claude 2 at 117.0 in July 2023 to an internal model at 186.3 in November 2026. The highest released model in this snapshot is Fable 5.2 at 179.4. Dates use internal availability except for Claude 2. Fable 5.1 uses an early version. The red curve uses the hyperbolic fit from the reference chart. The markers show actual scores. Filled blue circles identify new highs among the observations and orange diamonds mark internal models. Hollow blue circles denote released models below a prior high. For tied dates, scores are processed from low to high without implying a within-day sequence.

## Year-end forecasts

![Full chart with model history and four forecasts through December 2030](AECI_2030.png)

| Forecast | Dec 2027 | Dec 2028 | Dec 2029 | Dec 2030 |
| --- | ---: | ---: | ---: | ---: |
| Rising elasticity | 287.4 | 650+ | 650+ | 650+ |
| **Pooled median** | **250.9** | **375.4** | **650+** | **650+** |
| Constant elasticity | 236.2 | 291.9 | 354.1 | 420.1 |
| Steady 2026 pace | 221.5 | 253.7 | 286.0 | 318.3 |

**Above 300**, the dashed curves continue the 216 reconstructed cases. For each score we calculate the median time to reach it in each family and across all cases. Each curve keeps the slope it had at 300. The steady 2026 pace stays at about 32.3 points per year. The shaded ranges end at the source figure’s limit of 300. [See the reconstruction method](AECI_forecast_review.md#replication-notes).

**650+** records that the curve already crossed the chart’s limit. Rising elasticity reaches it in March 2028 and the pooled median in October 2029. Some simulated trajectories grow without bound in finite time. Reporting a precise later score would overstate what these extrapolations can tell us. The extreme steepness of the blue line is a property of the model.

The dashboard’s **Year-end scenarios** table defaults to **Auto**. Enter a fixed annual gain for a manual straight-line comparison after 300. Clear the field to restore the fitted trajectory. The weight slider only affects its own estimate of the date at 300.

The historical fit `57.8 + 379 / (2029.825 − year)` stops at the last observation. Only the four forecast paths continue. The [quarterly](AECI_quarterly.csv) and [crossing](AECI_crossings.csv) files on disk keep three archived columns after `Legacy_training_report_only` for older 100 GW reports that read [the original estimates](data/seed.csv). The dashboard and its CSV downloads use only the four current paths.

## Rebuilding

For the separate technology comparison, edit [the benchmark inputs](data/technology_benchmarks.tsv) and run `node src/technology.mjs` to regenerate the HTML and CSV. Use `NA` for questions with no defensible score.

The fitted inputs are included. To repeat the research calculations, use Python 3.10+ with NumPy and run `python -B src/forecast_review.py` first. It refits the cases, runs the rolling tests and sample checks, and regenerates [the outlook data](data/forecast_review.json), [case table](AECI_reconstructed_cases.csv), [historical tests](AECI_backtest.csv) and [sample sensitivity](AECI_sample_checks.csv).

Then run these commands from this folder with Node.js 18 or later. The dashboard build requires no npm packages.

```powershell
node build.mjs
node src/render.mjs
```

The first command validates the snapshot, then rebuilds the single-file dashboard and four CSVs. The second runs browser interaction checks and exports six 2,900-pixel-wide PNGs plus a smaller detail image for this README using Chrome or Edge with an isolated temporary profile. Set `CHROME` to the browser executable if it is installed elsewhere.

The extracted data are included. To reproduce the extraction separately with Python 3.10 or later, run `python src/extract_ranges.py path/to/paper.pdf` on the linked December 10 PDF. The script checks the file digest before reading the vector graphics in object 95, maps the panel axes to decimal years and AECI, and simplifies the boundaries with a 0.01-point vertical tolerance before rounding coordinates. Rebuild after re-extracting.

For a later update, keep the historical source vintage explicit. The model and reference defaults live in `src/analysis.mjs`, chart rendering in `src/chart.mjs`, and interface in `src/dashboard.html` and `src/controls.js`. If the input vintage changes, review the fixed dates, summary labels, forecast anchors, workload basis and snapshot checks in the scripts before rebuilding.
