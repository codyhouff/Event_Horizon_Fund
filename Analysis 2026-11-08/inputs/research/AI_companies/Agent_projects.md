# What the labs give their agents

**Event Horizon Fund · Anthropic and OpenAI · December 28, 2026**

[Four-page brief](Agent_projects.pdf) · [16 assignments in CSV](data/agent_projects.csv) · [Full report](README.md) · [Task data](data/openai_tasks.csv)

> **Software engineering dominates.** The assignments I would watch most closely help train the next model or reduce the compute needed to run the current one.

### What actually takes up the workday?

[OpenAI’s August data](https://openai.com/index/research-acceleration-view-inside-openai/) show where coding agents wrote the most output for research staff. Its [December update](https://openai.com/index/research-acceleration-jagged-frontier/) shows how often tasks came up in the 28 days ending November 24. I ranked these tasks by August output. Read each column separately.

| Research activity | Aug 15 tokens | Nov 24 tasks | Nov tasks per researcher daily |
| --- | ---: | ---: | ---: |
| Write research and infrastructure software | 32.3% | 21.8% | 5.2 |
| Answer technical questions and review work | 24.0% | 40.2% | 9.6 |
| Launch, watch and fix experiment runs | 19.3% | 9.2% | 2.2 |
| All other work, including cluster operations | 24.4% | 28.9% | 6.9 |

The top three generated **75.6% of August output**. November’s 18 categories total 23.9 tasks per day. Figures are rounded. OpenAI excludes unattended research fleets from the interactive series and says they used substantially fewer tokens through late November.

**Which teams use agents most intensively?** [OpenAI’s November chart](https://openai.com/index/research-acceleration-jagged-frontier/) puts pretraining and post-training at 9.8 and 9.7 eight-hour agent workdays per researcher per day, against 5.1 in infrastructure. Many agents work simultaneously. Team sizes would be needed to rank total use.

**Anthropic reports a different measure.** [Software absorbs most employee agent tokens](https://www.anthropic.com/research/employment-at-anthropic). In [October R&D work](https://www.anthropic.com/research/ai-changing-ai-research), agents led 78% of analysis tasks, 74% of building tasks and 14% of decisions. These are rates within each activity. By late November, agents led about half of tracked R&D work under human supervision, with no workstream routinely fully autonomous.

### How to read the project lists

I selected eight documented assignments per lab. Neither lab published a complete project ranking by dollars, tokens or GPU hours in the sources reviewed. The labs report their own results.

## OpenAI · Training, chips and software

The most revealing assignments improve the systems OpenAI itself uses. The same tool can help diagnose a training failure, make a model less expensive to run and prepare it for different hardware.

| Project | What agents worked on | Reported outcome and limits |
| --- | --- | --- |
| [GPT-5.3-Codex](https://openai.com/index/introducing-gpt-5-3-codex/)<br><small>Model training</small> | Early versions helped engineers track training failures, diagnose test results and deploy later versions. | The model helped build its successor. People ran the program and made release decisions. |
| [GPT-5.6 Sol](https://openai.com/index/gpt-5-6-frontier-intelligence-efficiency/)<br><small>Production inference</small> | Codex rewrote low-level GPU code, tested traffic routing and ran hundreds of trials on a smaller model that drafts tokens. | OpenAI credits the GPU code work and related improvements with 20% lower end-to-end serving costs for this effort. |
| [Astra in Codex](https://openai.com/index/voyager/)<br><small>Production inference</small> | Teams of GPT-Ada agents optimized how Codex runs GPT-6.3 Astra on existing hardware. | OpenAI reports over 30% more throughput at similar latency. The two inference results have different baselines. |
| [Jalapeño](https://openai.com/index/jalapeno-first-results/)<br><small>Custom silicon</small> | Models explored circuit designs and helped verify them. Codex with GPT-Astra helped optimize three additional open-weight models in two months. | Selected GPT-OSS components ran 1.5–1.8× as fast as previous expert code on this chip. That comparison covers only those components. |
| [Codex JavaScript engine](https://openai.com/index/voyager/)<br><small>Internal tools</small> | An engineer specified the design and tests. GPT-Ada agents split the implementation and testing of a new runtime for agent tool calls. | Two days to the first version. OpenAI described internal use and ongoing preparation for production. |
| [In-house data agent](https://openai.com/index/inside-our-in-house-data-agent/)<br><small>Business operations</small> | Employees ask about launches, usage and business metrics. The agent finds data, runs analyses and explains the results. | OpenAI names finance, research, engineering, data science and go-to-market teams. No share of total use is given. |
| [Hardware engineering](https://openai.com/index/accelerating-engineering-for-the-physical-world/)<br><small>Physical engineering</small> | Staff use Codex and ChatGPT for 3D designs, manufacturing drawings, simulations and design reviews across robotics and compute facilities. | In a separate voice-device test, two staff designed a prototype with Astra in under a week. Manufacturing required several rounds of review. |
| [Navier–Stokes](https://openai.com/index/navier-stokes-solution/)<br><small>Research sprint</small> | Humans split mathematical questions among teams, redirected agents after a promising result and used Codex to share insights. | About 10,000 concurrent agents in the group behind the proposed solution. Around 130 billion output tokens across work on this problem. |

### How much work can one high-profile project absorb?

OpenAI reports about **130 billion of 300 billion output tokens** in a single multi-problem mathematics effort went to Navier–Stokes, roughly **43% of that sprint**. People moved agents toward the promising line of research. The [account of the run](https://openai.com/index/navier-stokes-solution/) gives 88 hours to the proposed result and another 17 for formalization and checking. The scope of that 43% ends with the sprint.

## Anthropic · Training, review and release

In October, [Anthropic’s busiest internal platform](https://www.anthropic.com/institute/scaling-agents) had about 43,000 agents running at any given time. Some 72% worked in teams of at least ten. The same account documents seven people on Scion and more than 150 agents on the Claude app sprint.

| Project | What agents worked on | Reported outcome and limits |
| --- | --- | --- |
| [Training environments](https://www.anthropic.com/research/ai-changing-ai-research)<br><small>Model training</small> | Claude turned short briefs into practice environments for reinforcement learning. One system generated candidates for three weeks. | After review, people chose about 2% of the candidates for a production run. Selection also reflects what the team needed. |
| [AI chip software](https://www.anthropic.com/research/ai-changing-ai-research)<br><small>Compute efficiency</small> | Agents propose and time changes to kernels, the code that performs calculations on AI chips. Engineers choose what ships. | Most of this work was agent-led under supervision. One internal model sped up an already tuned kernel in less than a day. |
| [Scion](https://www.anthropic.com/research/redesigning-source-control)<br><small>Internal tools</small> | Together with agents, seven people built a system to track code changes and moved the main codebase off Git. | Five months to migrate. The team also built a review tool called Antique. The project supported rising volumes of code changes. |
| [Code Review](https://claude.dev/blog/our-prs-doubled-every-45-days/)<br><small>Internal tools</small> | Agents inspect changes and help decide which need a person to review them under rules set by engineers. | By early November, roughly one-third of changes in the web, desktop, mobile and command-line repositories entered without human review. |
| [Claude apps](https://claude.dev/blog/how-we-made-claude-ai-faster/)<br><small>Product speed</small> | Claude Tag agents found slow steps, built tests, implemented fixes and monitored deployments. People set goals and approved changes. | In two weeks, the time for a fresh page to accept typing fell from 3.1 to 0.55 seconds at the 75th percentile. This measures the interface. |
| [Claude Docs](https://claude.dev/blog/chaos-loop-claude-docs-launch/)<br><small>Launch reliability</small> | A coordinating agent delegated staging tests, read performance data and tried fixes before launch. | Seven of ten scenarios occurred in production. The engineer priced the work at roughly $125,000 using public API rates. Internal cost is unknown. |
| [Opus 4.8 alignment](https://www.anthropic.com/research/automated-researchers-mitigate-alignment-failures)<br><small>Safety experiment</small> | Sonnet 5 tried over 50 methods in 60 hours to improve the behavior of an early Opus 4.8 checkpoint. | It closed 65% of the gap on the study’s safety measure. The released model closed 72%. This test alone cannot establish deployment safety. |
| [Fermat replication](https://claude.dev/blog/safely-scaling-multi-agent-teams-with-fable-5-2/)<br><small>Research sprint</small> | An early Fable 5.2 team reproduced a formal proof of Fermat’s Last Theorem. Researchers supplied intermediate goals and supporting results. | 1,000 agents took 28.7 hours. Reproducing an existing proof tested collaboration under a clear verification rule. |

### What is scarce when agents produce more candidates?

The training example shows why the number of options created can be misleading. Anthropic gives the fraction selected for a run, but does not say how much the chosen environments improved the resulting model. I would track the cost of getting a useful, independently verified improvement into production.

## What I would watch next

### 1. Can agents improve the next generation with less compute?

My leading prediction is more automated experimentation on how to train models, what practice tasks they need and how to make each training step faster. The best clue is [Anthropic’s December waiting-period pilot](https://www.anthropic.com/news/piloting-a-speed-limit). It temporarily restricted use of a new model for precisely those activities, including directing other agents to do them. That is evidence of priorities. It reveals no project budget or undisclosed model schedule.

[METR’s independent assessment](https://metr.org/blog/2026-11-05-anthropic-ai-rd-acceleration-assessment/) drew on interviews and internal records at Anthropic. Staff mainly described faster human-led research. At OpenAI, [a study of research conversations](https://openai.com/index/human-oversight-of-ai-research/) found an agent made a design decision in one in five conversations. Agents rarely chose the overall direction. One even silently excluded multimodal data. A team still has to verify that the experiment answered the question it set out to answer.

### 2. How much does the chip software advantage shrink?

[OpenAI and its partners](https://openai.com/index/openai-broadcom-jalapeno-inference-chip/) built Jalapeño with Broadcom and Celestica. [The detailed August report](https://openai.com/index/jalapeno-first-results/) puts initial design to tapeout at nine months. Tapeout hands the design to manufacturing. Qualification was still underway at the time. [Separate chip design results](https://openai.com/index/advancing-chip-design-with-our-models/) describe reductions in circuit area for selected blocks and work with AMD.

**For the fund, the more important result is software portability.** Every additional model that can be made fast on another processor at reasonable cost gives a buyer a better negotiating position. The same techniques can improve NVIDIA hardware too. [OpenAI’s proposed PORTS-Pike campus](https://openai.com/index/openai-joins-ports-pike-project/) still specifies NVIDIA systems. The next evidence I want is repeat deployments across model generations, their share of paid traffic and delivered cost at matched quality, latency and uptime.

### 3. Does cheaper inference create more physical demand?

Suppose an optimization lifts throughput per server by 30% at fixed latency. Holding utilization, workload mix and quality constant, server demand scales with total work divided by 1.30. These are illustrations using a rounded assumption.

| Growth in work served | Calculation | Change in servers needed |
| --- | --- | ---: |
| None | 1.00 ÷ 1.30 | −23.1% |
| 30% | 1.30 ÷ 1.30 | Flat |
| 100% | 2.00 ÷ 1.30 | +53.8% |

The [Astra in Codex result](https://openai.com/index/voyager/) motivates this example. A single service cannot tell us how total data-center demand will move. Track demand growth, real-world efficiency and each supplier’s share separately. No allocation change follows from these examples alone.
