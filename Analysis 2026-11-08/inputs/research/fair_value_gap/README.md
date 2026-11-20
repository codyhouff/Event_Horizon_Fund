# Fair Value Gap scripts (Nov 20, 2026)

These scripts produce `Analysis 2026-11-08/Deployment Strategy/Fair Value Gap 2026-11-20.md` and its PDF. They keep the adopted Nov 9 forecasts in `../codex_final_review/data/step6_out.json` and only update prices.

The report lives in `Deployment Strategy/`, which is gitignored, so it stays on this machine. The scripts, data and the two SVG charts here are committed.

Run them in order from this folder:

1. **`fetch_quotes.py`** pulls live prices and Nov 9 closes for all 60 stocks from Yahoo Finance's chart API.

    ```text
    python fetch_quotes.py ../codex_final_review/data/step6_out.json quotes_<date>.json
    ```

2. **`fairvalue_rows.py`** re-prices the model. It writes each stock's fair value, discount, expected return and bust on the cautious model and the AI-2027 view. Run it from `../brief_overview`, because it loads `owner2.py`:

    ```text
    python ../fair_value_gap/fairvalue_rows.py ../codex_final_review/data/step6_out.json owner2.py ../fair_value_gap/quotes_<date>.json ../fair_value_gap/fair_value_<date>.json
    ```

3. **`build_report.py`** draws the two SVG charts and writes the report:

    ```text
    python build_report.py fair_value_<date>.json "../../../Deployment Strategy/Fair Value Gap <date>.md"
    ```

Then convert the report to PDF from the repo root. Set `WEASYPRINT_DLL_DIRECTORIES` to `C:\msys64\mingw64\bin` first.

```text
python md_to_pdf.py "Analysis 2026-11-08/Deployment Strategy/Fair Value Gap <date>.md"
```

NVDA's 2030 values are cut 20% for the CEO exit and raised 4% for the Nov 17 report. Both factors are set in `fairvalue_rows.py`.
