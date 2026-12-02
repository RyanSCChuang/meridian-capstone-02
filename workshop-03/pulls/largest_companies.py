"""Turn the saved Firecrawl scrape of the Wikipedia page
"List of largest companies in the United States by revenue" into a CSV of
its first table (the largest public companies).

Input:  workshop-03/data/largest_companies_firecrawl_raw.json
        (Firecrawl firecrawl_scrape result, markdown format, copied as-is)
Output: workshop-03/data/largest_companies.csv

The cell values stay as the page shows them. Only markdown markup is
removed:
  [text](url "title")  -> text
  ![alt](url)          -> alt   (the page's Increase/Decrease arrows, which
                                 carry the sign of revenue growth)
  <br>                 -> a space
Numbers keep their commas and % signs. Nothing is converted or filled in.
"""

import csv
import json
import re
import sys
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data"
RAW = DATA / "largest_companies_firecrawl_raw.json"
OUT = DATA / "largest_companies.csv"

HEADING = "## List of the largest public / publicly traded companies"

IMAGE = re.compile(r"!\[([^\]]*)\]\([^)]*\)")
LINK = re.compile(r"\[([^\]]*)\]\((?:[^()]|\([^)]*\))*\)")
BR = re.compile(r"<br\s*/?>", re.IGNORECASE)


def clean(cell: str) -> str:
    cell = IMAGE.sub(r"\1", cell)
    cell = LINK.sub(r"\1", cell)
    cell = BR.sub(" ", cell)
    return re.sub(r"\s+", " ", cell).strip()


def split_row(line: str) -> list[str]:
    return [clean(c) for c in line.strip().strip("|").split("|")]


def main() -> None:
    markdown = json.loads(RAW.read_text())["markdown"]
    lines = markdown.splitlines()

    try:
        start = lines.index(HEADING)
    except ValueError:
        sys.exit("Heading for the public companies table not found. Nothing saved.")

    # First markdown table after the heading: consecutive lines starting with "|".
    i = start + 1
    while i < len(lines) and not lines[i].startswith("|"):
        i += 1
    table = []
    while i < len(lines) and lines[i].startswith("|"):
        table.append(lines[i])
        i += 1

    if len(table) < 3:
        sys.exit("No table rows found under the heading. Nothing saved.")

    header = split_row(table[0])
    rows = [split_row(line) for line in table[2:]]  # table[1] is the --- row

    bad = [r for r in rows if len(r) != len(header)]
    if bad:
        sys.exit(f"{len(bad)} rows have a different column count than the header. Nothing saved.")

    with OUT.open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)

    print(f"Saved {len(rows)} rows, {len(header)} columns to {OUT.name}")


if __name__ == "__main__":
    main()
