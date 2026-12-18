# 7. Industrial energy and production cost competitiveness

Benchmarks: `data/csv/cost_benchmarks.csv`. Every row carries its source, date and confidence.

## Electricity

| Benchmark | Value | Period | Source | Status |
|---|---|---|---|---|
| Egypt, industrial tariff (average across industrial levels) | EGP 1.74 to 2.34 per kWh | from August 2024 schedule | secondary reporting of the official schedule | UNVERIFIED_PENDING_PRIMARY, MEDIUM |
| Egypt, low-voltage industries | EGP 2.34 per kWh | from August 2024 schedule | same | UNVERIFIED_PENDING_PRIMARY, MEDIUM |
| Turkey, business electricity | USD 0.135 per kWh | 2023-2026 average | aggregator series | SECONDARY_AGGREGATOR, MEDIUM |
| Morocco, business electricity | USD 0.111 per kWh | 2023-2026 average | aggregator series | SECONDARY_AGGREGATOR, MEDIUM |
| Vietnam, business electricity | USD 0.078 per kWh | 2023-2026 average | aggregator series | SECONDARY_AGGREGATOR, MEDIUM |
| Egypt, converted | approximately USD 0.032 to 0.043 per kWh | 2024 tariff at the 2026-12-18 rate of EGP 54.16/USD | derived | ESTIMATE, LOW |

The Egyptian figure is a tariff for a specific date in Egyptian pounds; the comparators are multi-year dollar averages from an aggregator. Converting a 2024 pound tariff at a 2026 exchange rate compounds two distortions. The comparison is order-of-magnitude only and must not be quoted as a precise cost gap.

The direction it suggests: Egyptian industrial electricity, even after the 2024 increases, appears cheaper in dollar terms than Turkish and Moroccan business rates and broadly comparable to Vietnamese rates. That is the opposite of the common claim that Egyptian industry is energy-disadvantaged, and it is exactly why the primary EgyptERA schedule must be read before anyone repeats either claim.

## Natural gas

Recorded as `GAP`. The Gas Regulatory Authority publishes monthly natural gas price bulletins, and the bulletins from January 2024 to April 2025 are listed on its site, but the values could not be extracted in machine-readable form in this pass. No gas price is stated in this repository. For a fertiliser or petrochemical decision, this is a blocking gap, because gas is the dominant input cost in both.

## Labour

| Benchmark | Value | Period | Source | Status |
|---|---|---|---|---|
| Egypt, private sector minimum wage | EGP 7,000 per month | effective 1 March 2025 | Ministry of Planning and Economic Development | OFFICIAL_REPORTED, HIGH |
| Turkey, minimum wage | net TRY 22,104.67; gross TRY 26,005.50 per month | 2025 | Turkish Ministry of Labour and Social Security | OFFICIAL_REPORTED, HIGH |
| Morocco, minimum wage | not recorded | 2025 | source refused automated retrieval | GAP |
| Vietnam, minimum wage | not recorded | 2025 | not retrieved | GAP |

At the 2026-12-18 market rates, the Egyptian minimum wage is roughly USD 129 per month and the Turkish net minimum wage roughly USD 430. Both conversions are `ESTIMATE` and mix a 2025 policy value with a 2026 exchange rate.

A minimum wage is not a labour cost. Employer social contributions, productivity per worker, absenteeism and skills mix decide actual unit labour cost. None of those are in this repository, and no unit labour cost comparison is made.

## What a competitiveness conclusion needs

1. The primary EgyptERA tariff table and the industrial gas price bulletins (blocking).
2. Electricity intensity per product for the shortlisted chains: copper refining, steel, cement, petrochemicals (GAP).
3. Logistics cost per container to the main destination markets (GAP; the World Bank LPI gives a country-level perception score, not a cost).
4. Effective tax and incentive treatment per project type (partial, see report 8).

Until 1 and 2 exist, any statement that Egypt is or is not competitive on production cost is a claim without evidence. This report deliberately stops short of it.
