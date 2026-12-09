# Fair Value Gap scripts

These scripts produce the dated Fair Value Gap reports in `Analysis 2026-11-08/Deployment Strategy/` (Nov 20 and Nov 30, 2026 so far) and their PDFs. They start from the adopted Nov 9 forecasts in `../codex_final_review/data/step6_out.json`, re-price them, and apply any news adjustments listed in that date's `adjustments_<date>.json`.

The reports live in `Deployment Strategy/`, which is gitignored, so they stay on this machine. The scripts, data and the dated SVG charts here are committed.

## Making a new report

Run these in order from this folder.

1. **Write `adjustments_<date>.json`.** Copy the latest one and edit it. Only `factors` is required:
    - `factors`: per stock, a number that multiplies its 2030 values, and a note saying why. Leave it empty if no forecast changed.
    - `changes`: Markdown bullets for the report's "News and forecast changes" list.
    - `upcoming`: Markdown bullets for its "Coming up" list.
    - `outside` and `outside_intro`: rows (ticker, what, price, returns, verdict) and an intro for the "Other names checked" table, covering names outside the 60.
    - `checks`: Markdown bullets for "How reliable these numbers are".

    `consensus_<date>.json` holds the analyst estimates used for the checks. It comes from Yahoo's v7 quote API, which needs a cookie and crumb.

2. **`fetch_quotes.py`** pulls live prices and Nov 9 closes for all 60 stocks from Yahoo Finance's chart API. It fetches one month of history, so it can only find the Nov 9 close until about Dec 9.

    ```text
    python fetch_quotes.py ../codex_final_review/data/step6_out.json quotes_<date>.json
    ```

3. **`fairvalue_rows.py`** re-prices the model and applies the adjustments. It writes each stock's fair value, discount, expected return and bust on the cautious model and the AI-2027 view. Run it from `../brief_overview`, because it loads `owner2.py`:

    ```text
    python ../fair_value_gap/fairvalue_rows.py ../codex_final_review/data/step6_out.json owner2.py ../fair_value_gap/quotes_<date>.json ../fair_value_gap/fair_value_<date>.json ../fair_value_gap/adjustments_<date>.json
    ```

4. **`build_report.py`** draws `fair_value_gap_focus_<date>.svg` and `fair_value_gap_all_<date>.svg` and writes the report. `--prev` adds a "What changed since" table against an earlier run:

    ```text
    python build_report.py fair_value_<date>.json "../../../Deployment Strategy/Fair Value Gap <date>.md" --prev fair_value_<earlier date>.json
    ```

Then convert the report to PDF from the repo root. Set `WEASYPRINT_DLL_DIRECTORIES` to `C:\msys64\mingw64\bin` first.

```text
python md_to_pdf.py "Analysis 2026-11-08/Deployment Strategy/Fair Value Gap <date>.md"
```

## Adjustments so far

| Report | Stock | Factor | Why |
|---|---|---:|---|
| Nov 20 | NVDA | 0.832 | Cut 20% for the CEO exit, raised 4% for the Nov 17 report |
| Nov 30 | NVDA | 0.988 | Huang reinstated Nov 22, so the CEO cut is removed; the 4% raise stays; a new 5% cut covers the reported SEC probe, the board's investigation and tighter China export rules |

Re-running the Nov 20 step with `adjustments_2026-11-20.json` reproduces `fair_value_2026-11-20.json` exactly.
