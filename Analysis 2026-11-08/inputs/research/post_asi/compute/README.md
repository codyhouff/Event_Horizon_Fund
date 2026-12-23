# Compute after ASI · Data and methods

Read [research note 02](../Compute_after_ASI.md) or use the [offline calculator](../Compute_lab.html). This folder contains a dated snapshot and two separate economic examples. The analytics use no account information or live feeds.

## Inputs and outputs

| File | Contents |
| --- | --- |
| [chip_capacity.csv](chip_capacity.csv) | Total column from [Isabel Juniewicz and Josh You, Epoch AI, 29 October 2026](https://epoch.ai/data-insights/ai-computing-capacity-additions-doubling), under [CC BY](https://creativecommons.org/licenses/by/4.0/). The [chart](capacity.svg) rounds estimated quarterly processing capacity sold to millions of H100 equivalents. These are flows, with no adjustment for retirements or installation delays. |
| [supplier_tests.csv](supplier_tests.csv) | Thirteen public issuers, reporting periods, evidence, risk indicators and primary sources. The monitoring ideas and downside cases are research judgments. |
| [site_cases.csv](site_cases.csv) | One reference site plus ten one-variable changes. Dollars are US dollars. Review, utilization, power cost share and financing rate are fractions. |
| [fleet_paths.csv](fleet_paths.csv) | Seven hypothetical paths with five rows each, covering the starting point and four more years. Year zero equals one for demand, active units, shipments, sales and gross profit. |
| [model.js](model.js) | Shared equations and default assumptions. Used locally by Node and embedded in the calculator by the build script. |

## Interpretation

**Site.** Use one representative week for 40-hour work comparisons and 8,760 hours for annual values. Gross workweeks equal GPUs × utilization × 168 ÷ GPU-hours per accepted output hour ÷ 40. Multiply by one minus the oversight fraction to get net workweeks. Assume all attempted work, including failed attempts, is counted in measured GPU-hours. Review is human time. If the value of reviewers’ time differs from the value of work saved, adjust the review fraction to reflect relative cost. A meaningful benchmark needs representative tasks, audited quality and an opportunity to deploy additional output.

**Industry.** The first columns through `years` hold assumptions for the full path. The `year` column gives the reporting step. Software and throughput are separate improvements. They apply to the average active fleet. Initial installed units equal one and initial shipments equal the retirement fraction. Shipments can fall to zero if enough existing equipment survives. The model assumes idle machines can be redeployed, ignores shortages, and does not assign value to early retirement or resale.

**Supplier.** The component price follows the equipment price. Relative market share is the fraction of the starting share retained. The gross margin is a fraction of sales. The supplier gross profit index equals the shipment index × relative price × relative share × current margin ÷ initial margin. This example fits a business selling one component per unit. Electricity, construction and cloud services require their own contract and cost assumptions.

## Rebuild and verify

With Node.js, Python, Markdown and WeasyPrint installed, run these commands from the parent `post_asi` directory.

```powershell
python -B -X utf8 compute/build.py
python -B -X utf8 compute/check.py
```

The build regenerates the PDF from the Markdown manuscript, draws the chart, exports both scenario CSVs and embeds the model in the HTML page. The dated manuscript and company observations remain fixed. Review the text and its tables if you change any assumptions. To change the calculator layout, edit `page.in` and rebuild.
