"""Build data/us-money-supply.csv from the Federal Reserve's H.6 release (archive/raw/h6.zip).
    python3 scripts/build.py        (standard library only; run scripts/fetch.sh first)

Monthly M1, M2 and currency in circulation, seasonally adjusted (and M1, M2 not adjusted), billions of dollars,
with M2's change on the same month a year earlier. Series appear in several groups of the release; the first
occurrence of each is used. Stops if a series is missing or months disagree between series.
"""
import csv, pathlib, re, zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
SERIES = {"M1.M": "m1", "M2.M": "m2", "MCU.M": "currency", "M1_N.M": "m1_nsa", "M2_N.M": "m2_nsa"}


def fail(msg):
    raise SystemExit(f"build: {msg}")


xml = zipfile.ZipFile(ROOT / "archive" / "raw" / "h6.zip").read("H6_data.xml").decode("utf-8")
data = {}
for m in re.finditer(r'<kf:Series [^>]*SERIES_NAME="([^"]+)"[^>]*>(.*?)</kf:Series>', xml, re.S):
    if m.group(1) in SERIES and SERIES[m.group(1)] not in data:
        data[SERIES[m.group(1)]] = {d[:7]: v for s, v, d in re.findall(r'OBS_STATUS="([^"]*)" OBS_VALUE="([^"]*)" TIME_PERIOD="([^"]*)"', m.group(2)) if s == "A"}
if set(data) != set(SERIES.values()):
    fail(f"missing series {set(SERIES.values()) - set(data)}")
months = sorted(data["m2"])
if any(sorted(v) != months for v in data.values()):
    fail("series cover different months")
rows = []
for mo in months:
    prev = f"{int(mo[:4]) - 1}{mo[4:]}"
    yoy = f"{100 * (float(data['m2'][mo]) / float(data['m2'][prev]) - 1):.1f}" if prev in data["m2"] else ""
    rows.append({"month": mo, "m1": data["m1"][mo], "m2": data["m2"][mo], "currency": data["currency"][mo], "m2_growth_pct": yoy,
                 "m1_nsa": data["m1_nsa"][mo], "m2_nsa": data["m2_nsa"][mo]})
with open(ROOT / "data" / "us-money-supply.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
    w.writeheader()
    w.writerows(rows)
print(f"data/us-money-supply.csv: {len(rows)} months, {months[0]} to {months[-1]}")
