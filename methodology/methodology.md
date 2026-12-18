# Methodology

## Purpose

Produce an evidence base that a minister can act on: what Egypt imports, from where, at what unit value, how that changed over five years, which of those imports could plausibly be produced inside existing Egyptian factories, what that would save in foreign currency after deducting imported content, and which government action would move each item.

## Evidence hierarchy

1. `OFFICIAL_REPORTED` — Egypt's own customs records as published by UN Comtrade (reporter 818, partner 0 = World, HS 6-digit). This is the only source used for national import and export values.
2. `MIRROR_REPORTED` — partner-country records of trade with Egypt. Kept in separate fields, used only where Egypt did not report, and never merged into an official total.
3. `COMPANY_REPORTED` — producer disclosures of capacity (annual reports, plant pages).
4. `SECONDARY_AGGREGATOR` — third-party price series, used for cross-country comparison only.
5. `ESTIMATE` — a value this study derived. Always carries its formula and its assumptions in the same row.
6. `PROJECTION` — a forward value under stated assumptions.
7. `GAP` — the evidence does not exist in accessible sources. The row states who holds it and how to request it.

## Trade data retrieval

- Endpoint: `https://comtradeapi.un.org/public/v1/preview/C/A/HS`.
- Reporter 818 (Egypt), partner 0 (World), flows M (imports) and X (exports), annual frequency, HS classification, `aggrLevel=6`, `includeDesc=true`.
- The public preview endpoint returns at most 500 rows per call and rate-limits anonymous callers. Retrieval was therefore batched: 6,897 HS6 codes from the Comtrade HS reference were split into blocks of 400, one call per block per year, with retry on HTTP 429/403.
- De-duplication: one row per HS6 code per year and flow, keeping the row with the highest value where the API returned duplicates, restricted to `customsCode=C00`, `motCode=0`, `partnerCode=0`.
- Every row in `data/csv/egypt_trade_hs6_series.csv` carries the exact query pattern and the access date 2026-12-18.

## Five-year series

Imports: 2020, 2021, 2022, 2023, 2024 (4,492 to 4,707 HS6 codes per year).
Exports: 2020, 2021, 2022, 2023, 2024 (3,070 to 3,338 HS6 codes per year). Total series: 39,153 rows. Export years 2021 and 2022 were retrieved after the first pass, when the anonymous quota replenished; nothing was interpolated at any point.

## Why import size is not a gap

An import is only evidence of a missing local capability if no domestic producer exists. Two products in this dataset show the trap:

- Iron and steel semi-finished products (HS 720719): imports of USD 777 million in 2024, growing 30% a year since 2020, while Ezz Steel's Suez complex alone reports 1.9 Mt/yr of direct reduced iron capacity, 2.8 Mt/yr of electric arc furnace steel and 2.3 Mt/yr of combined long and flat output. The import coexists with domestic capacity; it reflects product mix and input economics, not absence.
- Refined copper cathodes (HS 740311): imports of USD 1,236 million in 2024, while the verified domestic capability found is copper rod (downstream), not cathode refining.

Therefore the study runs in two separate stages: a quantitative screen (`data/csv/import_substitution_candidates.csv`) and a capability verification stage (`data/csv/factory_capability_verification.csv`). A product appears as a gap only when the second stage supports it.

## Screen definition

A candidate enters `import_substitution_candidates.csv` when all of the following hold:

1. Import value in 2024 of at least USD 50 million.
2. Import value in 2020 of at least USD 20 million (removes base-effect distortions).
3. Export/import ratio in the same HS6 in 2024 of 0.30 or less (weak evidence of domestic supply reaching export markets).
4. The HS chapter is not classified `PRIMARY_COMMODITY` (live animals, vegetable products, ores, fuels, precious metals). Those imports reflect resource endowment and are excluded from the substitution screen, though they remain in the dataset.

Each candidate also carries a `substitution_logic` classification derived from the HS description (`REPLACE_FINISHED_IMPORT`, `SUBSTITUTE_INDUSTRIAL_INPUT`, `MOVE_UPSTREAM`, `LOCALISE_COMPONENT`). That classification is analyst judgement, marked as such, with medium confidence.

## Gross and net foreign currency saving

Gross saving from replacing an import is the import value. Net saving subtracts the imported content of the replacement and the foreign currency operating costs it requires:

```
net_saving = gross_import_value
             - imported_inputs_value
             - imported_capital_equipment_annualised
             - foreign_currency_operating_costs
```

The coefficients needed to compute this per HS6 (input-output coefficients, imported content share, capital equipment import intensity) are not published at product level in accessible sources. `data/csv/fx_savings_gross_net.csv` therefore reports gross values from official data and marks every net field `GAP` with the coefficient that is missing, rather than inventing a ratio. The method and the exact request that would fill it are in `sources/data_quality_register.csv` and `data/csv/data_gap_register.csv` (DR-001, DR-002, DR-004).

## Phase-2 verification classes

| Class | Definition | Evidence required |
|---|---|---|
| A | Proven matching domestic production | A named producer, the product form or specification, and a capacity or output figure |
| B | Partial or insufficient domestic production | A named producer with capacity, but the specific specification, grade or volume coverage is not established |
| C | An existing line type in Egypt could be converted | The process family operates in Egypt; no producer of the specific line verified |
| D | Manufacturable but unproven | Technically established elsewhere, tradable inputs, no Egyptian producer found; needs a technical study |
| E | Insufficient evidence | No producer evidence located. **This is a statement about public evidence, not about Egyptian industry** |

A product reaches A or B only after a product-match check: the producer's documented output must be the form the tariff line covers. The worked example is HS 720719, where a plant's existence was not enough and a different producer's round-billet casting settled it (see `CORRECTIONS.md` C-01).

## Reproducibility

`scripts/validate_datasets.py` runs locally (GitHub Actions billing is stopped on this account) and prints, for each dataset: row count, key uniqueness, year coverage, null share on critical fields, and the sum of import values against the published total. Results are reported in the repository README and in the final report as locally measured.
