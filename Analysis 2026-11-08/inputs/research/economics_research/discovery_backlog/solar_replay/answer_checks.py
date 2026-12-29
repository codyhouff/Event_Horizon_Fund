"""Reproduce the comparisons in Main_research_questions_answered.md.

Run python answer_checks.py to read the saved grid and scenarios (standard library).
Add --replay to independently regenerate and compare all saved cases in memory
using replay.py (NumPy required). Neither mode changes the simulation files.
"""
import argparse
import csv
from itertools import product
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
AXES = ((3, 5, 10, 20), (4, 8), (0, 1, 3), (25, 60, 100), (0, 1), (0, 1))


def report(grid, cases):
    # With cash allowed, reassign rights while preserving the combined bid.
    one = cases["One rival"]
    n = float(one["outside"])
    v = float(one["rights"]) / 0.40 / n
    price = float(one["gross_price"]) / n
    print("Q3. Gross price per attempt, value per attempt, break-even rights share:",
          price, v, price / v)
    for rights, kept in ((0.40, 0.50), (0.50, 0.40)):
        cash = rights * v - price
        print("Rights, retained, cash to lab, net lab payoff per attempt:",
              rights, kept, cash, kept * v + cash)
        assert abs(kept * v + cash - (0.90 * v - price)) < 1e-7

    # Hold every other setting fixed, allowing cash in both arms of each pair.
    for axis, lo, hi in ((0, 3, 20), (2, 0, 3), (1, 4, 8)):
        dimensions = list(AXES)
        dimensions[axis] = (lo,)
        dimensions[-1] = (0,)
        pairs = []
        for key in product(*dimensions):
            other = key[:axis] + (hi,) + key[axis + 1:]
            x, y = (grid[k]["net_cash_per_outside"] for k in (key, other))
            assert x is not None and y is not None
            pairs.append((x, y))
        print("Q3-4.", ("Head start", "Outside slots", "Rivals")[axis], lo, "to", hi,
              "pairs:", len(pairs), "receive to pay:", sum(x > 0 > y for x, y in pairs),
              "pay to receive:", sum(x < 0 < y for x, y in pairs))

    for rivals in AXES[2]:
        ref = grid[20, 4, rivals, 60, 0, 0]
        line = grid[20, 4, rivals, 60, 1, 0]
        print("Q4, Q7. Rivals, lab attempts, cash per attempt, value of new line:",
              rivals, ref["outside"], ref["net_cash_per_outside"],
              line["decision_payoff"] - ref["decision_payoff"])
    for limit in (1, 0):
        row = grid[20, 4, 1, 60, 0, limit]
        print("Q4. Cash restricted:", bool(limit), "lab, rival, total, years early:",
              row["outside"], row["rival_slots"], row["total_slots_used"],
              row["mean_years_early"])
    for lead, slots in product(*AXES[:2]):
        row = grid[lead, slots, 1, 60, 0, 0]
        print("Q7. Lead, slots, years early, payoff:", lead, slots,
              row["mean_years_early"], row["decision_payoff"])

    for metric in ("mean_years_early", "decision_payoff"):
        diffs = []
        wins = 0
        for rest in product(*AXES[2:]):
            a, b, c, d = [grid[(lead, slots) + rest][metric]
                          for lead, slots in ((3, 4), (20, 4), (3, 8), (20, 8))]
            wins += c > b
            diffs.append((d - c) - (b - a))
        # Each source mean is rounded to six decimal places.
        print("Q7.", metric, "3/8 beats 20/4:", wins, "of", len(diffs),
              "interaction positive, indistinguishable at saved precision, negative:",
              sum(x > 2e-6 for x in diffs), sum(abs(x) <= 2e-6 for x in diffs),
              sum(x < -2e-6 for x in diffs))


def verify(grid, cases):
    from replay import CASES, Case, simulate, test_auction

    def check(case, expected):
        row, annual, *_ = simulate(case)
        for key, value in expected.items():
            if key in ("available", "low", "high"):
                assert [round(a[key], 3) for a in annual] == value, (case, key)
            elif key == "case":
                assert row[key] == value
            elif value in (None, ""):
                assert row[key] is None
            else:
                assert abs(row[key] - float(value)) < 1e-6, (case, key)

    test_auction()
    assert set(cases) == {c.name for c in CASES}
    for case in CASES:
        check(case, cases[case.name])
    for (lead, slots, rivals, p, build, limit), expected in grid.items():
        check(Case("check", lead=lead, outside=slots, rivals=rivals, feasible=p / 100,
                   add_year=2009 if build else 0, extra=4 * build, rights_only=bool(limit)),
              expected)
    print(f"Reproduced {len(cases)} named cases and {len(grid)} grid settings.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--replay", action="store_true", help="Regenerate in memory")
    args = parser.parse_args()
    saved = json.loads((ROOT / "grid.json").read_text(encoding="utf-8"))
    results = {tuple(map(int, k.split("-"))): v for k, v in saved["results"].items()}
    with (ROOT / "scenarios.csv").open(encoding="utf-8", newline="") as f:
        scenarios = {r["case"]: r for r in csv.DictReader(f)}
    assert len(results) == 312 and saved["count"] == 1000
    report(results, scenarios)
    if args.replay:
        verify(results, scenarios)
