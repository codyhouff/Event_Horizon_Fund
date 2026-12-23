# What could 190–220 AECI actually do?

**23 December 2026** · [Current chart](README.md) · [Original 14 labels](AECI_threshold_review.md) · [Model comparison](AECI_SI_models_2026-12-23.csv) · [Benchmark calculations](AECI_SI_benchmarks_2026-12-23.csv)

**I would raise our expectations for technical work at 190–220 and drop the idea that any of these numbers settles the AGI question.** Our example at 195 asks a system to analyze complaints, build a prototype and explain costs. That misses how much of a difficult project a model might already deliver. The [Singularity Index chart](https://singularityindex.xyz/#news/si-to-2030) highlights this potential, then overreaches when it assigns a universal human multiplier at 220. The author explicitly describes the horizontal capability labels as judgments, independent of the nine fitted curves.

## What I would put beside our lines

These are hypotheses for the **Anthropic** scale. Each example is a proposed test for a system with tools, a specified budget and access to relevant information. Reliability, speed, power use and the number of parallel copies need their own measurements.

| AECI | Our current comparison | What I would test | What would still be uncertain |
| ---: | --- | --- | --- |
| 190 | Just below our AGI line | Give the agent an unfamiliar repository and measure how many defects it finds and fixes without issue reports. On a separate set of paid digital projects, look for a clear majority meeting professional standards. | Success on work with missing context, subtle errors, changing goals or weak feedback. |
| 195 | AGI | Have it take an engineering brief from an ambiguous request to a working prototype, run independent checks and revise after failure with little direction. | Whether it can do this across occupations, including unfamiliar ones. |
| 200 | Between AGI and Strong AGI | Delegate a substantial software release or a bounded research workstream. Test whether it chooses experiments, diagnoses failures, and delivers useful results under review. | Choosing the right research agenda, managing dependencies and recovering when the tests are misleading. |
| 210 | Near the 211.3 small-company line | Give it a research objective and compare its validated output against a small team on the same time and compute budget. Run a one-agent test and a multiple-agent test. | A 32-person firm has client relationships, concurrent projects and operational responsibilities that a technical test misses. |
| 220 | Strong AGI | Test for sustained **superhuman performance in selected technical fields**. Ask the system to beat elite teams on fresh projects, including original results independently reproduced by others. | Transfer to many fields, dependable judgment, general ASI and real-world execution. No human intelligence multiplier follows. |

A specialist system could clear some of these tests earlier. An uneven system might fail others well beyond 220. I would keep 195 and 220 as optional scenario markers and label the underlying tests. I would also keep 250 as an ASI sensitivity case. This evidence gives no reason to wait for 250 before expecting major economic effects.

## What we can already measure

[Anthropic's December 21 system card, Figure 8.2.A](https://assets.claude.com/7996e9381a207d0a7254bfc3aa6d8a39cb4f5fa9.pdf#page=220) places **Opus 5.6 near 183 AECI** and internal Model 7 near 187. These are visual readings with wide uncertainty bars. The card uses a newer fit than the [December 4 series in our chart](https://www.anthropic.com/research/measuring-capabilities-pacing-frontier#loss-and-eci-trends-over-time), which ends at 186.3 for a November internal model.

| Evidence | Observed result | What it establishes |
| --- | --- | --- |
| [Remote Labor Index](https://labs.scale.com/leaderboard/rli) | Opus 5.5 **21.25%**, Fable 5.2 **41.25%**, Opus 5.6 **52.92%** | About half of Opus 5.6's deliverables met or exceeded the human reference on a curated mix of remote projects. The benchmark excludes work requiring ongoing client contact, physical work or long follow-up. |
| [Anthropic's Opus 5.6 results](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6) | **73.0%** on Terminal-Bench 4.1 and **57.6%** on FrontierCode 2.0 Main | Already strong on difficult technical tasks, with substantial failure rates. These tests have different task sets and effort settings. |
| [SWE-Sweep](https://swesweep.com/) in the [SI snapshot](https://singularityindex.xyz/data/index.json) | Best listed score **13.9%**, GPT-6.3 Astra | Discovering and fixing bugs without issue reports remains much harder for the systems tested. Opus 5.6 has no result in that snapshot. |
| [Anthropic's internal work study](https://www.anthropic.com/research/ai-changing-ai-research) | In October, AI did most of the execution or more on **78%** of analysis tasks, **74%** of building tasks and **14%** of decision tasks. | The ability to execute and authority to choose work are advancing differently. Access and policy also affect these internal estimates. |
| [OpenAI's October data](https://openai.com/index/research-acceleration-jagged-frontier/) | Autonomous success on **46%** of estimated 2–4 hour research tasks and **35%** of 4–8 hour tasks | Results on internal research with context and judgment requirements can lag results on clean software tests. These data cover an earlier period and different systems. |

**Implication for chip design.** The [SI dataset](https://singularityindex.xyz/data/index.json) records 61.05% for Opus 5.6 on the [GDPx chip-design subset](https://gdpx.semianalysis.com/). [OpenAI describes](https://openai.com/index/voyager/) tasks such as finding design flaws and optimizing a layout under area and power constraints. The investment-relevant question is how much verified engineering work a team can complete per dollar and per month. Designing, fabricating, validating and selling a competitive accelerator involves many additional steps.

## What the image actually measures

**SI is a separate index.** The site combines benchmark results with fitted difficulty curves, anchored to public ECI and other data. It also estimates AECI by fitting results against a different set of midpoints. [The SI methodology](https://singularityindex.xyz/#method) uses sampled offsets and noise to translate benchmark difficulties. A fixed conversion for models would lose information.

| Model | SI | Site's estimated AECI | Anthropic AECI |
| --- | ---: | ---: | ---: |
| o3 | 149.48 | 153.78 | 148.8 |
| Opus 5 | 163.43 | 167.66 | 170.7 |
| GPT-6 Astra | 167.88 | 172.17 | 173.6 |
| Opus 5.5 | 168.50 | 172.77 | 177.4 |
| GPT-6.2 Astra | 171.18 | 175.56 | 176.4 |
| Fable 5.2 | 172.24 | 176.53 | 179.4 |
| GPT-6.3 Astra | 174.15 | 178.48 | — |
| Sonnet 5.6 | 172.00 | 176.35 | ≈178, later card |
| Opus 5.6 | 176.02 | 180.40 | ≈183, later card |
| GPT-Ada | 176.13 | 180.51 | — |

The last column uses [Anthropic Figure 2](data/figure2.csv) except for the two approximate [later readings](https://assets.claude.com/7996e9381a207d0a7254bfc3aa6d8a39cb4f5fa9.pdf#page=220). A dash means no Anthropic score in these sources. OpenAI's [OECI v1.3](https://deploymentsafety.openai.com/gpt-ada) gives GPT-6.3 Astra 174.6 and GPT-Ada 176.9. Those are a fourth set of numbers. GPT-Ada is an invitation-only preview in the SI snapshot, with just seven fits and no dated release there. Its 0.11-point SI lead over Opus 5.6 is tiny relative to their overlapping intervals.

Of the 23 models in the image, **18** match our Figure 2 by name. Anthropic AECI minus SI ranges from **−1.20 to +8.90**, with a median of **+4.22**. Across the seven matches with SI release dates from July 2026 onward, the median gap is **+7.16**. The site's own AECI estimate is closer overall, with a median absolute error of **2.44** against our snapshot, still enough to change threshold dates. These are descriptive comparisons. Dates, versions, tool use and effort differ. Anthropic dates Claude largely by internal availability. The SI chart uses public releases.

Effort settings also matter. GPT-6.3 Astra's overall SI of 174.15 corresponds to a site estimate of 178.48 AECI, while its persistent-effort profile gives 179.32 estimated AECI. The [model file](AECI_SI_models_2026-12-23.csv) separates those columns. The SI input also contains a temporary proxy for one Opus 5.6 legal benchmark. The scores have more uncertainty than two decimal places suggest.

## Audit of the 15 dashed lines in the image

The image mixes anecdotes, capabilities, benchmark midpoints and opinions on one axis. A benchmark midpoint is the score at which a fitted curve predicts performance halfway between the benchmark's floor and ceiling. On the SI site's normalized scale that corresponds to 50%. A midpoint says little about the score needed for 95% reliability.

| Image SI | Claim in brief | Judgment |
| ---: | --- | --- |
| 135 | Homework assistance | Plausible earlier use. Too dependent on subject, prompting and acceptable error rate to mark a threshold. |
| 145 | Diagnosis | Clinical cases, actual patient care and authorized practice require different evidence. This score establishes none of them on its own. |
| 150 | Useful programming help | Plausible historical example. Value depends on time saved after review and rework. |
| 160 | Independent coding | Plausible on bounded assignments with tests. Require success rates by difficulty and supervision. |
| 165 | Nearly universal binary analysis | Unsupported generalization. A benchmark sample cannot establish coverage of almost every program. |
| 170 | Most unsolved mathematics | Reject the generalization. [Epoch's selected open problems](https://epoch.ai/frontiermath/open-problems) listed 35 unsolved, eight solved by AI alone and six by humans with AI in this snapshot. There is no representative denominator for all open mathematics. |
| 174 | General agreement on AGI | The [chart author's judgment](https://singularityindex.xyz/#news/si-to-2030). No consensus survey or agreed rule underpins this line. [DeepMind's framework](https://arxiv.org/pdf/2311.02462#page=5) asks about breadth and human performance separately. |
| 177 | Realistic 3D output | A possible demonstration. Quality also depends on tools, media models, compute and selection of outputs. |
| 180 | Forecasting superiority | [OpenAI](https://openai.com/index/voyager/) reports a 14.5% reduction in Brier error for a Voyager candidate across 824 historical questions. The comparator mixed humans and automated forecasters. This supports a narrower claim with a specific setup. It gives no universal 180 threshold. |
| 190 | End of difficult coding tests | **Real number, misleading interpretation.** The highest included coding midpoint I found was [SWE-Sweep](https://swesweep.com/) at 190.03 SI, or 193.55 on the site's estimated AECI scale. A model at that midpoint would still miss roughly half. |
| 193 | Anthropic's hardest test | [Anthropic's own chart, Figure 6.2.4.A](https://assets.claude.com/5138206ba4bff1f425c849a6198b806a4d962ad5.pdf#page=43) shows some difficulty midpoints around 198–200 AECI. It omits some versions. It cannot establish the exact maximum on SI, or a ceiling on future tests. |
| 195 | Biosecurity ceiling | Unsupported. The included category peaks near 192 SI and 195 on the site's estimated AECI scale. The limits of a finite evaluation set say nothing about the hardest possible test. |
| 199 | GameFeel Blind Hard | Reproduces the [site's fitted midpoint](https://singularityindex.xyz/api/v1/benchmarks.json) of **199.25 SI**, or **203.7 estimated AECI**. |
| 209 | GameFeel Blind Extra Hard | Reproduces **209.28 SI**, or **213.59 estimated AECI**. The highest score in this snapshot is just **1.18%**. Extrapolating from there to 50% is highly uncertain. |
| 220 | Billionfold advantage over the smartest person | **Reject.** The chart supplies no unit, denominator, human baseline or measured efficiency ratio. No arithmetic on SI alone gives such a result. |

[GameFeel](https://kodasdream.github.io/gamefeel-benchmark/) measures judgments on game proposals. The site's fitted 90% intervals for the two benchmark midpoints on its estimated AECI scale are **188.4–266.5** and **190.1–257.2**. These overlap extensively. An apparent ten-point separation is weak evidence even for the ordering of those difficulties.

[Anthropic, pp. 42–43](https://assets.claude.com/5138206ba4bff1f425c849a6198b806a4d962ad5.pdf#page=42) explains that the current suite distinguishes models most effectively around 150. Near Model 7 the sensitivity was roughly one quarter of its peak. Approaching the limits of today's tests is a reason to build harder tests.

## How different are the online interpretations?

- [JohnRomBrink's independent extrapolation](https://www.lesswrong.com/posts/u7m4ncGCzgtMgWjEi/johnrombrink-s-shortform) puts the Remote Labor Index around **60% at 190 AECI** and **81% at 200**. The same analysis estimates GDPx software engineering at 49% and 80% respectively. These are model-assisted projections. The post explicitly calls them rough.
- [A separate analysis by cdt](https://www.lesswrong.com/posts/W3WyJJWN55yXXLh5r/openai-estimates-of-researcher-time-horizon-are-smaller-than) found that inferred horizons could exceed observed internal research-task horizons by two to three doublings. The author flags uncertainty about the systems in use. [OpenAI's observed research results](https://openai.com/index/research-acceleration-jagged-frontier/) provide a more direct check on that kind of work.
- The [SI site's fitted parameters](https://singularityindex.xyz/api/v1/benchmarks.json) allow another calculation. The table below is **my mechanical extension** of those parameters on the site's estimated AECI scale. It tests what one particular model implies. The website does not supply these as forecasts of future releases.

| Benchmark | Best result in SI snapshot | At 190 | At 200 | At 210 | At 220 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Remote Labor Index | 41.3% | 82% | 96% | 99% | >99% |
| GDPx software engineering | 66.7% | 92% | 99% | >99% | >99% |
| GDPx research engineering | 38.7% | 56% | 77% | 89% | 95% |
| SWE-Sweep | 13.9% | 40% | 68% | 87% | 96% |
| GDPx legal | 1.7% | 3% | 15% | 53% | 87% |
| GameFeel Blind Extra Hard | 1.18% | 3% | 11% | 37% | 73% |

**What “190” buys on a single test.** On SWE-Sweep the fitted slope is 0.1157. Going from a 50% to a 95% expected score takes another `ln(19) / 0.1157 ≈ 25.4` points. That puts the two milestones near **190 and 215.5 SI**, or **193.5 and 219.0 on the site's estimated AECI scale**. Moving through this range could make the same agent much more dependable on a fixed set of coding problems. The 95% figure is an extrapolation from results that reach only 13.9% in this snapshot. It says nothing about what happens on a harder successor test.

**Why I would discount those precise percentages.** At 190, two reasonable-looking methods give 49% versus 92% for GDPx software. Even their estimates for remote work differ by 22 percentage points. The datasets, dates and scale translations differ. These are alternative assumptions, with no statistical coverage guarantee. Near-100% values largely reflect a curve forced to approach its upper bound. GDPx research engineering measures a subset of machine-learning tasks. Success there cannot establish autonomous recursive improvement.

**A check against a result missing from the site.** The SI download's best Remote Labor Index result is Fable 5.2. Scale already reports Opus 5.6 at 52.92%. Plugging the website's 180.40 estimated AECI into its RLI curve gives 49.2%. Plugging in the approximately 183 from Anthropic gives 59.7%. The model is unchanged. The two estimates shift by over ten percentage points just from the choice of scale. One example cannot validate either method.

## How much larger is the jump to 220?

[Anthropic's working paper, p. 6 and footnote 3](https://www.anthropic.com/research/working-papers/2026-04/recursive-self-improvement-and-the-pace-of-ai-progress.pdf#page=6) cites a historical association between a five-point increase and a doubling of the human-time difficulty of software tasks at 50% success. **From 190 to 220 that is six doublings, or 64 times the task horizon, if the relationship persists.** [METR's definition](https://metr.org/time-horizons/) concerns the time an expert human needs to complete comparable tasks. It gives no direct measure of AI runtime, reliability on a whole job, energy efficiency or intelligence relative to a person.

There is a consequential assumption in our chart. We set one week at **186.3**. The paper uses a week as a rough current example and names **GPT-6 Astra** in its footnote. That model is **173.6** in [our Figure 2](data/figure2.csv). I tested both starting points, plus a deliberately slower rate. The paper does not propose these as precise forecasting formulas.

| Target | Our one-week anchor at 186.3 | One week at 173.6 | Our anchor, ten points per doubling |
| ---: | ---: | ---: | ---: |
| 190 | 1.7 weeks | 9.7 weeks | 1.3 weeks |
| 195 | 3.3 weeks | 19.4 weeks | 1.8 weeks |
| 200 | 6.7 weeks | 38.9 weeks | 2.6 weeks |
| 210 | 26.7 weeks | 155.4 weeks | 5.2 weeks |
| 220 | 106.9 weeks | 621.7 weeks | 10.3 weeks |

Each entry is `2^((score − starting score) / points per doubling)` human workweeks at the 50% horizon. **Do not read the 220 row as a prediction that an agent can independently run a multiyear project.** Those long durations show how quickly the assumption dominates. The same change of starting point moves our artificial 32-person-week line from 211.3 to **198.6**, even though the firm has not changed. This is why I would keep team size off a capability axis.

## Reproduction and scope

- I used the [December 23 post](https://singularityindex.xyz/#news/si-to-2030), [rankings](https://singularityindex.xyz/api/v1/rankings.json), [model and benchmark data](https://singularityindex.xyz/data/index.json) and [effort estimates](https://singularityindex.xyz/data/efforts.json). These live downloads may change. The two dated CSVs preserve the numbers used here. The site credits [Epoch AI](https://epoch.ai/benchmarks) for underlying data under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The comparisons and scenario calculations are our own.
- I selected each dated, ranked model setting a new high for its lab from January 2025. This returned 13 Anthropic and ten OpenAI records. Sonnet 5.6 and GPT-Ada are extra context. I matched exact release names against the local Figure 2. I excluded the unmatched Opus 4.1 configuration without thinking from the cross-scale comparison.
- For each model I independently minimized weighted squared error against the available normalized results using the site's fitted slopes and weights. For benchmark difficulty `b` and slope `s`, the site uses `p(x) = 1 / (1 + exp(−s × (x − b)))`. The model SI fit uses ECI difficulties. Its estimated AECI fit uses the site's AECI difficulties. All 25 pairs reproduce within 0.01 point. The separate SI **benchmark** scale shifts ECI midpoints by about 0.952. The [benchmark CSV](AECI_SI_benchmarks_2026-12-23.csv) uses the site's estimated AECI midpoints, holds slopes fixed and reports 100 × p(x). Blank intervals mean none supplied.
- The SI post's nine fits cross 220 SI between August 2027 and September 2029. Our [pooled curve](AECI_crossings.csv) reaches 220 **AECI** in July 2027. They use different scores, model selections, dates and forecasting methods. None of these dates measures AGI. This review leaves the chart, forecasts and editable defaults unchanged.
