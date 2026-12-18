# Citations

Every source used, with the exact form in which it was used. Full machine-readable registry: `source_registry.csv`. Access date for all sources: 2026-12-18.

## Trade data

- **SRC-001 / SRC-002 — UN Comtrade public preview API.** `https://comtradeapi.un.org/public/v1/preview/C/A/HS` with `reporterCode=818&partnerCode=0&flowCode=M|X&period=<year>&aggrLevel=6&includeDesc=true&cmdCode=<HS6 batch>`. Used for every import and export value in this repository. Anonymous endpoint: 500-row cap per response, rate-limited, retrieved in HS6 code batches.
- **SRC-003 — UN Comtrade HS classification reference.** `https://comtradeapi.un.org/files/v1/app/reference/HS.json`. 8,262 nodes, 6,897 HS6 codes, used only to enumerate codes for batching.
- **SRC-004 — ITC Trade Map / Market Access Map.** `https://www.trademap.org`. Not used: requires registration. Recorded as a gap.

## Cost benchmarks

- **SRC-010 — Enterprise AM, electricity tariff change report.** Industrial tariff EGP 1.74-2.34/kWh and low-voltage industry EGP 2.34/kWh from the August 2024 schedule. Secondary reporting of the official schedule; the primary table is published by EgyptERA and must replace it.
- **SRC-011 — GlobalPetrolPrices, business electricity prices.** `https://www.globalpetrolprices.com/electricity_prices/`. Turkey USD 0.135/kWh, Morocco USD 0.111, Vietnam USD 0.078, 2023-2026 average. Aggregator.
- **SRC-012 — Open Exchange Rates API.** `https://open.er-api.com/v6/latest/USD`, retrieved 2026-12-18 00:02 UTC: USD/EGP 54.156937, USD/TRY 51.387427, USD/MAD 10.322364, USD/VND 26071.966311. Used only for `ESTIMATE`-grade conversions.
- **SRC-013 — Ministry of Planning and Economic Development, National Wages Council.** `https://mped.gov.eg/singlenews?id=6009`, 9 February 2025: private sector minimum wage EGP 7,000/month from 1 March 2025; periodic increment at least 3% of the insurance wage and not less than EGP 250/month.
- **SRC-014 — Republic of Turkey, Ministry of Labour and Social Security.** 2025 minimum wage table: gross TRY 26,005.50, net TRY 22,104.67.
- **SRC-015 / SRC-016 — Morocco and Vietnam minimum wages.** Not retrieved (HTTP 403 and not retrieved respectively). Recorded as `GAP`.
- **SRC-017 — Gas Regulatory Authority (Egypt).** Monthly natural gas price bulletins, January 2024 to April 2025 listed. Values not machine-readable in this pass; recorded as `GAP`.

## Legal and institutional

- **SRC-020 — Investment Law No. 72 of 2017, guidance documents.** GAFI and IDA. Article 11 recorded as a partial secondary summary only: additional deduction for projects established in accordance with the investment map, not exceeding 80% of paid-up capital at activity start, incentive period not exceeding seven years. Amended by Law No. 160 of 2023. The Official Gazette text must be read before citing percentages.
- **SRC-021 — Egyptian Customs Authority, Advance Cargo Information.** `https://customs.gov.eg/Services/ACI`. ACI established under Article 39 of Customs Law No. 207 of 2020; mandatory for sea shipments from 1 October 2021; Minister of Finance decisions 38/2021 and 222/2021 govern procedure.
- **SRC-022 — Al Borsa, export support programme reporting.** New programme from July 2024 with local value added as the main criterion. No decree retrieved; recorded as `UNVERIFIED`.

## Producer disclosures

- **SRC-030 — Ezz Steel, Suez steelmaking plant.** `https://www.ezzsteel.com/ezz-steel-plants/suez-steelmaking-plant`. DRI 1.9 Mt/yr; electric arc furnace steel 2.8 Mt/yr; combined long and flat output 2.3 Mt/yr; rebar 1.1 Mt; hot rolled coil 1.2 Mt.
- **SRC-031 — SIDPEC plant page.** `https://www.sidpec.com/PageDetails.aspx?MenuDID=55&MenuID=54`. Ethylene plant 300,000 t/yr, ethane/propane feed.
- **SRC-032 — Elsewedy Electric, metals.** Copper rod production by Elsewedy United Metals. Cathode refining not verified.
- **SRC-033 — IndexBox market report listing (PTA).** Used only as a lead; paywalled, no capacity evidence.

## What is not cited, and why

No tariff line, no investment incentive percentage, no clearance-time figure, no industrial gas price, no Moroccan or Vietnamese wage, and no employment or productivity statistic is cited, because none was retrieved from a source that states it. Each is recorded as `GAP` in the relevant register with the institution that holds it.
