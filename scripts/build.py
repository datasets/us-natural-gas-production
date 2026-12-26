#!/usr/bin/env python3
"""How much natural gas the US produces, by month and by state, and how much is burned off, from the US Energy Information Administration.

pip install xlrd==2.0.1
python3 scripts/build.py            fetch, save in archive/, build data/
python3 scripts/build.py --offline  rebuild from archive/
Then python3 scripts/guard.py ... (see .github/workflows/update.yml) compares with the published version.
"""
import csv, datetime, gzip, re, sys, time, urllib.request
from pathlib import Path
import xlrd
ROOT = Path(__file__).resolve().parent.parent
live = "--offline" not in sys.argv
def workbook(url):
    raw_file = ROOT / "archive" / (url.rsplit("/", 1)[1].lower() + ".gz")
    if live:
        req = urllib.request.Request(url, headers={"User-Agent": "DataHub (+https://datahub.io)"})
        for i in range(5):
            try: raw = urllib.request.urlopen(req, timeout=180).read(); break
            except OSError:
                if i == 4: raise
                time.sleep(15 * (i + 1))
        raw_file.write_bytes(gzip.compress(raw, 9, mtime=0))
    book = xlrd.open_workbook(file_contents=gzip.decompress(raw_file.read_bytes())); s = book.sheet_by_name("Data 1")
    days = [xlrd.xldate_as_datetime(s.cell_value(r, 0), book.datemode).date().isoformat() for r in range(3, s.nrows)]
    out = {}
    for c in range(1, s.ncols):
        h = re.sub(r"\s+", " ", str(s.cell_value(2, c))).strip(); assert h not in out, ("heading twice", h)
        out[h] = {d: s.cell_value(r + 3, c) for r, d in enumerate(days) if s.cell_type(r + 3, c) == xlrd.XL_CELL_NUMBER}
    return days, out
def write(name, rows):
    with open(ROOT / "data" / f"{name}.csv", "w", newline="") as h:
        w = csv.DictWriter(h, list(rows[0]), lineterminator="\n"); w.writeheader(); w.writerows(rows)
import calendar
BASE = "https://www.eia.gov/dnav/ng/xls/"
COLS = {"dry_production_mmcf": ("U.S. Dry Natural Gas Production (MMcf)", "1997-01-01"), "marketed_production_mmcf": ("U.S. Natural Gas Marketed Production (MMcf)", "1973-01-01"),
        "from_wells_mmcf": ("U.S. Natural Gas Gross Withdrawals (MMcf)", "1980-01-01"), "burned_or_released_mmcf": ("U.S. Natural Gas Vented and Flared (MMcf)", "1980-01-01")}
STATES = ("Alaska", "Arkansas", "California", "Colorado", "Kansas", "Louisiana", "Montana", "New Mexico", "North Dakota", "Ohio", "Oklahoma", "Pennsylvania", "Texas", "Utah", "West Virginia", "Wyoming")
SEA = "Federal Offshore--Gulf of America"
first = lambda t: {d[:7] + "-01": v for d, v in t.items()}
n = lambda m: int(m[:4]) * 12 + int(m[5:7])
_, us = workbook(BASE + "NG_PROD_SUM_DC_NUS_MMCF_M.xls"); assert all(h in us for h, _ in COLS.values()), ("row gone or unit changed", list(us))
us = {c: first(us[h]) for c, (h, _) in COLS.items()}; last = max(us["marketed_production_mmcf"])
if live: assert (datetime.date.today() - datetime.date.fromisoformat(last)).days <= 160, ("source has stopped", last)
rows = []
for m in sorted(us["marketed_production_mmcf"]):
    r = {"month": m, "dry_bcf_a_day": ""}
    for c, (_, start) in COLS.items():
        v = us[c].get(m, "")
        if c == "burned_or_released_mmcf": assert v != "" or m < start or n(last) - n(m) < 26, ("hole", c, m)   # comes once a year, long after the rest
        else: assert v != "" or m < start, ("hole", c, m)
        r[c] = "" if v == "" or m < start else str(round(v))
    if r["dry_production_mmcf"]: r["dry_bcf_a_day"] = f"{float(r['dry_production_mmcf']) / 1000 / calendar.monthrange(int(m[:4]), int(m[5:7]))[1]:.2f}"
    f = lambda c: float(r[c] or 0); w, k, d = f("from_wells_mmcf"), f("marketed_production_mmcf"), f("dry_production_mmcf")
    assert 1e6 < k < 8e6 and (not w or w >= k) and (not d or .85 * k < d < k) and f("burned_or_released_mmcf") < .06 * k, ("implausible", r)
    rows.append(r)
assert rows[0]["month"] == "1973-01-01" and len(rows) >= 645 and all(n(b["month"]) - n(a["month"]) == 1 for a, b in zip(rows, rows[1:])), ("months missing", len(rows))
write("monthly", rows)
_, st = workbook(BASE + "NG_PROD_SUM_A_EPG0_VGM_MMCF_M.xls"); by = {}
for h, t in st.items():
    m = re.fullmatch(r"(.+?) Natural Gas Marketed Production \(MMcf\)", h); assert m and m[1] in STATES + (SEA, "U.S."), ("state or unit changed", h); by[m[1]] = first(t)
assert set(by) == {*STATES, SEA, "U.S."}, ("state gone", set(by))
assert all(round(by["U.S."][m]) == round(us["marketed_production_mmcf"][m]) for m in by["U.S."]) and max(by["U.S."]) == last, "the two workbooks are from different releases"
out = []
for m in sorted(by["U.S."]):
    if m < "1997-01-01": continue   # until 1996 the EIA counted federal waters with Louisiana and Texas
    part = {s: by[s][m] for s in (*STATES, SEA) if by[s].get(m, "") != ""}
    if len(part) < 17: missing = {*STATES, SEA} - set(part); print("blank", m, missing); assert m < "2006-01-01", ("state blank", m, missing)
    rest = by["U.S."][m] - sum(part.values()); assert rest > -1000, ("states add up to more than the US", m, rest)
    out += [{"month": m, "area": "Gulf of America, federal waters" if s == SEA else s, "marketed_bcf_a_day": f"{v / 1000 / calendar.monthrange(int(m[:4]), int(m[5:7]))[1]:.3f}", "marketed_production_mmcf": str(round(v))} for s, v in sorted(part.items())]
write("by-state", out)
print(len(rows), "months to", rows[-1], "|", len(out), "state rows")
