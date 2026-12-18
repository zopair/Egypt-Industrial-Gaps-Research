# Egypt Industrial Gaps Research

**Research initiative and compilation: Aly Hussein Zopair** (علي حسين زبير — ALY HUSSEIN ZOPAIR).
Original analysis, scoring, registers and policy design are the compiler's own work. Third-party data remains the property of its original source and is cited by source id, URL and access date.

An evidence base on Egypt's industrial import dependence, substitution capacity, export opportunity, production cost competitiveness and policy convertibility, built to support a policy paper for the Egyptian Ministry of Industry.

## What this repository is, and what it is not

- It is **traceable**: every figure carries a reference year, a `data_status`, a `confidence` level and a source id with the exact query and access date (2026-12-18).
- It is **not** a complete national industrial census. Where evidence does not exist in accessible public sources, the row says `GAP` and names the institution that holds the data and the request that would close it.
- No import value, tariff, wage, shipping cost, factory capacity or investment figure is invented. No URL and no legal provision is fabricated.
- Egypt's officially reported data and mirror (partner-reported) data are kept in separate fields and never mixed.
- **Import size is never treated as a gap.** Screening and capability verification are two separate stages with two separate datasets.

## Data status vocabulary

| Label | Meaning |
|---|---|
| `OFFICIAL_REPORTED` | Egypt official customs data as published by UN Comtrade, no analytical adjustment |
| `MIRROR_REPORTED` | Partner-country reported trade with Egypt, used only where Egypt did not report |
| `COMPANY_REPORTED` | A producer's disclosure about its own capacity |
| `SECONDARY_AGGREGATOR` | Third-party price series used for cross-country comparison only |
| `ESTIMATE` | Derived or modelled value; never placed in an official-value field |
| `PROJECTION` | Forward-looking value under a stated assumption |
| `UNVERIFIED` / `UNVERIFIED_PARTIAL` | Claim in circulation that could not be confirmed against a primary source |
| `GAP` | Evidence does not exist in accessible sources; holder and request recorded |
| `ANALYST_CLASSIFICATION` | The compiler's judgement from a stated textual basis |

## Headline coverage

| Flow | Years | HS6 codes per year | Status |
|---|---|---|---|
| Imports (Egypt, partner World) | 2020, 2021, 2022, 2023, 2024 | 4,492 – 4,707 | OFFICIAL_REPORTED |
| Exports (Egypt, partner World) | 2020, 2021, 2022, 2023, 2024 | 3,070 – 3,338 | OFFICIAL_REPORTED |

Source: UN Comtrade public preview API, reporter 818, partner 0, HS 6-digit, access date 2026-12-18. Both flows are complete for 2020-2024: 39,153 rows in total.

## Headline results

- Imports 2024: **USD 94.70 bn**; exports **USD 44.85 bn**; goods deficit **USD 49.85 bn**, the widest of the five years.
- Export series: USD 29.32 bn (2020), 43.64 (2021), 52.12 (2022), 42.55 (2023), 44.85 (2024).
- **147** screened import-substitution candidates worth **USD 27.5 bn (29.0% of 2024 imports)**, of which **1** product is class A (product form matched) and **20** are class B (partial or specification-limited domestic capability).
- **300** export lines above USD 20 m, with the sustained industrial growth clusters identified.
- **9** government data-request documents in Arabic and English; **6** policy actions with owner, cost status, duration and KPI.

## Repository map

```
data/csv/      egypt_trade_hs6_series.csv (39,153 rows), totals, chapter and HS6 profiles,
               import_substitution_candidates.csv, export_opportunities.csv,
               partner_concentration_hs6.csv, factory_capability_verification.csv,
               conversion_matrix.csv, fx_savings_gross_net.csv, cost_benchmarks.csv,
               legal_incentives.csv, bottleneck_register.csv, data_gap_register.csv,
               policy_actions.csv
data/json/     dataset metadata and FX reference
reports/       01-18 analytical reports (see reports/README.md)
policy_paper/  ministerial brief EN/AR, detailed paper EN/AR, phase findings EN/AR, zero-budget reform agenda
sources/       source registry (32 referenced source IDs), data quality register
methodology/   methodology, scoring model, limitations
schemas/       JSON schemas for the trade series and every register
scripts/       validate_datasets.py (run locally; GitHub Actions billing is stopped)
```

## Validation

`python3 scripts/validate_datasets.py` runs locally and prints locally measured results, saved in `validation_output.txt`:

- 39,153 trade rows, 0 duplicate (hs6, year, flow) keys, 0 malformed HS6 codes, 0 rows without provenance. These checks establish internal consistency and traceability, not independent truth of the underlying customs declarations.
- Series sums match the repository's published totals exactly for every import year (0.0000% difference). This is an internal reconciliation; no independent mirror-data reconciliation or audit against Egyptian Customs records has been completed.
- 147 candidates, 0 classified as primary commodities (the screen excludes them by design).
- All registers: 0 duplicate ids, and every `GAP` row carries a note naming what is missing.
- Every `SRC-` id referenced by any dataset exists in the source registry.

## Phase 2: capacity verification programme

Phase 2 corrects phase 1 in public (`CORRECTIONS.md`) and adds the verification layer:

| File | Content |
|---|---|
| `data/csv/industrial_capacity_verification.csv` | All 147 candidates, one row each, class A-E with producer, proven capacity, product-match assessment, raw materials, lines, conversion potential, time, confidence and source |
| `data/csv/egyptian_manufacturers.csv` | 18 named manufacturers with products, published capacity, HS6 links and source |
| `data/csv/import_substitution_verified.csv` | 21 products with evidenced domestic capability (1 class A, 20 class B); B does not mean exact specification or volume fully proven |
| `data/csv/domestic_supply_gaps.csv` | 35 products with a verified or plausible capability, the constraint and the evidence needed |
| `data/csv/factory_conversion_opportunities.csv` | 14 products where a line type exists in Egypt and conversion is plausible |
| `data/csv/industrial_export_targets.csv` | Export targets tied to verified capability, with every tariff and demand field marked GAP until an official reference exists |
| `reports/14`, `15`, `16` | Verification, conversion opportunities, verified substitution |
| `policy_paper/EGYPT_INDUSTRIAL_DATA_REQUEST_FRAMEWORK_EN.md` / `_AR.md` | Nine ready-to-send government data requests |
| `policy_paper/PHASE_2_EXECUTIVE_FINDINGS_AR.md` | Arabic executive findings |

Verification result: **class A 1, class B 20, class C 14, class D 34, class E 78**. Phase 1 claimed 2 verified products; under product-match review one of those claims (HS 720719 via Ezz Steel) failed and was replaced by a different, documented producer (Suez Steel round billets), and the second (ethylene glycol via SIDPEC ethylene) was downgraded to class D.

## Phase 3: polyester-chain feasibility screen

Report 17 reconciles PTA (HS 291736) and MEG (HS 290531) import evidence, adds product-specific 2025 trade observations, documents downstream PET capacity, and assesses the announced Red Sea petrochemical project. The report does not claim operating PTA/MEG capacity, net FX savings, project commissioning or investment viability.

## Phase 4: cross-sector industrial screen

Report 18 screens steel, petrochemicals and automotive components using the 2020-2024 HS6 trade series, documented company/state-holding capacities and current government announcements. It is a research sequence, not an investment ranking. No net FX saving, spare capacity or local-content ratio is claimed. The recommended next gate is a 90-day zero-budget plant-product-buyer verification programme.

## Known limits

- The complete repository HS6 series currently ends in 2024. Product-specific 2025 PTA (291736) and MEG (290531) figures were separately retrieved from WITS/UN Comtrade and documented in report 17; this does not constitute a complete 2025 national series.
- ITC Trade Map and Market Access Map require registration and are excluded by design; official alternatives are named in the source registry.
- No public HS6-linked production or capacity register exists. Phase 2 assigned one evidence class to all 147 candidates: A 1, B 20, C 14, D 34, E 78. Class E means no public evidence was located, not that domestic production does not exist. Report 17 also identifies a major 2024 PTA discrepancy between Egypt-reported and partner-reported trade data; it remains unresolved.
- Industrial gas prices, Moroccan and Vietnamese wages, clearance times and industrial finance series are recorded as `GAP`, not estimated.
