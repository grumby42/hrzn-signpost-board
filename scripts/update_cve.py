#!/usr/bin/env python3
"""Refresh CVEs published per calendar year from the NIST NVD API.

Counts CVE records by NVD 'published' date, excluding Rejected records (the 'noRejected'
flag), for the current year and the year before it. Those are the only two years whose
counts still move week to week; earlier years stay as verified in data/series.json.
NVD limits a date query to 120 days, so each year is summed from four windows.

Writes data/live/cve-published.json, which the page, build.py and alerts.mjs merge into
the 'cve-published' series. Run weekly by .github/workflows/refresh.yml.
If NVD cannot be reached, the existing file is left untouched and the script exits 1.
"""
import json
import os
import time
import urllib.parse
import urllib.request
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

API = "https://services.nvd.nist.gov/rest/json/cves/2.0"
OUT = Path(__file__).resolve().parent.parent / "data" / "live" / "cve-published.json"
KEY = os.environ.get("NVD_API_KEY")          # optional; raises NVD's rate limit
PAUSE = 1 if KEY else 7                       # NVD asks for ~6 s between unauthenticated calls


def count(start: date, end: date) -> int:
    """Non-rejected CVEs published from start 00:00 UTC through end 23:59:59.999 UTC."""
    q = urllib.parse.urlencode({
        "pubStartDate": f"{start.isoformat()}T00:00:00.000Z",
        "pubEndDate": f"{end.isoformat()}T23:59:59.999Z",
        "resultsPerPage": 1,
    }) + "&noRejected"
    headers = {"User-Agent": "hrzn-signpost-board (github actions)"}
    if KEY:
        headers["apiKey"] = KEY
    last = None
    for attempt in range(5):
        try:
            with urllib.request.urlopen(urllib.request.Request(f"{API}?{q}", headers=headers), timeout=90) as r:
                n = json.load(r)["totalResults"]
            time.sleep(PAUSE)
            return int(n)
        except Exception as exc:  # noqa: BLE001
            last = exc
            print(f"NVD attempt {attempt + 1} failed for {start}..{end}: {exc}")
            time.sleep(15 * (attempt + 1))
    raise SystemExit(f"Could not reach NVD for {start}..{end}: {last}")


def year_total(year: int, through: date) -> int:
    total, start, stop = 0, date(year, 1, 1), min(date(year, 12, 31), through)
    while start <= stop:
        end = min(start + timedelta(days=118), stop)   # stay under NVD's 120-day limit
        total += count(start, end)
        start = end + timedelta(days=1)
    return total


today = datetime.now(timezone.utc).date()
asof = today - timedelta(days=1)                # last complete UTC day
if asof.year < today.year:                      # 1 January: nothing complete yet this year
    values, partial = {str(asof.year): year_total(asof.year, asof)}, None
else:
    values = {str(y): year_total(y, asof) for y in (today.year - 1, today.year)}
    partial = today.year

prev = json.loads(OUT.read_text(encoding="utf-8")) if OUT.exists() else None
closed = str(today.year - 1)
if prev and closed in values and closed in prev.get("values", {}) and values[closed] < 0.9 * prev["values"][closed]:
    raise SystemExit(f"Refusing to write: {closed} fell from {prev['values'][closed]} to {values[closed]}")

OUT.write_text(json.dumps({
    "series": "cve-published",
    "asof": asof.isoformat(),
    "fetched": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%MZ"),
    "source": API + " (pubStartDate/pubEndDate windows, noRejected)",
    "partial_year": partial,
    "values": values,
}, indent=2) + "\n", encoding="utf-8")
print(f"CVEs published (non-rejected) through {asof}: {values}")
