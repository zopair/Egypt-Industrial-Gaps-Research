# Egypt Industrial Gaps Research

**Research initiative and compilation: Aly Hussein Zopair** (علي حسين زبير — ALY HUSSEIN ZOPAIR).
Original analysis, scoring and policy design in this repository are the compiler's own work. All third-party data remains the property of its original source and is cited with the exact retrieval query and access date.

An evidence base on Egypt's industrial import dependence, substitution capacity, export opportunity, production cost competitiveness and policy convertibility, built to support a policy paper for the Egyptian Ministry of Industry.

## What this repository is, and what it is not

- It is a **traceable** dataset and analysis: every figure carries a reference year, a data status (`OFFICIAL_REPORTED`, `MIRROR_REPORTED`, `ESTIMATE`, `PROJECTION`, `UNVERIFIED`, `GAP`) and a source query.
- It is **not** a complete national industrial census. Where evidence does not exist in accessible public sources, the gap is recorded in `sources/data_quality_register.csv` and `data/csv/data_gap_register.csv` with the official request that would close it.
- No import value, tariff, wage, shipping cost, factory capacity or investment figure is invented. No URL or legal provision is fabricated.
- Egypt's officially reported trade data and mirror (partner-reported) data are kept in separate columns and never mixed.

## Data status vocabulary

| Label | Meaning |
|---|---|
| `OFFICIAL_REPORTED` | Egypt official customs data as published by UN Comtrade; no analytical adjustment |
| `MIRROR_REPORTED` | Partner-country reported trade with Egypt, used only where Egypt did not report |
| `ESTIMATE` | Derived or modelled value; never placed in an official-value field |
| `PROJECTION` | Forward-looking scenario value |
| `UNVERIFIED` | Claim in circulation that could not be confirmed against a primary source |
| `GAP` | Evidence does not exist in accessible sources; collection method specified |

## Repository map

```
data/csv/      tidy datasets (one row per HS6-year or per register entry)
data/json/     machine-readable bundles and dataset metadata
reports/       thirteen analytical reports
policy_paper/  ministerial brief (EN/AR), detailed paper (EN/AR), zero-budget reform agenda
sources/       source registry, citations, data quality register
methodology/   method, scoring model, limitations
schemas/       JSON schemas for every register
scripts/       local validation (GitHub Actions billing is stopped, so validation runs locally)
```

## Headline data coverage

| Flow | Years retrieved | HS6 codes per year | Status |
|---|---|---|---|
| Imports (Egypt, partner = World) | 2020, 2021, 2022, 2023, 2024 | 4,492 – 4,707 | `OFFICIAL_REPORTED` |
| Exports (Egypt, partner = World) | 2024 (earlier years being added) | 3,326 | `OFFICIAL_REPORTED` |

Primary source: UN Comtrade public preview API, reporter 818 (Egypt), partner 0 (World), classification HS, 6-digit aggregation, access date 2026-12-18. Exact query strings are stored per row in `source_query` and in `sources/source_registry.csv`.

## Known limits

- UN Comtrade's public preview endpoint caps responses at 500 rows and rate-limits anonymous callers; retrieval was batched by HS6 code block and de-duplicated.
- ITC Trade Map and Market Access Map require registration and are not used; market access relies on official alternatives named in the source registry.
- Egypt's 2025 annual HS6 data was not available in Comtrade at the access date, so the series stops at 2024 and 2025/2026 figures are labelled `PROJECTION`.
- Import value alone never proves a domestic supply gap. Manufacturing capability verification is a separate stage with its own register (`data/csv/factory_capability_verification.csv`).
