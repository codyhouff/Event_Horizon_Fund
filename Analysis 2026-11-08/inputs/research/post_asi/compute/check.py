"""Verify Note 02 outputs independently with the Python standard library."""
import csv
from math import isclose
from pathlib import Path
import re
from urllib.parse import unquote

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent


def read(name):
    with (HERE / name).open(encoding="utf-8-sig", newline="") as src:
        return list(csv.DictReader(src))


def near(actual, expected):
    assert isclose(float(actual), expected, rel_tol=1e-7, abs_tol=1e-7), (actual, expected)


def numbers(row):
    return {k: float(v) for k, v in row.items() if k != "scenario"}


for doc in [ROOT/"README.md", ROOT/"Compute_after_ASI.md", HERE/"README.md", ROOT/"Compute_lab.html"]:
    text = doc.read_text(encoding="utf-8")
    regex = r'href="([^"]+)"' if doc.suffix == ".html" else r"\]\(([^)]+)\)"
    for url in re.findall(regex, text):
        if not url.startswith(("https:", "#")):
            assert (doc.parent / unquote(url)).is_file(), (doc, url)
note = (ROOT / "Compute_after_ASI.md").read_text(encoding="utf-8")
assert (ROOT / "Compute_after_ASI.pdf").read_bytes().startswith(b"%PDF")
assert "/*MODEL*/" not in (ROOT / "Compute_lab.html").read_text(encoding="utf-8")
companies = read("supplier_tests.csv")
assert len(set(r["ticker"] for r in companies)) == len(companies) == 13
for r in companies:
    assert r["source"] in note and r["starting_evidence"] in note and r["monitor"] in note
capacity = read("chip_capacity.csv")
assert len(capacity) == 10
assert round(int(capacity[-1]["h100_equivalent_capacity_sold"]) /
             int(capacity[0]["h100_equivalent_capacity_sold"]), 1) == 7.6
sites = read("site_cases.csv")
assert len(sites) == 11
for row in sites:
    s = numbers(row)
    hours = s["chips"] * 168 * s["use"] / s["gpuHours"]
    near(s["grossWorkweeks"], hours / 40)
    near(s["netWorkweeks"], hours * (1-s["review"]) / 40)
    avg = s["busyKw"]*s["use"] + s["idleKw"]*(1-s["use"])
    near(s["annualTwh"], s["chips"] * avg * s["pue"] * 8760 / 1e9)
    discount = sum((1 + s["rate"]) ** -n for n in range(1, int(s["life"])+1))
    annual = s["chips"]*(s["installedUsd"]/discount + s["otherUsdPerChipYear"]) + s["annualTwh"]*1e6*s["usdMwh"]
    near(s["usdPerNetHour"], annual / (s["netWorkweeks"]*40*8760/168))
near(sites[0]["netWorkweeks"], 89600)
assert [round(float(sites[i]["usdPerNetHour"]), 2) for i in (0,6,7,8)] == [9.37,9.84,18.42,14.95]
paths = read("fleet_paths.csv")
assert len(paths) == 35
names = set(row["scenario"] for row in paths)
assert len(names) == 7
ends = {}
for name in names:
    rows = [numbers(row) for row in paths if row["scenario"] == name]
    assert [s["year"] for s in rows] == list(range(5))
    previous = 1
    for s in rows:
        t = s["year"]/s["years"]
        need = (s["jobs"]/s["software"]/s["speed"])**t
        keep = previous*(1-s["retire"])
        orders = max(0, need-keep)
        margin = (1-t)*s["startMargin"]+t*s["margin"]
        sales = orders/s["retire"]*(s["price"]*s["share"])**t
        near(s["activeUnits"], need)
        near(s["installedUnits"], max(keep, need))
        near(s["shipmentIndex"], orders/s["retire"])
        near(s["supplierSales"], sales)
        near(s["supplierGrossProfit"], sales*margin/s["startMargin"])
        previous = max(keep, need)
    ends[name] = round(rows[-1]["supplierGrossProfit"], 2)
assert ends["Strong rebound"] == 2.77 and ends["Demand grows but economics weaken"] == .74
print("Verified local links, 13 issuer entries, 10 quarters, 11 site cases and 35 annual fleet rows.")
