"""Rebuild the offline post-ASI sensitivity tables from the dated local snapshot."""
import csv
from datetime import date
from itertools import product
from pathlib import Path

HERE = Path(__file__).resolve().parent
END = date(2030, 12, 31)
RATE = 0.12
TAX = 0.20
MULTIPLES = (20, 25, 30)


def load_companies():
    with (HERE / "company_inputs.csv").open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    assert len(set(r["ticker"] for r in rows)) == len(rows)
    return rows


def save(name, data):
    rows = list(data)
    with (HERE / name).open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def hurdle(row):
    years = (END - date.fromisoformat(row["price_date"])).days / 365.25
    price = float(row["closing_price_usd"])
    target = price * (1 + RATE) ** years
    reported = float(row["trailing_diluted_eps"])
    proxy = float(row["ebt_ex_unusual_usd_m"]) * (1 - TAX) / float(row["diluted_shares_m"])
    assert min(price, years, proxy, reported) > 0
    result = dict(ticker=row["ticker"], price_date=row["price_date"], close_usd=price,
                  end_date=END.isoformat(), price_return_pct=RATE * 100, tax_proxy_pct=TAX * 100,
                  end_price_required_usd=round(target, 4), reported_eps_usd=reported,
                  proxy_eps_usd=round(proxy, 5))
    for pe in MULTIPLES:
        required = target / pe
        result[f"required_eps_usd_{pe}x"] = round(required, 5)
        for key, base in [("reported", reported), ("proxy", proxy)]:
            growth = (required / base) ** (1 / years) - 1
            assert abs(pe * base * (1 + growth) ** years - target) < 1e-6
            result[f"{key}_eps_cagr_pct_{pe}x"] = round(growth * 100, 4)
    return result


def inference():
    for jobs, software, hardware, price in product((3, 10, 15), (2, 4, 8), (1, 2), (0.8, 1)):
        fleet = jobs / (software * hardware)
        breakeven = software * hardware / price
        assert abs(fleet * price - jobs / breakeven) < 1e-9
        yield dict(completed_jobs_x=jobs, software_efficiency_x=software,
                   hardware_throughput_x=hardware, equipment_price_x=price,
                   fleet_units_x=round(fleet, 5), fleet_replacement_value_x=round(fleet * price, 5),
                   break_even_jobs_x=round(breakeven, 5))


def delivery():
    # A sequential project. The faster work has to finish before the rest can begin.
    for share, speed, rest in product((0.2, 0.6, 0.9), (2, 10, 100), (1, 2)):
        duration = share / speed + (1 - share) / rest
        assert 0 < duration <= 1
        yield dict(design_share_pct=round(100 * share), design_speed_x=speed,
                   remaining_steps_speed_x=rest, original_months=12,
                   new_months=round(12 * duration, 4), overall_speed_x=round(1 / duration, 5))


if __name__ == "__main__":
    save("valuation_hurdles.csv", map(hurdle, load_companies()))
    save("inference_scenarios.csv", inference())
    save("delivery_scenarios.csv", delivery())
