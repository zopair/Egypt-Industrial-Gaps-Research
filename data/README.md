# Datasets

All files are CSV (UTF-8, comma separated, header row). Each row carries `data_status` and, where a judgement or derivation is involved, `confidence` and `source_id`. `source_id` values resolve in `../sources/source_registry.csv`.

| File | Rows | Grain | What it is |
|---|---|---|---|
| `csv/egypt_trade_hs6_series.csv` | 39,153 | HS6 x year x flow | Egypt imports and exports 2020-2024, partner World. Value, net weight, quantity, derived unit value, reporter estimate flags, exact query, access date |
| `csv/egypt_trade_totals.csv` | 5 | year | Import, export and balance totals with HS6 counts, for cross-checking the series |
| `csv/egypt_trade_hs2_aggregates.csv` | 485 | HS2 x year | Chapter roll-up of the series |
| `csv/hs2_chapter_profile_2024.csv` | 97 | HS2 | 2024 chapter profile with family, substitution class and export/import balance |
| `csv/hs6_import_profile_2024.csv` | 906 | HS6 | Every HS6 with 2024 imports of at least USD 10 m: 2020 base (with `BASE_YEAR_MISSING` flag), CAGR, absolute change, export/import ratio, share of imports |
| `csv/import_substitution_candidates.csv` | 147 | HS6 | The screened candidates with substitution logic, screen score and verification status |
| `csv/export_opportunities.csv` | 300 | HS6 | Every HS6 with 2024 exports of at least USD 20 m, with growth and trade balance |
| `csv/partner_concentration_hs6.csv` | see file | HS6 | Import origin concentration (top partners, top-3 share, HHI) for the shortlisted products |
| `csv/factory_capability_verification.csv` | 4 | product | The capability verification stage: producer, verified capacity, status |
| `csv/conversion_matrix.csv` | 2 | product | Conversion inside existing plants, with conversion time, capex status and technical risk |
| `csv/fx_savings_gross_net.csv` | 10 | product | Gross import value from official data, net fields `GAP` with the missing coefficient named |
| `csv/cost_benchmarks.csv` | 11 | benchmark | Electricity, gas and labour benchmarks with period, source and confidence |
| `csv/legal_incentives.csv` | 3 | instrument | Investment Law 72/2017, Customs Law 207/2020, with the status of the text read |
| `csv/bottleneck_register.csv` | 3 | process stage | Verified and unverified administrative bottlenecks |
| `csv/data_gap_register.csv` | 6 | request | Official data requests with holder, channel, format, priority and status |
| `csv/policy_actions.csv` | 6 | action | Each recommendation with owner, cost status, duration and KPI |

| `csv/industrial_capacity_verification.csv` | 147 | HS6 | One row per candidate: producer, proven capacity, utilisation (GAP), product match, raw materials, lines, conversion potential, investment (GAP), time, class A-E, confidence, sources |
| `csv/egyptian_manufacturers.csv` | 18 | manufacturer | Named producers with products, published capacity, HS6 links, operating status and source |
| `csv/import_substitution_verified.csv` | 21 | product | The verified subset: 1 class A and 20 class B |
| `csv/domestic_supply_gaps.csv` | 35 | product | Verified or plausible capability, binding constraint and the evidence still needed |
| `csv/factory_conversion_opportunities.csv` | 14 | product | Class C conversion candidates with technical risk and next step |
| `csv/industrial_export_targets.csv` | 7 | product | Export targets tied to capability, with tariff, demand and origin fields marked GAP |

## Reading rules

1. A row with `data_status = GAP` is a stated absence. Its `notes` says what is missing; it is never a zero.
2. `unit_value_usd_per_kg` is derived and is `ESTIMATE`-grade. It is blank where the reporter supplied no weight.
3. `cagr_2020_2024_pct` is blank where the 2020 record does not exist; `base_year_status` says so. It is never computed from an assumed zero.
4. `screen_score` orders candidates for review. It is not a feasibility score.
5. Import values are `OFFICIAL_REPORTED`. No mirror value is stored in the same column.
