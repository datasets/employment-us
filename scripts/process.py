"""Refresh the annual averages of the US labour force (BLS Current Population Survey, table A-1 of
"Employment and Earnings": cpsaat01).

archive/aat1.csv holds BLS's published table (to 2025, as captured from cpsaat01). Later years are computed
from the BLS public data API (v1, no key) as BLS computes them: each level is the mean of the year's monthly not-seasonally-adjusted
estimates, in thousands, and each percentage is worked out from those mean levels. October 2025 has no
estimate (the household survey was not run during the federal shutdown), so 2025 averages 11 months, as in
BLS's own table. A year is included once its December estimate is out, and only with all its months. Because the API's monthly estimates are
rounded to thousands, a computed level can differ from BLS's printed annual average by 1 thousand.

Run: python3 scripts/process.py   (standard library only)
"""
import csv
import datetime
import json
import urllib.request
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
API = "https://api.bls.gov/publicAPI/v1/timeseries/data/"
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
# Months with no estimate at all; any other gap stops the build rather than averaging fewer months
NO_SURVEY = {(2025, "M10")}  # federal government shutdown
SERIES = {"population": "LNU00000000", "labor_force": "LNU01000000", "employed_total": "LNU02000000",
          "agriculture": "LNU02034560", "unemployed": "LNU03000000", "not_in_labor": "LNU05000000"}


def fetch(start, end):
    body = json.dumps({"seriesid": list(SERIES.values()), "startyear": str(start), "endyear": str(end)}).encode()
    req = urllib.request.Request(API, data=body, headers={"User-Agent": UA, "Content-Type": "application/json"})
    d = json.load(urllib.request.urlopen(req, timeout=120))
    if d["status"] != "REQUEST_SUCCEEDED":
        raise SystemExit(f"BLS API: {d['status']} {d.get('message')}")
    return d["Results"]["series"]


def r0(x):
    return str(Decimal(str(x)).quantize(Decimal("1"), rounding=ROUND_HALF_UP))


def r1(x):
    return str(Decimal(str(x)).quantize(Decimal("0.1"), rounding=ROUND_HALF_UP))


def main():
    with open(ROOT / "archive" / "aat1.csv", newline="") as f:
        hist = list(csv.reader(f))
    header, hist = hist[0], hist[1:]
    first = int(hist[-1][0]) + 1
    monthly = {}  # (name, year) -> {month: value}
    ids = {v: k for k, v in SERIES.items()}
    this_year = datetime.date.today().year
    for start in range(first, this_year + 1, 10):  # v1 serves at most 10 years per request
        for s in fetch(start, min(start + 9, this_year)):
            for x in s["data"]:
                if x["period"].startswith("M") and x["period"] != "M13" and x["value"] != "-":
                    monthly.setdefault((ids[s["seriesID"]], int(x["year"])), {})[x["period"]] = float(x["value"])
    rows = []
    for y in range(first, this_year + 1):
        if any("M12" not in monthly.get((n, y), {}) for n in SERIES):
            continue
        expected = {f"M{m:02d}" for m in range(1, 13)} - {p for (yy, p) in NO_SURVEY if yy == y}
        for n in SERIES:
            if set(monthly[(n, y)]) != expected:
                raise SystemExit(f"{n} {y}: months {sorted(set(monthly[(n, y)]) ^ expected)} missing or unexpected")
        a = {n: sum(monthly[(n, y)].values()) / len(monthly[(n, y)]) for n in SERIES}
        rows.append([str(y), r0(a["population"]), r0(a["labor_force"]), r1(100 * a["labor_force"] / a["population"]),
                     r0(a["employed_total"]), r1(100 * a["employed_total"] / a["population"]), r0(a["agriculture"]),
                     r0(a["employed_total"] - a["agriculture"]), r0(a["unemployed"]),
                     r1(100 * a["unemployed"] / a["labor_force"]), r0(a["not_in_labor"]), "computed from BLS API monthly estimates"])
    with open(ROOT / "data" / "aat1.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        w.writerows(hist + rows)
    print(f"{len(hist)} published years to {hist[-1][0]}; {len(rows)} computed from the BLS API" + (f" to {rows[-1][0]}" if rows else ""))


if __name__ == "__main__":
    main()
