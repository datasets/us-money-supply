The amount of money in the US economy, M1 and M2, every month since 1959, from the Federal Reserve. M2 grew 27% in the year to February 2021, then shrank on a year earlier for 15 months from December 2022, the only year-on-year falls since 1959; it stands at a record $23.5 trillion. Updated monthly.

## What stands out

- **The pandemic flood.** M2 grew 26.8% in the year to February 2021, the fastest in the series, as pandemic relief and Federal Reserve bond buying poured money into bank accounts.
- **Then the first fall.** M2 shrank on a year earlier for 15 months, December 2022 to February 2024, by as much as 4.7% in April 2023, as the Fed raised interest rates and shrank its balance sheet. It had not fallen year on year at any point since 1959.
- **A record again.** M2 was $23.5 trillion in October 2026, 5.9% more than a year earlier; currency held by the public was $2.4 trillion.

## Data

### data/us-money-supply.csv

One row per month from January 1959 (814 months): M1, M2 and currency held by the public, seasonally adjusted, M1 and M2 not seasonally adjusted, in billions of dollars, and M2's change on a year earlier.

## Caveats

- **M1 changed definition in May 2020.** The Fed moved savings deposits into M1, so M1 jumped from $4.9 trillion in April to $16.3 trillion in May 2020; M1 before and after is not comparable. M2 was not affected.
- **Nominal dollars.** Figures are not adjusted for inflation.
- **Revisions.** Recent months and seasonal factors are revised.

## Source and licence

Source: Board of Governors of the Federal Reserve System, H.6 Money Stock Measures, from the Data Download Program (https://www.federalreserve.gov/datadownload/), downloaded 19 December 2026.

Licence: public domain, a work of the US federal government. Please credit the Federal Reserve Board.

## Upkeep

Updated monthly: a GitHub Actions workflow (`.github/workflows/update.yml`) re-fetches the H.6 release on the 1st of each month, rebuilds the CSV and commits it after the data gate passes.
