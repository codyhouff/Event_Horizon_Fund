"""Rebuild research note 03 with Python, Markdown and WeasyPrint from the local snapshot."""
import csv
import json
import re
import sys
from datetime import date
from pathlib import Path

import markdown
from weasyprint import HTML

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(ROOT))

from publish import STYLES
from screen import END, RATE, MULTIPLES

TITLE = "From_blueprint_to_production"
CSS = STYLES.split("#s4")[0].replace("21 DEC 2026", "23 DEC 2026").replace(
    "TECHNOLOGY & SOCIETY     /     POST-ASI SCENARIOS", "FROM BLUEPRINT TO PRODUCTION     /     NOTE 03"
) + """
h3 a {color:inherit}
#s1 td:first-child {width:16%}
#s2 td:first-child {width:32%}
#s3 td:first-child, #s8 td:first-child {width:17%}
#s4 td:first-child {width:8%}
#s6 td:first-child {width:31%}
#s10 td:first-child {width:22%}
#s11 table {font-variant-numeric:tabular-nums}
#s11 td:first-child {width:12%}
#s11 th,#s11 td {padding:4pt}
#s11 td:nth-child(6) {color:#07574e;background:#dff0eb;font-weight:bold}
#s12 td:first-child {width:35%}
code {font-size:9pt}
"""


def read(name):
    with (HERE / name).open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    assert all(None not in row and None not in row.values() for row in rows)
    return rows


def hurdle(row):
    years = (END - date.fromisoformat(row["close_date"])).days / 365.25
    price, eps = float(row["close_usd"]), float(row["ttm_eps_usd"])
    assert min(years, price, eps) > 0
    target = price * (1 + RATE)**years
    out = {k: row[k] for k in ("ticker", "close_date", "close_usd", "ttm_end", "ttm_eps_usd")}
    out.update(end=END.isoformat(), years=round(years, 6), annual_price_target_pct=100*RATE,
               start_pe=round(price/eps, 3), required_price_usd=round(target, 4))
    for multiple in MULTIPLES:
        req = target / multiple
        out[f"required_eps_usd_{multiple}x"] = round(req, 4)
        out[f"required_eps_cagr_pct_{multiple}x"] = round(100*((req/eps)**(1/years)-1), 4)
        out[f"annual_price_return_at_15pct_eps_growth_pct_{multiple}x"] = round(
            100*(1.15*(multiple*eps/price)**(1/years)-1), 4)
    out.update(price_history=row["price_source"], earnings=row["eps_source"])
    return out


def publish_note(companies):
    source = (ROOT / (TITLE + ".md")).read_text(encoding="utf-8")
    for link in re.findall(r"\]\((?!https?://)([^)]+)\)", source):
        if link not in ("Opportunity_lab.html", TITLE + ".pdf"):
            assert (ROOT / link).is_file(), link
    for company in companies:
        ticker = company["ticker"]
        result = hurdle(company)
        row = next(line for line in source.splitlines() if line.startswith(f"| [{ticker}]"))
        for col, pe in enumerate(MULTIPLES, 5):
            value = result[f"required_eps_cagr_pct_{pe}x"]
            assert abs(float(row.split("|")[col].strip("% ")) - value) <= .0501, f"Review dated {ticker} growth table"
    chapters = re.split(r"(?m)(?=^## )", source)
    articles = []
    for i, part in enumerate(chapters, 1):
        if i == 1:
            part = part.split("[PDF]")[0] + "\n\n**Offline tools** · Opportunity_lab.html · implementation/employers.csv · implementation/hurdles.csv"
        if i in (6, 7, 10, 11):
            part = part.replace("[The 12-employer tracker]", "[The employer tracker (implementation/employers.csv)]")
            part = part.replace("[Recalculate the comparison]", "[Recalculate in Opportunity_lab.html]")
            part = part.replace("[Operating evidence and sources for all ten companies]", "[Data in implementation/companies.csv]")
            part = part.replace("[Input data and linked sources](implementation/companies.csv) · [Full calculations](implementation/hurdles.csv) · [Change the assumptions](Opportunity_lab.html)", "See implementation/companies.csv and hurdles.csv, or test scenarios in Opportunity_lab.html.")
        part = re.sub(r"\[([^\]]+)\]\((?!https?://)[^)]+\)", r"\1", part)
        content = markdown.markdown(part, extensions=["tables", "sane_lists"])
        articles.append(f'<article id="s{i}">{content}</article>')
    html = '<html lang="en"><meta charset="utf-8"><title>From blueprint to production · Event Horizon Fund</title>'
    html += f'<style>{CSS}</style><body>' + ''.join(articles) + '</body></html>'
    doc = HTML(string=html).render()
    for i, page in enumerate(doc.pages, 1):
        print("Page", i, list(page.anchors), len(page.links), "links")
    assert len(doc.pages) == len(chapters), "Check page overflow"
    doc.write_pdf(ROOT / (TITLE + ".pdf"))


def main():
    companies = read("companies.csv")
    employers = read("employers.csv")
    assert len({r["ticker"] for r in companies}) == len(companies) == 10
    assert len({r["company"] for r in employers}) == len(employers) == 12
    rows = sorted(map(hurdle, companies), key=lambda r: r["required_eps_cagr_pct_25x"])
    with (HERE / "hurdles.csv").open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0], lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    publish_note(companies)
    template = (HERE / "lab.template.html").read_text(encoding="utf-8")
    assert template.count("/*DATA*/null") == 1
    # Exclude personal notes in the editable outreach columns.
    roles = [{k:v for k,v in r.items() if k not in ("status", "next_action")} for r in employers]
    data = dict(stocks=companies, roles=roles, end=END.isoformat(), rate=RATE)
    page = template.replace("/*DATA*/null", json.dumps(data).replace("<", r"\u003c"))
    (ROOT / "Opportunity_lab.html").write_text(page, encoding="utf-8")
    print("Rebuilt report, valuation screen and offline calculator.")


if __name__ == "__main__":
    main()
