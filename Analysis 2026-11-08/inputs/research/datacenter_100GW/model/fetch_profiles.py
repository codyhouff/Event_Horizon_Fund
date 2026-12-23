"""Optional refresh of public EIA-930 rows. Nothing in the study needs a live connection."""
import io
from pathlib import Path
import requests
import pandas as pd

ROOT = Path(__file__).resolve().parent
AREA = ["ERCO", "SWPP", "MISO", "PJM"]
COLS = ["Balancing Authority", "UTC Time at End of Hour",
        "Net Generation (MW) from Wind without Integrated Battery Storage",
        "Net Generation (MW) from Solar without Integrated Battery Storage"]


def collect():
    frames = []
    for half in ("Jan_Jun", "Jul_Dec"):
        url = "https://www.eia.gov/electricity/gridmonitor/sixMonthFiles/EIA930_BALANCE_2025_" + half + ".csv"
        result = requests.get(url, timeout=115)
        result.raise_for_status()
        table = pd.read_csv(io.BytesIO(result.content), usecols=COLS, thousands=",", low_memory=False)
        frame = table.loc[table[COLS[0]].isin(AREA), COLS].copy()
        frame.columns = ["region", "utc_end", "wind_mw", "solar_mw"]
        print(half, len(result.content), frame.groupby("region").size().to_dict(), frame.head(1))
        frames.append(frame)
    all_rows = pd.concat(frames, ignore_index=True)
    all_rows["utc_end"] = pd.to_datetime(all_rows.utc_end)
    all_rows = all_rows.sort_values(["region", "utc_end"])
    for region in AREA:
        part = all_rows[all_rows.region == region]
        print(region, len(part), part.utc_end.min(), part.utc_end.max(), "missing", part.isna().sum().to_dict(),
              "duplicates", part.utc_end.duplicated().sum())
    all_rows.to_csv(ROOT / "eia_hourly.csv", index=False, lineterminator="\n", date_format="%Y-%m-%dT%H:%MZ")


if __name__ == "__main__":
    collect()
