<a className="gh-badge" href="https://datahub.io/core/employment-us"><img src="https://badgen.net/badge/icon/View%20on%20datahub.io/orange?icon=https://datahub.io/datahub-cube-badge-icon.svg&label&scale=1.25" alt="badge" /></a>

US unemployment averaged close to 10% a year in the early 1980s and again in 2010, after falling to about 1% during the Second World War; in 2025 it averaged 4.3%. The data gives yearly figures since 1941 for the US population, labour force, employment and unemployment, from the Bureau of Labor Statistics. Official title: *Employment status of the civilian noninstitutional population, 1940 to date*.

Updated annually: a GitHub Actions job checks the BLS public data API every month and adds a year once its December figures are out (2026 in January 2027). Years from 2026 on are computed from the monthly estimates as BLS computes its annual averages, so a level can differ from BLS's printed table by 1 thousand; earlier years are BLS's published table.

## What stands out

- **Averaged over a year, unemployment has twice come close to 10% since the war**: 9.7% in 1982 and 9.6% in 2010. Single months went higher: 10.8% in late 1982 and 14.8% in April 2020. Its low was 1.2% in 1944.
- **The pandemic more than doubled it in a year**, from 3.7% in 2019 to 8.1% in 2020; by 2022 it was back to 3.6%.
- **A smaller share of Americans is in the labour force than in 2000**: 67.1% of those aged 16 and over then, the peak it held from 1997, and 62.4% in 2025. The number still grew, from 143 million to 171 million.

## Data

**1947 appears twice.** Up to 1947 the figures cover people aged 14 and over; the second 1947 row and every later year cover those aged 16 and over, so levels before and after are not strictly comparable.

Numbers are in thousands. 2025 averages 11 months: there was no household survey in October 2025, during the federal government shutdown.

US employment and unemployment since 1941, from the [USA Bureau of Labor Statistics Employment Related Data][faq]

[faq]: https://www.bls.gov/


## Source and licence

US Bureau of Labor Statistics, Current Population Survey: [Employment status of the civilian noninstitutional population, 1940 to date](https://www.bls.gov/cps/cpsaat01.htm) (table A-1), and for years after 2025 the [BLS public data API](https://www.bls.gov/developers/). A work of the US federal government, in the public domain in the US, and so is this package. Please credit the Bureau of Labor Statistics.
