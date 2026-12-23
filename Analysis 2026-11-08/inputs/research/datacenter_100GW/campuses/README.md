# The largest AI campuses online and planned, 2023–2032

**Event Horizon Fund · 21 December 2026**  
[Two-line chart](active_vs_planned.png) · [Interactive forecast](campuses.html) · [Five charts in PDF](campuses.pdf) · [Annual values](active_vs_planned.csv) · [Plan sources](announcements.csv)

[**Which chips are going into these campuses?**](campus_chips.html) · [Side-by-side chart](campus_chips.png) · [Campus data](campus_chips.csv) · [Operator agreements](accelerator_deals.csv)

![Largest active and planned data center campus by year, with dotted scenarios from December 2026 to 2032](active_vs_planned.png)

The largest plan in this sample is **6.4 times** the size of the largest active campus in December 2026. The two lines answer different questions. How much IT power could the largest operating site draw now? How large a single campus have developers committed to or announced so far? Both use GW of IT capacity. The gap compares two different sites and does not measure the remaining work at either one.

| Year | Largest active, GW IT | Site | Largest plan, GW IT | Basis for plan |
|---|---:|---|---:|---|
| 2023 | 0.095 | Project Osmium | ≈0.30 | Yondr Johor |
| 2024 | 0.237 | Google Papillion | ≈2.00 | Meta Hyperion |
| 2025 | 0.626 | New Carlisle | ≈2.00 | Meta Hyperion |
| 14 Dec 2026 | **1.246** | Colossus 2 | **8.024** | PORTS-Pike |
| 2027 scenario | 1.776 | Colossus 2 | 9.724 | Projected |
| 2028 scenario | 1.925 | New Carlisle | 11.424 | Projected |
| 2029 scenario | 2.064 | Meta Hyperion | 13.124 | Projected |
| 2030 scenario | **2.832** | PORTS-Pike | **14.824** | Projected |
| 2031 scenario | 4.248 | PORTS-Pike | 16.524 | Projected |
| 2032 scenario | **8.024** | PORTS-Pike | **18.224** | Projected |

**Reading the graph.** Solid lines join year-end estimates through the 14 December 2026 snapshot. Dots extend each scenario to year-end 2032. The vertical scale doubles at each grid line so the early years remain visible. These are the largest sites in two selected samples. The active sample emphasizes AI facilities. The planned sample also includes hyperscale developments. Neither is an exhaustive worldwide ranking. Displayed precision lets you reproduce the calculations.

- **Active.** The green line takes the maximum of Epoch’s dated campus capacities and the [Ohio construction scenario](#beyond-the-tracker). The 2030 estimate assumes six Ohio buildings operating. A one-year delay lowers the 2032 leader from 8.024 to 4.248 GW. Excluding Ohio gives 2.347 GW in 2032 because the rest of the schedule stops growing in 2030. Future projects outside the schedule could overtake it.
- **Planned.** The orange line tracks the largest full site target in the [dated announcements](announcements.csv), including phases that may already be active. It excludes regional totals, generator ratings and early statements about possible expansions. A revised target replaces the earlier one. No new leader in 2025 means the previous target carries forward.
- **Forecast sensitivity.** The three changes in the planned series were +1.700, 0 and +6.024 GW. The default adds the median, **1.7 GW each year**, to 8.024 GW. It is a simple extrapolation from very few observations. No project in this sample has announced 18.224 GW. If no larger target appears, the two series meet at 8.024 GW in 2032 assuming Ohio delivers on time. In the [interactive chart](campuses.html#settings), change the annual increment and delivery schedule independently. The green line gives no automatic credit for hypothetical new projects.

### How the historical plans were selected

- **2023** · [TNB recorded the Johor supply agreement](https://www.tnb.com.my/assets/press_releases/2023080944_ENG.pdf) in August. [Yondr described its 300 MW IT target](https://www.yondrgroup.com/newsroom/press-release/yondr-group-powers-up-its-first-data-center-campus-in-malaysia-within-two-years-of-market-entry/) in March 2024. This first point uses the contract date with a capacity estimate confirmed later.
- **2024–25** · [DataBank announced 480 MW in Texas](https://www.databank.com/resources/press-releases/databank-announces-development-of-480mw-data-center-campus-in-south-dallas/). [Meta’s Louisiana announcement](https://www.datacenterdynamics.com/en/news/meta-announces-4-million-sq-ft-louisiana-data-center-campus/) subsequently put the site above 2 GW. The original report did not specify the power boundary, so 2 GW is an approximate IT value based on [subsequent phase reporting](https://everydatacenter.com/hyperion). The [1.4 GW Frontier plan](https://vantage-dc.com/wp-content/uploads/2025/08/VDC_DataSheet_Frontier.pdf) remained smaller. We count the 5 GW Louisiana expansion when Meta formally announced it in 2026.
- **2026** · [Meta announced 5 GW](https://datacenters.atmeta.com/2026/07/deepening-our-investment-in-richland-parish-louisiana/) in July. [OpenAI’s agreement for about 8 GW IT in Ohio](https://openai.com/index/openai-joins-ports-pike-project/) followed in August. The building sizes in [SB Energy’s filing](https://www.sec.gov/Archives/edgar/data/2133037/000162828026075026/sbenergy-sx1a3.htm) imply 8.024 GW. The 5 GW Hyperion target exceeds its scheduled phases in Epoch, so the active scenario only credits the 2.064 GW with dates.

## What Epoch’s dated phases alone imply

[Interactive rankings](campuses.html#explore) · [Online and planned IT capacity](campuses.csv) · [Quarterly scenarios](quarterly.csv)

The largest campus in [Epoch AI’s 14 December ranking](https://epoch.ai/graphs/largest-ai-data-centers-by-power-capacity) is **Colossus 2 at 1.246 GW of estimated operational IT capacity**. Microsoft Fairwater Wisconsin reaches **2.347 GW** in Q1 2030 on the published schedule. The separate PORTS-Pike contract would put a much larger campus in Ohio by 2032 if all 17 buildings enter service.

![Largest campus in the Epoch sample from 2023 through 2030](largest_campus.png)

## Online capacity and future phases

| Snapshot or year-end | Largest campus in tracked schedule | GW IT at largest | GW IT across tracked sites | Sites with positive capacity |
|---|---|---:|---:|---:|
| 2023 | Microsoft Project Osmium | 0.095 | 0.40 | 6 |
| 2024 | Google Papillion | 0.237 | 2.02 | 23 |
| 2025 | Anthropic-Amazon New Carlisle | 0.626 | 7.01 | 48 |
| 14 Dec 2026 | Colossus 2 | **1.246** | **16.44** | **81** |
| 2027 schedule | Colossus 2 | 1.776 | 26.85 | 96 |
| 2028 schedule | Anthropic-Amazon New Carlisle | 1.925 | 38.26 | 101 |
| 2029 schedule | Meta Hyperion | 2.064 | 40.71 | 101 |
| 2030 schedule | Microsoft Fairwater Wisconsin | 2.347 | 41.56 | 101 |

The date slider separates 14 December from the projected 31 December quarter end. Neither has a new leader. The schedule adds 1.57 GW across other sites in those 17 days. Read these as approximate milestones. The cutoffs can concentrate projected completions near the end of a quarter.

![Ranked campus expansions. Green is already online, blue is incremental capacity](campus_ranking.png)

**Evidence of use.** [SpaceX describes its first two Colossus II clusters](https://www.sec.gov/Archives/edgar/data/1181412/000162828026036936/spaceexplorationtechnologi.htm) coming online. [Meta describes training at Prometheus](https://engineering.fb.com/2026/10/19/data-center-engineering/inside-prometheus-meta-gigawatt-scale-supercluster/) and [OpenAI says it trained GPT-5.5 in Abilene](https://openai.com/index/building-the-compute-infrastructure-for-the-intelligence-age/). [AWS confirms Anthropic workloads on Rainier](https://www.aboutamazon.com/news/aws/aws-project-rainier-ai-trainium-chips-compute-cluster), a wider system than the New Carlisle site. Microsoft describes the operating facilities in [Atlanta](https://news.microsoft.com/source/features/ai/from-wisconsin-to-atlanta-microsoft-connects-datacenters-to-build-its-first-ai-superfactory/) and [Wisconsin](https://news.microsoft.com/source/2026/06/23/microsoft-completes-construction-on-first-datacenter-facility-in-mount-pleasant-wisconsin/). These examples establish operations. They cannot verify actual load or utilization for all 81 sites.

**Units.** A GW of IT capacity is electrical power available to servers and other IT equipment. A site's total electrical supply also covers cooling and other overhead. A 1 GW IT campus may run many different jobs at partial load, and a single job can span several campuses. See the separate [training run study](../training/README.md) for peak facility power of an individual workload. Annual energy in TWh requires load and time assumptions.

## Beyond the tracker

![Size of the largest campus with and without PORTS-Pike and under a one-year delay](ohio_cases.png)

[OpenAI announced an agreement for approximately 8 GW IT](https://openai.com/index/openai-joins-ports-pike-project/) at the Ohio campus. [SB Energy’s amended filing](https://www.sec.gov/Archives/edgar/data/2133037/000162828026075026/sbenergy-sx1a3.htm) reports 17 buildings of 472 MW IT, about 10 GW of gross load and two contracted groups. Buildings 1–9 have a final ready-for-service target in 2031 and buildings 10–17 in 2032. Together they total 8,024 MW IT. The filing flags outstanding utility approvals and financing, permitting and construction dependencies for generation.

- **Tracked schedule** uses the latest dated phase for each of the 101 Epoch campuses. Its final increase is 30 March 2030. For later comparisons the model holds those sites constant. These data cannot indicate the future arrival rate of new projects.
- **With Ohio** includes the filing’s two completion targets. To visualize the earlier years, this study assumes 1, 3 and 6 buildings cumulatively at year-end 2028, 2029 and 2030. Those three values are my assumptions. [Ohio schedule](ohio_scenario.csv) records which values are assumptions. Delivery of just five buildings by the end of 2030 would put Ohio at 2.36 GW IT, slightly above the scheduled Wisconsin total.
- **Delayed** moves every future milestone back one or two years without reducing today’s capacity. The largest site in the Ohio case in 2032 reaches 8.024 GW on schedule, 4.248 GW one year late or 2.832 GW two years late. No probabilities are assigned. Use the 101-site case to see the picture without Ohio.

## How the projects compare with a 100 GW fleet

![Combined IT capacity for operating sites, expansions and sites awaiting service](tracked_capacity.png)

The fixed sample grows from **16.44 GW to 41.56 GW**. Existing sites add 11.82 GW, and sites awaiting first capacity add 13.30 GW. The separate Ohio scenario brings the combined 2032 figure to 49.58 GW. A [100 GW IT fleet](../README.md) is around 43 full Wisconsin campuses or 12.5 completed PORTS-Pike campuses. These figures describe the selected projects. The tracker deliberately omits many existing sites and future announcements.

## Accelerator suppliers · 22 December 2026

![Top ten online campuses compared with the ten largest remaining additions](campus_chips.png)

The 14 December archive lists NVIDIA at eight of the ten largest operating campuses. The other two are **Amazon Trainium2 at New Carlisle** and an **estimated Google TPU deployment at Pryor North**. [AWS confirms the Rainier network uses Trainium2](https://www.aboutamazon.com/news/aws/aws-project-rainier-ai-trainium-chips-compute-cluster) and [confirmed to local reporters that New Carlisle participates](https://www.insideindianabusiness.com/articles/aws-launches-major-ai-compute-cluster-includes-indiana-location). We cannot allocate the network’s chip count to one facility.

Of the ten largest **remaining expansions**, four have only NVIDIA estimates in the archive. Six lack dated chip records for the added capacity, leaving 6.785 of 12.966 GW unassigned. Additional examples include [Amazon Ridgeland and Anthropic River Bend](campus_chips.html#sites), where Epoch models Trainium3 and TPU v7 respectively. The same project can appear in both periods. Future capacity equals the final dated IT level less the online snapshot. The chart ranks additions separately so an existing supplier does not automatically get credited for a future order.

[OpenAI specifies NVIDIA at PORTS-Pike](https://openai.com/index/openai-joins-ports-pike-project/) outside this sample. Elsewhere [TensorWave signed for 457 MW of AMD MI455X systems](https://tensorwave.com/blog/tensorwave-to-provide-openai-with-457-megawatts-of-amd-powered-ai-infrastructure) across multiple US sites. [Reported talks on 300 MW of OpenAI chips in Milam County](https://www.datacenterdynamics.com/en/news/openai-in-talks-with-sb-energy-for-300mw-jalape%C3%B1o-chip-deployment-at-freebird-data-center-in-texas-report/) remain separate from signed agreements. The customer can source different hardware for other campuses.

The [hardware tracker](campus_chips.html) splits 276 dated chip records at 14 December 2026. Chip designer and disclosure status come from Epoch’s chip files. The tracker preserves estimated chip types, identified disclosures and gaps, then displays separate public checks. An entry may cover only part of a facility. Neither site counts nor site MW represent supplier revenue share. Fleet deals can overlap. Run `python -B -X utf8 accelerators.py` after the main build to regenerate the [tracker template](accelerators.in) outputs, data and [vector chart](campus_chips.svg) from the frozen archive.

## Inputs, method and checks

- Epoch AI, [AI data centers](https://epoch.ai/data/ai-data-centers), retrieved 21 December 2026 from the [public archive](https://epoch.ai/data/data_centers/data_centers.zip), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The [original ZIP](epoch_data_centers.zip) contains its license and citation. This study reorganizes, ranks and charts the estimates, then adds assumptions about timing and the separate Ohio project.
- The [methodology](https://epoch.ai/data/data-centers-documentation/methodology) focuses on major AI sites, generally recent ones, and gives priority to projects where construction is underway. Coverage is uneven between countries and sparse before 2024. Historical growth partly reflects sample selection. It would be misleading to compound that growth rate as though the tracking universe were complete.
- [Dated phases](phases.csv) contain all 625 events. For each date select the last available level at each campus. Before the first entry, assign zero. Never add successive capacity levels from the same site. The [largest campus history](largest_steps.csv) takes the maximum at every change and includes a snapshot and end-of-horizon marker. [Quarterly cases](quarterly.csv) sum each campus once and show both the largest site and the number exceeding or equaling 1 GW. Group membership is fixed at December 2026.
- The build validates the reconstructed snapshot against all 101 current power values. That summary field matches **IT MW** in the timeline. The separate facility MW field is retained in the exports. The dashboard can filter for running sites, expansions and sites awaiting first service. The forecast controls above the ranking change only the first figure. The site filters update the rankings and metrics independently.
- Rebuild offline with `python -B -X utf8 build.py` using Python 3.10+, WeasyPrint, pypdfium2 and Pillow. [build.py](build.py) reads the local ZIP, [announcement records](announcements.csv) and [dashboard template](dashboard.in). The labels and timeline checks are specific to the December snapshot. The five graphics also come as SVG files for [active versus planned](active_vs_planned.svg), [largest site](largest_campus.svg), [project ranking](campus_ranking.svg), [Ohio](ohio_cases.svg) and [aggregate capacity](tracked_capacity.svg).
