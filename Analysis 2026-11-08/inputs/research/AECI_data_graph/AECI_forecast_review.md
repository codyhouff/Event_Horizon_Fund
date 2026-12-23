# Which AECI forecast should we use?

**Event Horizon Fund · Research review · 23 December 2026**

[Interactive chart](AECI_2030.html) · [Quarterly comparisons](AECI_quarterly.csv) · [Threshold dates](AECI_crossings.csv) · [Data and definitions](README.md)

**The pooled median is the working estimate through 300.** It reaches about 251 AECI by December 2027 and crosses 300 in June 2028 under the paper’s assumptions. The updated chart follows four paths through the end of 2030. Additional fits appear only in the retrospective research below.

![Four forecast paths with separate dashed extensions above 300](AECI_outlook.png)

## Was rising elasticity missing?

The old chart drew both families, but only Combined, Moderate, Linear and an optional image fit fed the old crossing dates. There was no separate rising forecast in that table. The [supplied Combined values](data/seed.csv) turn out to track the full set of cases remarkably closely through 300. They differ from the reconstruction by at most 0.6 points at the first five quarter ends. The sixth is the quarter in which both reach 300. This numerical agreement cannot tell us how the original estimates were made.

The distinction matters by late 2027. The **rising** median is 51.2 points above **constant** then, and 36.5 above **pooled**. Taking the arithmetic average of the two medians gives 261.8, almost 11 points above the pooled estimate. To pool the cases, find when each of the 216 paths crosses a target, then take the middle date across all of them. Repeat for each target. A path traced through those medians need not be one specific simulation.

| Forecast | Jun 2027 | Sep 2027 | Dec 2027 | Reaches 250 | Reaches 300 |
| --- | ---: | ---: | ---: | --- | --- |
| Rising elasticity, Figure 2 | 222.0 | 245.4 | 287.4 | Oct 2027 | Jan 2028 |
| **Pooled, reconstructed** | **216.6** | **232.4** | **250.9** | **Dec 2027** | **Jun 2028** |
| Constant elasticity, Figure 2 | 211.9 | 223.7 | 236.2 | Apr 2028 | Feb 2029 |
| Hold the fitted 2026 pace | 205.3 | 213.4 | 221.5 | Nov 2028 | Jun 2030 |

Quarterly values are approximate, with one decimal retained for replication. Dates are approximate months on continuous curves. A new model would have to be measured before we could observe a crossing. The 250 and 300 labels on the long-range chart are hypothetical. No validated score establishes ASI or tells us when it will arrive.

## Why keep both Anthropic curves?

In [Jones et al., Figure 2](https://www.anthropic.com/research/working-papers/2026-04/recursive-self-improvement-and-the-pace-of-ai-progress.pdf#page=5), both families assume roughly **5× annual research compute and 2× annual researchers**. The difference concerns what those resources accomplish. The authors describe model scenarios, with no claim that each case has the same real-world chance of happening.

- **Constant elasticity.** Holding the other input fixed, another 1% of effective compute makes roughly the same percentage contribution to research inputs over time. AI can still make a given chip more productive. This path already contains feedback and acceleration.
- **Rising elasticity.** As AI handles a growing share of research, effective compute can substitute for more human work. A further percentage increase in effective compute has a growing influence on research inputs. More capable models can help make the next models sooner. This is why the blue curve bends upward even with the same physical input growth. See the [substitution model and sensitivity tests](https://www.anthropic.com/research/working-papers/2026-04/recursive-self-improvement-and-the-pace-of-ai-progress.pdf#page=16).
- **Uneven progress.** Speeding up code generation can leave experiment selection, verification or scarce human judgment on the critical path. In the paper’s [three examples](https://www.anthropic.com/research/working-papers/2026-04/recursive-self-improvement-and-the-pace-of-ai-progress.pdf#page=24), only one reaches 300 by the end of 2028. The [digitized examples](AECI_anthropic_ranges.csv) are at 300+, 289.7 and 260.5 then. The authors chose these examples to explore bottlenecks. Giving them a third of the total weight would be arbitrary.

The rising mechanism deserves serious weight. The evidence that researchers make productive use of AI is stronger than the evidence for how fast additional compute can substitute for the remaining human work. Several parameter combinations fit history almost equally well while implying different outcomes. I would keep the paper’s equal allocation as a transparent starting choice. I found no better calibrated public forecast for **this same AECI series and threshold**.

## What the outside evidence changes

| Evidence | What it tells us | Implication for this forecast |
| --- | --- | --- |
| [Anthropic’s December R&D risk update, pp. 8–9](https://assets.claude.com/5138206ba4bff1f425c849a6198b806a4d962ad5.pdf#page=8) | Updated single-break estimate of 2.17×, with a 95% interval of 1.74–2.67×. The pace goes from about 15 to 33 points per year. Scores reflect earlier research and can lag current improvements. | Strong support for a faster recent pace. One observed change in slope cannot establish that it will keep rising. Different benchmark vintages can move the estimates. |
| [METR’s assessment, 5 Nov](https://metr.org/blog/2026-11-05-anthropic-ai-rd-acceleration-assessment/) | With access to Anthropic’s internal data, METR estimated about 1.9× on an earlier sample. It attributed much of the current acceleration to AI assistance and found that training compute growth itself had not accelerated enough to explain it. | Raises the credibility of research feedback. This is an independent assessment of overlapping evidence. Counting it as a second independent trajectory would exaggerate the evidence. |
| [Forecasting Research Institute review](https://forecastingresearch.org/research/recursive-self-improvement) | Research judgment still depends heavily on people. Its forecasting question concerns a 30-point year on the public Epoch index. | Supports keeping a slower case. Public ECI and internal AECI use different benchmark sets and scores. |
| [AI Futures Project update, 10 Nov](https://blog.aifutures.org/p/q35-timelines-update-looks-like-the) | The team expects a superhuman AI researcher in 2027 absent substantial deliberate slowing. It explicitly draws on METR. | Stronger AI research skill could accelerate the next round. This occupational milestone has no established mapping to 300 AECI. |
| [Anthropic’s risk update](https://www.anthropic.com/news/risk-report-updates) and [Model 8 pilot, 21 Dec](https://www.anthropic.com/news/piloting-a-speed-limit) | Anthropic postponed a frontier pretraining run until January and tested a 14-day wait before capabilities work. Model 8 was close to Model 7 overall on early tests but stronger on ML research and kernels. | The assumption of uninterrupted acceleration is already imperfect. Task-specific progress can help AI research before a broad index moves. The pilot supplies no comparable new AECI observation or measured delay to 300. |

For the fund, **the blue curve does not by itself imply a larger physical data center**. The families share input growth. They disagree about the return to effective compute. Turning an AECI trajectory into a power forecast still requires independent assumptions about hardware, utilization, the number of experiments and the split between training and inference.

## What fits best, and what predicted the next observations?

I used the 18 frontier dots from the working paper so that all six methods see the same history. Two answers differ.

**Best retrospective fit.** A continuous line with one change in slope fits the data with a root mean square error of **1.36 AECI**. The fitted break is around 3 October 2025 and the slopes are 15.28 then 32.27 points per year. That supports keeping June 2030 on the graph as a slower possibility. The curve also gets to choose the best break date after seeing the data.

**Best short prediction test.** The curve whose **rate of progress** grows exponentially narrowly leads. Its fitted rate grows by a factor of about 1.61 per year. This makes it a useful alternative because it predicts a similar mid-2028 trajectory without modeling research feedback or assuming a finite-time singularity. It could overshoot badly if progress slows.

| Method | Full-sample RMSE | Next dot MAE, 10 tests | At least 90 days MAE, 6 tests | At least 180 days MAE, 3 tests |
| --- | ---: | ---: | ---: | ---: |
| Two slopes, one break | **1.36** | 2.35 | 4.24 | 10.62 |
| Exponential slope | 1.66 | **2.33** | **3.58** | **6.78** |
| Constant median | 1.66–1.77 per case | 2.41 | 3.75 | 8.82 |
| Pooled median | — | 2.56 | 4.36 | 11.63 |
| Rising median | 1.66–2.01 per case | 2.68 | 5.05 | 15.64 |
| Hyperbola, re-estimated | 1.68 | 2.62 | 4.86 | 12.26 |

All errors are AECI points. RMSE is root mean squared error. MAE is mean absolute error. The RMSE ranges describe individual fitted cases. For future predictions I used each group’s median crossing curve. The pooled summary has no separate fitted historical equation.

Starting with eight observations, I repeatedly refit each model using only the available prefix. For each cutoff, I score the next observation and the first one at least 90 or 180 days ahead when available. Actual gaps run 3–61, 91–128 and 195–219 days. The break date and exponential and hyperbolic parameters are re-estimated, as are the free parameters of all 216 cases. The reference date for a structural fit moves back with its forecast origin. See [every forecast and outcome](AECI_backtest.csv).

**Limits.** Several windows overlap and some tests share targets. All are short compared with the time to 300. The data were reconstructed using a later benchmark vintage and the model forms were chosen with historical knowledge. These are retrospective tests, with no independently collected 2027 observations. A 0.17-point advantage over constant elasticity in six tests is too small to justify a wholesale switch.

The screenshot’s red line now stops at the final historical observation. Re-estimating the same mathematical shape on the paper’s dots gives about 260 at end-2027, versus 265.5 for the supplied fit on a different series. Its vertical asymptote moves as observations are added. Extrapolating it through 2030 would be misleading.

## How much do the assumptions matter?

### 1. How much weight should rising elasticity receive?

| Weight on rising | Weight on constant | Median date at 300 |
| ---: | ---: | --- |
| 0% | 100% | Feb 2029 |
| 25% | 75% | Nov 2028 |
| **50%** | **50%** | **Jun 2028** |
| 75% | 25% | Mar 2028 |
| 100% | 0% | Jan 2028 |

The [dashboard](AECI_2030.html) lets you change this weight. Each row reweights all the individual dates, equally within a family. The baseline’s middle half of crossing dates runs from **January 2028 to March 2029**. That interval describes dispersion across selected simulations. The 44%, 94% and 69% figures describe the shares of constant, rising and pooled cases that reach 300 by the end of 2028. They are unsuitable as event probabilities.

### 2. What if the measurement or the starting sample changes?

- **Model selection.** With the last working-paper point removed, the pooled crossing moves to July 2028. With the article’s 17 record highs starting at Claude 3 Opus, it moves to April 2028. Including Claude 2 brings it back to June. These [sample checks](AECI_sample_checks.csv) change the observations and dates. They are separate from varying the benchmarks themselves.
- **Benchmark selection.** In [section 7](https://www.anthropic.com/research/working-papers/2026-04/recursive-self-improvement-and-the-pace-of-ai-progress.pdf#page=30), the authors re-estimate the model at the low and high ends of their measured slope change. The median at 300 moves from June 2028 to about March 2029 or November 2027, respectively. The fraction reaching 300 by end-2028 changes from 69% to 39% or 96%. These sensitivity scenarios do not define a confidence interval for the date.
- **Deliberate delays.** In [Table 1](https://www.anthropic.com/research/working-papers/2026-04/recursive-self-improvement-and-the-pace-of-ai-progress.pdf#page=29), ongoing one-, two- and three-month waits starting January 2027 delay the crossing by a median 3.5, 6.4 and 9 months across cases. Each generation carries the productivity cost of using an older model. The recent one-off 14-day trial cannot be scaled mechanically to infer a delay. I would lean toward the later part of the working window if constraints persist.

### 3. What would change the recommendation?

Watch the **same-vintage internal frontier** over several releases. The end of 2027 is particularly informative. In [Figure 2’s digitized ranges](AECI_anthropic_ranges.csv) the middle half of constant cases is about **230–248**, and the middle half of rising cases starts near **255** and extends beyond the plotted ceiling. A run near **280–290** alongside independently measured gains in end-to-end research productivity would lead me to raise the rising weight. A run near **230–240** with stubborn bottlenecks in experiment design and validation would favor constant. A sustained pace near **220** would favor the simple continuation. A single model, revised benchmark or release delay should carry less weight. Refit on a consistent scale before making the comparison.

**Above 300**, I extended the same fitted cases to a reporting limit of 650. The rising curve reaches 450 in March 2028 and the pooled curve in May 2029. Both climb past 650 before 2030, as the [year-end table](README.md#year-end-forecasts) shows. The constant curve reaches about 420 by the end of 2030. The steady 2026 pace reaches about 318. These results are sensitive to the feedback assumptions. Some trajectories in the [working paper](https://www.anthropic.com/research/working-papers/2026-04/recursive-self-improvement-and-the-pace-of-ai-progress.pdf#page=32) diverge in finite time. An almost vertical line illustrates this model behavior. It cannot establish a real-world date for a singularity.

## Replication notes

The published rising and constant lines, shaded bounds and pace line come directly from the PDF’s vector paths in [Figure 2](data/anthropic_figure2.json). The local reconstruction is a separate calculation based on [equations 10 and 25](https://www.anthropic.com/research/working-papers/2026-04/recursive-self-improvement-and-the-pace-of-ai-progress.pdf#page=38). The authors’ source code and individual simulation outputs are not inputs to this calculation.

1. Reference the score and slope to 21 April 2026. Use 36 values of research returns λ for constant elasticity and 12 for rising, with evenly spaced bin midpoints on [0.1, 1]. Midpoints are a reconstruction choice. Each family uses starting compute elasticities 0.5, 0.75 and 0.9. For rising elasticity use substitution parameter 1.1 and conversion scales 4, 6 and 8.
2. For each case, fit the reference level, log slope and feedback coefficient by least squares, integrating the score equation numerically. The empirical fits use a continuous hinge, an exponential slope or a reciprocal curve, with the shape parameter selected on the training data.
3. Integrate time as a function of score up to 300 to avoid extrapolating through singularities. Take the median time at quarter-point score intervals. The reconstructed family medians differ from the digitized medians by at most 0.05 points for constant and 0.54 for rising at the saved curve vertices. The model reproduces 47 of 108 constant cases and 101 of 108 rising cases reaching 300 by end-2028, about 69% together. Agreement confirms the reconstruction is close to the paper. It says nothing about whether the future will follow it.
4. To continue the trajectories, integrate the same fitted equations in score space from the reference point through 650. For each family and for all cases together, take the median arrival time at 300, 300.25 and each integer score from 301 to 650. Align each median’s date at 300 with the visible curve. This changes the dates by less than a day. Match the incoming slope over the first quarter point, fading the correction to zero by 310. This correction stays under half a day. The straight 2026 pace carries its exact fitted slope forward.
5. For the dashboard, read each curve at quarter ends by linear interpolation. All four columns in the threshold table use the month on the continuous path, including the extension beyond 300. A “650+” cell means the curve has passed the reporting limit. Manual fixed-gain overrides are separate sensitivity tests. For scores already reached, keep the first observed month from the labeled historical chart.

[Reconstruction code](src/forecast_review.py) · [216 cases and parameters](AECI_reconstructed_cases.csv) · [Fitted curves and weight sensitivity](data/forecast_review.json) · [Rebuild instructions](README.md#rebuilding)
