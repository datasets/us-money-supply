# Fact sheet (for the fact check; excluded from DataHub sync)

```sh
python3 - <<'PY'
import csv
r=list(csv.DictReader(open('data/us-money-supply.csv')))
g=[(float(x['m2_growth_pct']), x['month']) for x in r if x['m2_growth_pct']]
neg=[m for v,m in g if v<0]; print(max(g), min(g), neg[0], neg[-1], len(neg))
print(r[-1], [(x['month'], x['m1']) for x in r if x['month'] in ('2020-04','2020-05')], len(r))
PY
```

Expected: max M2 growth 26.8% (2021-02); min -4.7% (2023-04); negative months 2022-12 to 2024-02 (15), none before. Oct 2026 M2 23,532.8bn (record), growth 5.9%, currency 2,400.7bn. M1 April 2020 4,856.4bn, May 2020 16,312.5bn. 814 months.
