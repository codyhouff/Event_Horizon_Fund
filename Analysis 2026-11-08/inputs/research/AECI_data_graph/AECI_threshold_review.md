# What can an AECI score tell us about ASI?

**23 December 2026** · [Chart and forecasts](README.md) · [All 14 current lines](AECI_crossings.csv) · [30 model comparisons](AECI_model_comparison.csv)

**Keep AECI to track the pace of model improvement. Judge superintelligence by what systems accomplish on unfamiliar projects against the best human teams.** I found no validated AECI cutoff for any of the 14 labels. The strongest case for keeping a number is **300**, because Anthropic explicitly models the time to that score. Its interpretation as “Extreme ASI” is this project's assumption.

I would put observed models and the 300 research target on the main chart. The human estimates deserve a separate key, the workforce comparisons belong in person-weeks, and the speculative thresholds can stay available as optional scenarios. This review leaves the plotted settings and forecast curves unchanged.

[Human evidence](#what-the-human-evidence-supports) · [Tracking ASI](#is-aeci-the-best-way-to-track-asi) · [Date sensitivity](#agi-and-asi) · [Workload arithmetic](#company-arithmetic-and-sensitivity)

## Decisions for all 14 lines

| Current line | AECI | Recommendation | Evidence that would make the label useful |
| --- | ---: | --- | --- |
| Average human | 120 | Replace with **GPT-4 · 120.2** as a model reference. Show average human ≈94 on a separate ECI-H scale. | Representative adults and the AI take the same fresh everyday tests, with matched time, tools and context. |
| Human expert | 170 | Replace with **Fable 5 · 169.9** or **Opus 5 · 170.7**. The pooled expert estimate is ≈151 ECI-H. | Compare to practicing specialists in each field separately, including unfamiliar cases and the cost of errors. |
| AGI | 195 | Optional scenario. No measured cutoff. | Match the median skilled adult across a broad, predeclared set of domains, including learning new tasks. |
| Average tech company (US) | 211.3 | Move to **32 person-weeks**. This uses the mean job count per employer. | Deliver a small firm's projects to an agreed standard, including maintenance and support. |
| Strong AGI | 220 | Optional stricter scenario. | Reach the 90th percentile of skilled adults across those domains, with minimal intervention. |
| ASI | 250 | Keep only as a sensitivity test. Remove the implied arrival date. | Reliably outperform elite specialists across fields. Test the stronger claim of beating coordinated teams separately. |
| Top tech company | 270.7 | Rename **Microsoft U.S. · 121,000 person-weeks**. | Compare output of a specified division with the same budget, dependencies and deadline. |
| All U.S. tech companies | 297.9 | Show **5.2 million person-weeks** with the industry definition. | Measure quality-adjusted output across representative firms and occupations. |
| Extreme ASI | 300 | **Keep 300. Rename it Anthropic research target.** | Stronger evidence would include independently replicated advances beyond what leading research teams can produce. |
| Entire U.S. workforce | 323 | Move to **163.5 million person-weeks**. | Track employment-weighted task coverage, including physical work and supervision. |
| Entire global workforce | 345 | Move to **about 3.6 billion person-weeks**. | Check performance across languages, regions, tools and local working conditions. |
| Civilization-scale intelligence | 375 | Hide by default. This combines planning with execution at scale. | Test a complex multi-region plan against independent engineering, resource and resilience checks. |
| Post-human intelligence | 400 | Hide by default. The name overlaps ASI. | Predefine the frontier humans cannot reach, then verify a novel result independently. |
| Beyond human comprehension | 450 | Retire as a quantitative claim. Keep as a thought experiment. | Test prediction accuracy and the ability of independent teams to reconstruct an explanation separately. Opacity alone tells us little about ability. |

The last column proposes tests. Passing one example would provide evidence for that ability only. The [technology examples](AECI_technology_benchmarks.html) are also judgments. A score alone cannot establish that an intervention works, a design can be built, or an application is physically possible.

## What the human evidence supports

[Anthropic's AECI](https://www.anthropic.com/research/measuring-capabilities-pacing-frontier#loss-and-eci-trends-over-time) is a fitted index of model performance across benchmarks. Scores depend on which tests, model settings and tools enter the fit. There is no built-in IQ, percentile, job or headcount interpretation. The [public Epoch index](https://epoch.ai/eci), Anthropic's internal version and GPAI Policy Lab's human comparison use different data and settings.

The closest numerical evidence I found is [GPAI Policy Lab's December 15 ECI-H fit](https://github.com/GPAI-Lab/Multiaxis_ECI/blob/a923a1162b329ead3dbafc713c8e019c98af38b8/5_outputs/data20261215/canonical_humanmerge/human_groups_eci.csv). It places human benchmark results and model results on a common scale within that study. **The values in this table are ECI-H.** The three columns by month show how the estimates changed across fits.

| Group | [Oct 19](https://github.com/GPAI-Lab/Multiaxis_ECI/blob/a923a1162b329ead3dbafc713c8e019c98af38b8/5_outputs/data20261019/canonical_humanmerge/human_groups_eci.csv) | [Nov 18](https://github.com/GPAI-Lab/Multiaxis_ECI/blob/a923a1162b329ead3dbafc713c8e019c98af38b8/5_outputs/data20261118/canonical_humanmerge/human_groups_eci.csv) | Dec 15 | Dec central 80% interval | Dec benchmark results |
| --- | ---: | ---: | ---: | ---: | ---: |
| Average Human | 84.1 | 95.1 | 94.2 | 87.8–99.6 | 3 |
| Skilled Generalist | 115.0 | 119.0 | 119.3 | 116.0–122.2 | 7 |
| Domain Expert | 152.5 | 151.0 | 151.3 | 149.2–153.7 | 18 |
| Committee of Domain Experts | 155.4 | 153.2 | 153.7 | 151.3–156.6 | 3 |
| Top Performer | 245.7 | 217.6 | 208.7 | 195.9–227.1 | 2 |

These intervals describe uncertainty within the fitted model. They exclude uncertainty about transferring scores to AECI or representing the population. Each result can summarize many participants. The [fit settings](https://github.com/GPAI-Lab/Multiaxis_ECI/blob/a923a1162b329ead3dbafc713c8e019c98af38b8/3_fit/fit.py) and [statistics code](https://github.com/GPAI-Lab/Multiaxis_ECI/blob/a923a1162b329ead3dbafc713c8e019c98af38b8/2_model/multiaxis_eci/analysis/stats.py) specify medians and central 80% intervals despite legacy CSV column names.

- **Average human.** Matching the [human inputs](https://github.com/GPAI-Lab/Multiaxis_ECI/blob/a923a1162b329ead3dbafc713c8e019c98af38b8/0_input/human_baselines.csv) to the [benchmarks in the fit](https://github.com/GPAI-Lab/Multiaxis_ECI/blob/a923a1162b329ead3dbafc713c8e019c98af38b8/5_outputs/data20261215/canonical_humanmerge/benchmark_difficulty.csv) leaves MMLU, TriviaQA and EBR-bench. These cover exam questions, factual recall and learning to play [a complex board game](https://epoch.ai/benchmarks/ebr-bench). The game baseline averages 13 people with mixed experience. None samples the full range of everyday work. The same group moved about 11 points between fits. That instability alone would make a precise average-human line misleading.
- **Skilled generalist.** Five of the seven results come from GPQA or its subject subsets. On the ECI-H scale, 120 is close to the skilled-generalist fit. The mix is too narrow to claim broad human equivalence.
- **Domain expert.** The 18 results combine different people in their specialties. The score is relatively stable across fits. It reflects a selection of tests, including several related science questions. [OpenAI reported](https://openai.com/index/introducing-gpt-5-2/) that GPT-5.2 Thinking won or tied 70.9% of comparisons against professionals on scoped tasks across 44 occupations. Our [GPT-5.2 point](data/figure2.csv) is 156.4 AECI under a separate evaluation. Expert-quality performance on some tasks can appear well before 170. [GDPval's design](https://openai.com/index/gdpval/) leaves out substantial parts of a job.
- **Expert committee and top performer.** Three results for committees and just two for top performers (EBR-bench and SpireClimb) leave little basis for generalizing. Both top-performer results come from games, [Earthborne Rangers](https://epoch.ai/benchmarks/ebr-bench) and [Slay the Spire](https://epoch.ai/publications/ai-systems-are-improving-rapidly-at-slay-the-spire-and-its-sequel). The estimate moved from 246 to 209 across two months of fits. It offers no calibration for AGI at 195 or Strong AGI at 220.

### Do the two model scales line up?

I matched [30 releases by model name](AECI_model_comparison.csv) between [Figure 2](data/figure2.csv) and the [ECI-H model file](https://github.com/GPAI-Lab/Multiaxis_ECI/blob/a923a1162b329ead3dbafc713c8e019c98af38b8/5_outputs/data20261215/canonical_humanmerge/all_models_eci.csv). The CSV records each specific snapshot or effort setting. I omitted the three unidentified internal models and the ambiguous 3.6 Sonnet label. Claude 3.5 Sonnet and GPT-5 high [set the ECI-H scale](https://github.com/GPAI-Lab/Multiaxis_ECI/blob/a923a1162b329ead3dbafc713c8e019c98af38b8/2_model/multiaxis_eci/config.py), so I excluded them from the comparison statistics. My main check also requires at least ten ECI-H benchmark results per release to limit the influence of sparse measurements.

| Comparison | Pairs | Median absolute gap | Largest absolute gap |
| --- | ---: | ---: | ---: |
| Main check | 20 | 1.85 | 3.83 |
| Of these, below 150 AECI | 9 | 1.25 | 1.92 |
| Of these, above 150 AECI | 11 | 2.75 | 3.83 |
| Include sparse releases, still exclude scale anchors | 28 | 1.78 | 5.57 |

**Interpretation.** The scales give broadly similar numbers for these models. The gaps run in both directions. Even the same Opus 5 release scores 164.7 at high effort and 167.9 at max effort in ECI-H, with different benchmark coverage. Anthropic used internal settings for Claude and public settings for OpenAI. These are approximate matches and the indexes share inputs. A small model gap cannot establish how a person would score.

The main check spans **120.2–179.4 AECI**. The average-human estimate falls below the entire comparison. Moving the chart's 120 line to 94 would also put it below the first recorded Claude (117) and outside the 100–450 detail view. For the expert line, moving 170 to 150 would shift the [first observed Claude crossing](AECI_history.csv) from July 2026 to November 2025. That eight-month difference comes entirely from the chosen label.

## Is AECI the best way to track ASI?

**For tracking Anthropic's frontier over time, AECI is a useful starting point. For deciding how close we are to ASI, I would put direct comparisons with elite human teams first.** AECI combines many tests, includes internal models absent from public leaderboards, and connects directly to the published forecast. The following evidence limits what we can infer.

1. **The index loses sensitivity near the frontier.** [Anthropic's December risk update, §6.2.4](https://assets.claude.com/5138206ba4bff1f425c849a6198b806a4d962ad5.pdf#page=42) describes 500 versions of 206 benchmarks. Most have clear objectives. The aggregate distinguishes models best near **150 AECI**. Near the report's Model 7, sensitivity falls to about **one quarter** of its peak. Only four displayed benchmarks have estimated midpoint difficulty above that model. This measures how much expected test performance changes with capability. It does not mean the model is 75% less capable, or that scores over 150 are invalid. Harder tests and overlap with the old suite will matter for future comparisons.
2. **High scores can hide weaker learning or judgment.** Fable 5.2 scores 179.4 in our chart. On [Epoch's game-learning test](https://epoch.ai/data-insights/ebr-bench-learning-from-practice), its gain from practice was about half the human median. Models started higher and so had less room to improve. [METR's November evaluation](https://metr.org/blog/2026-11-20-q4-2026-capability-update/) likewise found strong coding and optimization performance alongside weaker judgment when feedback was sparse. Its public-model index showed no clear overall acceleration in the sample tested. The public sample, tasks and dates differ from Anthropic's, so I would track both trends.
3. **Execution and choosing the right work can diverge.** In [Anthropic's December 21 study](https://www.anthropic.com/research/ai-changing-ai-research), 78% of analysis tasks and 74% of building tasks reached at least the level where humans managed and AI did most of the execution in October. Only **14% of decision tasks** did. None of the 542 workstreams in its automation index routinely ran fully autonomously. These are internal estimates from recorded work, partly rated by AI. Permissions, access and company policies also affect them. [OpenAI's November report](https://openai.com/index/research-acceleration-jagged-frontier/) found similarly uneven performance within research, with 79% autonomous success monitoring runs, 35% launching them and 25% on inference and serving code. The labs use different denominators.

### What I would track alongside the chart

My first choice for a new measure is **the fraction of fresh, substantial projects on which an autonomous system beats an elite human team under the same deadline and budget**. I found no public series that covers this well across all the relevant fields. Until one exists, use the measures below side by side.

| Question | Measure to follow | How to read it |
| --- | --- | --- |
| Are many capabilities improving? | AECI plus [Epoch ECI](https://epoch.ai/eci) and [METR's MCI](https://metr.org/blog/2026-11-20-q4-2026-capability-update/) | Compare trends in each index separately. Record the evaluation date, test changes, public versus internal models and effort settings. |
| Can it learn unfamiliar tasks? | [EBR-bench gains from practice](https://epoch.ai/benchmarks/ebr-bench) and [ARC-AGI-3 human comparisons](https://arcprize.org/blog/arc-agi-3-human-dataset) | Separate starting ability, final score and learning from experience. Watch for prior exposure to the test. |
| Can it finish difficult work reliably? | [METR 50% and 80% time horizons](https://metr.org/time-horizons/) with uncertainty and test version | Emphasize 80% for reliability. The units are human expert time on comparable tasks. Track actual AI elapsed time separately. |
| Can it deliver professional work? | [GDPval](https://openai.com/index/gdpval/) and fresh blind comparisons by occupation | Publish wins, ties and failures separately. Include revisions, severe errors, human review time and total cost per accepted result. |
| Can it direct research? | [Anthropic's automation breakdown](https://www.anthropic.com/research/ai-changing-ai-research) and [OpenAI's task results](https://openai.com/index/research-acceleration-jagged-frontier/) | Follow independent choice of goals, experiment design, recovery from failures and decisions about what ships. Distinguish lack of permission from inability. |
| Can it expand knowledge? | [FrontierMath Open Problems](https://epoch.ai/frontiermath/open-problems/about/overview) plus independently replicated experimental results | Count meaningful, novel outcomes per serious attempt, including unsuccessful projects. Record human contributions. |

**Proposed test for the stronger ASI claim.** Every quarter, set aside unpublished projects across mathematics, software, engineering, experimental science and open-ended planning. Include tasks that require weeks of expert effort and decisions before the outcome is known. Give comparable access to data, equipment and tools. Fix budgets for labor, compute and retries in advance. Score one agent and a team of agents separately against both unaided experts and the best AI-assisted human teams.

Use independent judges blinded to authorship and require external verification of discoveries. Count timeouts, unscheduled human rescues and failed replications in the denominator. Give each domain equal weight, publish its sample size, win rate, ties, severe failures and uncertainty, and show the weakest domain alongside the average. For sustained superiority, I would want the lower bound of a 95% confidence interval on the win rate above 50% in **each** domain, after accounting for multiple comparisons and related projects. Look for this on repeated fresh rounds with no material safety or reliability deficit. This is a proposed standard for the comparison. Even that result would leave untested fields open.

For the fund's question about digital labor, also track **cost per independently accepted result** and **accepted results per megawatt-hour**. A highly capable model can still be uneconomic to deploy. A cheaper system with the same score can change the amount of useful work that a data center delivers.

## AGI and ASI

[DeepMind's Levels of AGI, Table 1](https://arxiv.org/pdf/2311.02462#page=5) separates breadth from performance. Its competent and expert examples use the 50th and 90th percentiles of skilled adults. The terms “AGI” and “Strong AGI” in our chart can borrow those targets as project conventions. Its superhuman category is much more demanding. [From AGI to ASI](https://deepmind.google/research/publications/239142/) also explores comparison with large human organizations. Beating one specialist, beating leading specialists across many fields and outdoing an entire research institution require different evidence.

### How far can the date move without changing the forecast?

I reran the existing [crossing calculation](src/analysis.mjs) at 225 and 275 to bracket the assumed ASI line at 250. The ±25 is an illustration of choosing a label. It has no estimated probability.

| AECI target | Rising | Pooled | Constant | Steady 2026 pace |
| ---: | --- | --- | --- | --- |
| 225 | Jul 2027 | Aug 2027 | Oct 2027 | Feb 2028 |
| **250** | **Oct 2027** | **Dec 2027** | **Apr 2028** | **Nov 2028** |
| 275 | Dec 2027 | Apr 2028 | Sep 2028 | Aug 2029 |
| **300** | **Jan 2028** | **Jun 2028** | **Feb 2029** | **Jun 2030** |

On the pooled curve, changing the definition alone shifts the crossing by **eight months**. At a fixed 250, changing the curve shifts it by **13 months**. Neither range includes a calibrated estimate of when systems will beat human teams. See the [forecast review and backtests](AECI_forecast_review.md) for the uncertainty in the curves themselves.

**Why keep 300?** [Anthropic's working paper, pp. 5–6](https://www.anthropic.com/research/working-papers/2026-04/recursive-self-improvement-and-the-pace-of-ai-progress.pdf#page=6) studies it as a distant score and considers performance beyond leading experts plausible. Its [explanation of 300](https://www.anthropic.com/research/acceleration-in-ai-capabilities) also warns that extrapolating software-task horizons that far loses practical meaning. The [published scenario comparison](https://www.anthropic.com/research/working-papers/2026-04/recursive-self-improvement-and-the-pace-of-ai-progress.pdf#page=30) makes 300 a useful common target. The plotted extensions to 375, 400 and 450 go beyond the published ranges. Neither 300 nor any later score guarantees an ability or technology.

## Company arithmetic and sensitivity

The five displayed workload scores reproduce correctly under the dashboard's formula.

`score = 186.3 + 5 × log₂(people × weeks per person)`

There are three different assumptions here. [Anthropic](https://www.anthropic.com/research/acceleration-in-ai-capabilities) describes a historical relationship of about five points per doubling of the length of a software task at 50% success. The project assigns one person-week to exactly 186.3. It then adds all employees' hours as though they were one task. [METR's definition](https://metr.org/time-horizons/) concerns the human time required to complete a task of comparable difficulty. Summing parallel jobs changes the question.

| Input | One week each | 52 weeks each | What the count covers |
| --- | ---: | ---: | --- |
| 32 | 211.3 | 239.8 | [Census 2023 high tech](https://www.census.gov/data/experimental-data-products/bds-high-tech.html) · [7,769,229 jobs / 243,414 firms](https://www2.census.gov/ces/bds/experimental/bds2023_ht.csv) = 31.92, rounded. Large firms pull up the mean. |
| 1,000 | 236.1 | 264.6 | Earlier hypothetical firm, retained for comparison only. |
| 121,000 | 270.7 | 299.2 | [Microsoft FY2026](https://www.microsoft.com/investor/reports/ar26/index.html) · full-time employees in the U.S. on June 30. |
| 223,000 | 275.1 | 303.6 | Same company worldwide. |
| 5.2 million | 297.9 | 326.4 | [CompTIA, February 2026](https://www.prnewswire.com/news-releases/modest-job-growth-signs-of-future-hiring-intent-highlight-latest-tech-employment-data-comptia-analysis-reveals-302706904.html) · rounded U.S. tech-company employment including nontechnical roles. |
| 7,769,229 | 300.7 | 329.2 | Same Census year and industry definition as the 32-job mean. |
| 163,493,000 | 322.7 | 351.2 | [BLS U.S. 2025 employment](https://www.bls.gov/opub/ted/2026/serving-up-employment-data-on-pi-day.htm) · 11 months, excluding October. Chart rounds to 323. |
| About 3.6 billion | 345.0 | 373.5 | [ILO 2026 projections](https://www.ilo.org/sites/default/files/2026-01/9789220430569_WOW-Trends_2026.pdf) · 3.8 billion people in the labor force less 186 million unemployed, rounded. Includes the U.S. |

Three checks show why the precision is misleading.

- **Scope.** Using the same Census dataset for the average firm and industry total moves the industry line from **297.9 to 300.7**, across the supposed “Extreme ASI” boundary. This changes both the definition and year. It says nothing about a change in intelligence.
- **Time and scaling.** Changing the period to 52 weeks adds **28.5 points** to every score while everyone's abilities stay the same. Changing the assumed slope from five points per doubling to four or six moves the global illustration from **345 to 313 or 377**. Those alternatives are sensitivity tests, with no claim about their likelihood.
- **Parallel work.** Ten times the volume adds 16.6 points in this formula. In [Anthropic's ten-agent tests, §6.2.2](https://assets.claude.com/5138206ba4bff1f425c849a6198b806a4d962ad5.pdf#page=38), teams running Opus 4.6 and later scored roughly **3–7 AECI points** above a single agent. The earlier models showed little consistent benefit. These are different experiments. The team results use only 5–17 benchmarks and sometimes different budgets. Measuring collaboration directly tells us something a workload calculation cannot predict.

For a chip-design example, compare two teams on an unseen design brief. Require verified functionality and measure speed, power, die area, schedule, compute cost and expert intervention. Report design quality separately from the number of independent designs delivered. This directly tests both the value of a better agent and the value of deploying more copies.
