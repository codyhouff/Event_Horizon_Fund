"""Publish the dated note. Requires Python, Markdown and WeasyPrint for the PDF."""
import json
import re
from pathlib import Path

import markdown
from weasyprint import HTML

from screen import END, RATE, TAX, load_companies

ROOT = Path(__file__).resolve().parent
STYLES = """
@page {
  size: Letter; margin: .69in .64in .67in;
  @top-left { content:"EVENT HORIZON FUND    /    RESEARCH"; font: bold 8pt 'Segoe UI'; color:#08665f; letter-spacing:1.3px }
  @top-right { content:"21 DEC 2026"; font: bold 8pt 'Segoe UI'; color:#637587; letter-spacing:1px }
  @bottom-left { content:"TECHNOLOGY & SOCIETY     /     POST-ASI SCENARIOS"; font: bold 7.5pt 'Segoe UI'; color:#637587; letter-spacing:.8px }
  @bottom-right { content:counter(page) "    /    " counter(pages); font: bold 8pt 'Segoe UI'; color:#08665f }
}
* { box-sizing: border-box }
body { margin:0; font:10.3pt/1.38 'Segoe UI',sans-serif; color:#21364c }
article { break-before:page; border-top:2.5pt solid #087d72 }
article:first-of-type { break-before:auto }
h1,h2,h3 { font-weight:700; color:#122f47; margin:0; line-height:1.12 }
h1 { font-size:28pt; letter-spacing:-.8pt; margin:13pt 0 5pt }
h2 { font-size:22pt; letter-spacing:-.5pt; margin:11pt 0 13pt }
h3 { font-size:13pt; color:#09685f; margin:12pt 0 6pt }
h1+p { font-size:9.5pt; color:#567082 }
p, ol { margin:0 0 8pt }
li { margin:0 0 6pt; padding-left:3pt }
ol { padding-left:16pt }
blockquote { background:#e6f4ef; border-left:3pt solid #0b8174; margin:12pt 0; padding:11pt 13pt; color:#124d47; font-size:12.3pt }
blockquote p { margin:0 }
a { color:#006679; text-decoration:underline; text-underline-offset:1.5pt }
strong { color:#112e48; font-weight:700 }
table { border-collapse:collapse; width:100%; font-size:9.45pt; line-height:1.27; margin:8pt 0 11pt }
th,td { padding:5pt 6pt; text-align:left; vertical-align:top; border-bottom:.5pt solid #dbe3eb }
th { color:white; background:#193f56; font-weight:600; vertical-align:middle }
tr:nth-child(even) td { background:#eff5f6 }
td:first-child { width:23%; font-weight:600; color:#153d53 }
#s4 td:first-child,#s6 table:first-of-type td:first-child { width:19% }
#s7 td:first-child { width:20% }
#s7 table { font-size:9pt }
#s8 { font-size:10pt; line-height:1.30 }
#s8 h3 { margin:9pt 0 5pt }
#s8 table { font-variant-numeric:tabular-nums; font-size:9.1pt }
#s8 td:first-child { width:11% }
#s8 th, #s8 td { padding:3.4pt 3pt }
#s8 td:nth-child(8) { background:#dff0eb; color:#075c54; font-weight:bold }
code { background:#eff5f6; font-size:9pt }
"""


def pdf():
    source = (ROOT / "README.md").read_text(encoding="utf-8")
    chapters = re.split(r"(?m)(?=^## )", source)
    articles = []
    for i, part in enumerate(chapters, 1):
        if i == 1:
            part = part.split("[Read the PDF]")[0] + "\n\n**Companion files**  ·  Explore.html  ·  watchlist.csv  ·  README.md"
        # Retain external evidence links. Keep references to portable folder assets as text.
        part = re.sub(r"\[([^\]]+)\]\((?!https?://)([^)]+)\)",
                      lambda m: m[1] if m[2].startswith("../") else m[2], part)
        content = markdown.markdown(part, extensions=["tables", "sane_lists"])
        articles.append(f'<article id="s{i}">{content}</article>')
    html = '<html lang="en"><meta charset="utf-8"><title>What happens after ASI?</title>'
    html += f'<style>{STYLES}</style><body>' + ''.join(articles) + '</body></html>'
    doc = HTML(string=html).render()
    print(f"{len(articles)} chapters, {len(doc.pages)} pages")
    doc.write_pdf(ROOT / "Post_ASI.pdf")


def interactive():
    snapshot = dict(companies=load_companies(), end=END.isoformat(), rate=RATE, tax=TAX)
    source = (ROOT / "explorer.template.html").read_text(encoding="utf-8")
    source = source.replace("/*SNAPSHOT*/null", json.dumps(snapshot).replace("<", r"\u003c"))
    (ROOT / "Explore.html").write_text(source, encoding="utf-8")


if __name__ == "__main__":
    pdf()
    interactive()
