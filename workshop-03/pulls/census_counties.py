"""Pull total population and median household income for every California
county from the most recent ACS 5-year dataset on the Census Data API.

Output: workshop-03/data/census_counties.csv

Variables (ACS detailed tables, estimates):
  B01003_001E  Total population
  B19013_001E  Median household income in the past 12 months (inflation-adjusted dollars)

The key is read from CENSUS_API_KEY in the repo-root .env and never printed.
"""

import csv
import datetime
import os
import sys
from pathlib import Path

import requests
from dotenv import load_dotenv

REPO_ROOT = Path(__file__).resolve().parents[2]
OUT_PATH = REPO_ROOT / "workshop-03" / "data" / "census_counties.csv"

BASE = "https://api.census.gov/data"
DATASET = "acs/acs5"
GET_VARS = ["NAME", "B01003_001E", "B19013_001E"]
FOR = "county:*"
IN = "state:06"  # California


def latest_acs5_year() -> int:
    """Return the newest year whose ACS 5-year dataset the API serves.

    Probes the dataset's metadata endpoint (no key needed) from the current
    year downward and stops at the first one that exists.
    """
    this_year = datetime.date.today().year
    for year in range(this_year, this_year - 6, -1):
        r = requests.get(f"{BASE}/{year}/{DATASET}", timeout=30)
        if r.status_code == 200:
            return year
    sys.exit("No ACS 5-year dataset found in the last six years.")


def build_url(year: int, key: str) -> str:
    """Build the request address in plain characters."""
    return (
        f"{BASE}/{year}/{DATASET}"
        f"?get={','.join(GET_VARS)}&for={FOR}&in={IN}&key={key}"
    )


def main() -> None:
    load_dotenv(REPO_ROOT / ".env")
    key = os.environ.get("CENSUS_API_KEY")
    if not key:
        sys.exit("CENSUS_API_KEY is not set in .env. Nothing was pulled.")

    year = latest_acs5_year()
    print("Request:", build_url(year, "KEY"))

    r = requests.get(build_url(year, key), timeout=60)
    if r.status_code != 200:
        # Don't echo the response URL; it contains the key.
        sys.exit(f"Census API returned HTTP {r.status_code}: {r.text[:300]}")

    rows = r.json()
    header, data = rows[0], rows[1:]
    if not data:
        sys.exit("Census API returned a header but no rows. Nothing saved.")

    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    with OUT_PATH.open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["year"] + header)
        for row in data:
            w.writerow([year] + row)

    print(f"Dataset: ACS 5-year {year - 4}-{year} ({BASE}/{year}/{DATASET})")
    print(f"Saved {len(data)} rows to {OUT_PATH.relative_to(REPO_ROOT)}")


if __name__ == "__main__":
    main()
