"""Rebuild Note 02. No web requests. Node runs the same arithmetic as the web page."""
import csv
import json
import math
from pathlib import Path
import re
import subprocess

from markdown import markdown
from weasyprint import HTML

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent


def graph():
    with (HERE / "chip_capacity.csv").open(encoding="utf-8-sig") as src:
        rows = list(csv.DictReader(src))
    vals = [int(r["h100_equivalent_capacity_sold"]) / 1e6 for r in rows]
    assert len(rows) == 10 and round(vals[-1] / vals[0], 1) == 7.6
    elements = ['<svg xmlns="http://www.w3.org/2000/svg" width="800" height="228" viewBox="0 0 800 228" font-family="Segoe UI, Arial, sans-serif">',
                '<title>Estimated capacity of AI chips sold each quarter, millions of H100 equivalents</title>',
                '<rect width="800" height="228" rx="8" fill="#f1f6f6"/>',
                '<text x="18" y="24" font-size="16" font-weight="700" fill="#13364c">Quarterly capacity sold</text>',
                '<text x="783" y="24" text-anchor="end" font-size="14" fill="#39596e">Millions of H100 equivalents</text>']
    for i, (r, v) in enumerate(zip(rows, vals)):
        x, h = 57 + 76*i, 18*v
        color = ("#8aa8b9" if i < 4 else "#34778c" if i < 8 else "#087464")
        elements.extend([f'<rect x="{x-24}" y="{171-h:.2f}" width="48" height="{h:.2f}" rx="2" fill="{color}"/>',
                         f'<text x="{x}" y="{164-h:.2f}" text-anchor="middle" font-size="15" font-weight="700" fill="#13364c">{v:.2f}</text>',
                         f'<text x="{x}" y="189" text-anchor="middle" font-size="14" fill="#375569">{r["quarter"][:2]} ’{r["quarter"][-2:]}</text>'])
    elements += ['<path d="M18 171.5H784" stroke="#83a5a5" stroke-width="1"/>',
                 '<text x="18" y="216" font-size="12" fill="#3d5c6a">Isabel Juniewicz and Josh You, Epoch AI   ·   29 Oct 2026   ·   CC BY   ·   Rounded quarterly estimates</text>', '</svg>']
    (HERE / "capacity.svg").write_text("\n".join(elements), encoding="utf-8")


def export():
    data = json.loads(subprocess.check_output(["node", str(HERE / "model.js")], cwd=HERE))
    for name, rows in [("site_cases", data["sites"]), ("fleet_paths", data["series"])]:
        with (HERE / (name + ".csv")).open("w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
            writer.writeheader()
            for row in rows:
                assert all(math.isfinite(x) for x in row.values() if isinstance(x, float))
                writer.writerow({k:round(v, 8) if isinstance(v, float) else v for k, v in row.items()})
    return data


CSS = """
@page {
 size:Letter; margin:.70in .65in .66in;
 @top-left {content:"EVENT HORIZON FUND    /    RESEARCH     02"; color:#076a60; font: bold 8pt "Segoe UI";letter-spacing:1.2px}
 @top-right {content:"21 DEC 2026"; font:bold 8pt "Segoe UI";color:#476378;letter-spacing:1px}
 @bottom-left {content:"POST-ASI    /    COMPUTING CAPACITY AND PROFITS";color:#476378; font:bold 7.5pt "Segoe UI";letter-spacing:1px}
 @bottom-right {content:counter(page) "    /    " counter(pages);font:bold 8pt "Segoe UI";color:#076a60}
}
body{font:10.4pt/1.40 "Segoe UI",sans-serif;margin:0;color:#223c51}
article{break-before:page;border-top:2.6pt solid #087468}
article:first-child {break-before:auto}
h1,h2,h3{line-height:1.13;color:#142f46;margin:11pt 0}
h1{font-size:24pt;letter-spacing:-.6pt;margin-bottom:6pt}
h1+p{font-size:9.5pt;color:#48677b}
h2{font-size:20.8pt;letter-spacing:-.45pt;margin-bottom:14pt}
h3{font-size:13.2pt;color:#04685a;margin:12pt 0 6pt}
p,ul{margin:0 0 8pt}
ul{padding-left:16pt}li{margin:0 0 6pt}
a{color:#006979;text-decoration:underline;text-underline-offset:1.3pt}
strong{color:#122e46}
blockquote{margin:9pt 0 10pt;padding:9pt 11pt;background:#e6f3ef;border-left:3pt solid #0d7c6f;font-size:10.6pt;color:#114c45}
blockquote p{margin:0}
img{width:100%;display:block}
table{width:100%;border-collapse:collapse;line-height:1.28;font-size:9.55pt;margin:7pt 0 11pt;font-variant-numeric:tabular-nums}
td,th{padding:5pt 6pt;border-bottom:.45pt solid #d2e0e5;text-align:left;vertical-align:top}
td:first-child{width:25%;font-weight:600;color:#173a52}
th{background:#193f56;color:#fff;font-weight:600;vertical-align:middle}
tr:nth-child(even) td{background:#eff5f6}
#p1 {font-size:10pt;line-height:1.34}
#p1 table{font-size:9.2pt;margin:6pt 0}
#p1 img{width:94%;margin:0 auto}
#p1 h3 {margin-top:10pt}
#p2 td:first-child,#p7 td:first-child{width:19%}
#p8 td:first-child,#p9 td:first-child{width:20%}
#p8 td:nth-child(2),#p9 td:nth-child(2){width:39%}
#p7 td:last-child {font-weight:bold;color:#09695e}
#p7 tr:last-child td:last-child {color:#913c22}
#p10{font-size:10.1pt;line-height:1.35}
.files{color:#4d6473;font-size:8.9pt}
"""


def publish_pdf():
    src = (ROOT / "Compute_after_ASI.md").read_text(encoding="utf-8")
    articles = []
    for i, part in enumerate(re.split(r"(?m)(?=^## )", src), 1):
        if i == 1:
            part = part.split("[PDF]")[0] + '\n\n<p class="files">Companion files  ·  Compute_lab.html  ·  compute/supplier_tests.csv</p>'
        if i == 10:
            part = re.sub(r"(?m)^\[Site cases\].*$", '<p class="files">Data and methods  ·  compute/site_cases.csv  ·  compute/fleet_paths.csv  ·  compute/README.md</p>', part)
        part = re.sub(r"(?<!!)\[([^\]]+)\]\((?!https?://)([^)]+)\)",
                      lambda m: m[1] if m[2].startswith("../") else m[2], part)
        articles.append(f'<article id="p{i}">' + markdown(part, extensions=["tables", "sane_lists"]) + "</article>")
    html = '<html lang="en"><meta charset="utf-8"><title>Could ASI trigger a record compute buildout?</title>'
    pdf = HTML(string=html+f"<style>{CSS}</style><body>"+''.join(articles)+"</body></html>", base_url=ROOT.as_uri()+"/").render()
    print(f"{len(articles)} chapters, {len(pdf.pages)} pages")
    pdf.write_pdf(ROOT / "Compute_after_ASI.pdf")


def interactive():
    template = (HERE / "page.in").read_text(encoding="utf-8")
    model = (HERE / "model.js").read_text(encoding="utf-8").split('if(typeof module')[0]
    assert template.count("/*MODEL*/") == 1
    (ROOT / "Compute_lab.html").write_text(template.replace("/*MODEL*/", model), encoding="utf-8")


if __name__ == "__main__":
    graph()
    export()
    publish_pdf()
    interactive()
