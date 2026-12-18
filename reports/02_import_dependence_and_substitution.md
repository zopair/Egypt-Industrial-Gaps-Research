# 2. Import dependence and industrial input gaps

All values: Egypt official customs data, UN Comtrade, reporter 818, partner World, HS6, access date 2026-12-18. Series: `data/csv/egypt_trade_hs6_series.csv`.

## The five-year picture

| Year | Imports, USD bn | Exports, USD bn | Goods balance, USD bn |
|---|---|---|---|
| 2020 | 70.44 | 29.32 | -41.11 |
| 2021 | 89.21 | 43.64 | -45.57 |
| 2022 | 96.19 | 52.12 | -44.07 |
| 2023 | 84.22 | 42.55 | -41.66 |
| 2024 | 94.70 | 44.85 | -49.85 |

Exports peaked at USD 52.12 billion in 2022 and have not recovered: 2023 and 2024 are 18% and 14% below that peak. The 2024 deficit is the widest of the five years, wider than 2022 when imports were higher, because exports fell by USD 7.27 billion from the 2022 peak while imports stayed near USD 95 billion.

## Chapter structure in 2024

| Chapter | Name | Imports, USD bn | Share of imports | Exports, USD bn |
|---|---|---|---|---|
| 27 | Mineral fuels and energy | 16.99 | 17.9% | 5.59 |
| 84 | Machinery and mechanical appliances | 7.18 | 7.6% | 0.46 |
| 10 | Cereals | 6.82 | 7.2% | 0.10 |
| 85 | Electrical and electronic equipment | 6.24 | 6.6% | 3.00 |
| 72 | Iron and steel | 5.18 | 5.5% | 2.21 |
| 87 | Vehicles | 4.88 | 5.2% | 0.24 |
| 39 | Plastics and rubber | 4.53 | 4.8% | 2.59 |
| 30 | Pharmaceuticals | 3.52 | 3.7% | 0.45 |
| 29 | Organic chemicals | 2.63 | 2.8% | 0.21 |
| 15 | Fats and oils | 2.32 | 2.5% | 0.42 |
| 74 | Copper and articles | 2.31 | 2.4% | 1.04 |

Three asymmetries stand out. Machinery (7.18 in, 0.46 out), vehicles (4.88 in, 0.24 out) and pharmaceuticals (3.52 in, 0.45 out) are import-heavy with almost no export offset. Iron and steel and plastics, by contrast, both import and export in size, which is the signature of an industry that processes and re-exports rather than one that is missing.

## The 147 screened candidates

Selection rules are in `methodology/methodology.md`. Result: 147 HS6 codes, USD 27.5 billion, 29.0% of 2024 imports. By class: 81 industrial inputs, 53 capital goods, 13 processed-food inputs. By substitution logic: 81 `SUBSTITUTE_INDUSTRIAL_INPUT`, 43 `REPLACE_FINISHED_IMPORT`, 13 `MOVE_UPSTREAM`, 10 `LOCALISE_COMPONENT`.

| HS6 | Product | 2024 imports, USD m | CAGR 2020-24 | Export/import ratio 2024 | Logic |
|---|---|---|---|---|---|
| 300490 | Medicaments, packaged for retail | 2,336 | +3.98% | 0.126 | SUBSTITUTE_INDUSTRIAL_INPUT |
| 720449 | Ferrous waste and scrap | 1,546 | +19.26% | 0.000 | MOVE_UPSTREAM |
| 870323 | Cars, spark-ignition 1500-3000cc | 1,452 | -3.72% | 0.000 | REPLACE_FINISHED_IMPORT |
| 151190 | Palm oil and fractions | 1,243 | +11.66% | 0.010 | MOVE_UPSTREAM |
| 740311 | Refined copper cathodes | 1,236 | +30.26% | 0.000 | MOVE_UPSTREAM |
| 870322 | Cars, spark-ignition 1000-1500cc | 944 | +0.80% | 0.028 | REPLACE_FINISHED_IMPORT |
| 720719 | Steel semi-finished products | 777 | +30.43% | 0.005 | MOVE_UPSTREAM |
| 151211 | Sunflower/safflower oil | 727 | +32.20% | 0.048 | MOVE_UPSTREAM |
| 851762 | Communication apparatus | 676 | +10.23% | 0.004 | REPLACE_FINISHED_IMPORT |
| 300410 | Penicillin-class medicaments | 416 | +26.44% | 0.005 | SUBSTITUTE_INDUSTRIAL_INPUT |

## Reading the list correctly

- **A large import is not a gap.** Copper cathodes at USD 1,236 m and 30% annual growth look like a glaring gap until the downstream check: Egypt's verified copper capability is rod, not cathode refining. The right question is whether refining capacity exists, not whether the import is large.
- **Scrap and ore imports are inputs, not failures.** Ferrous scrap (USD 1,546 m) and agglomerated iron ore (USD 1,641 m) feed domestic steelmaking. Substituting them means changing the metallic charge or building upstream capacity, which is a different and slower decision than localising a finished product.
- **Some imports are climate-bound.** Palm oil and sunflower oil cannot be grown at scale in Egypt. `MOVE_UPSTREAM` here means refining and blending capacity, not cultivation.
- **Some are assembly decisions.** Cars at USD 2,396 m across two engine classes are a policy choice about local assembly content, not a missing capability.

## Supplier concentration on the largest candidates

Partner-level detail was retrieved for the 40 largest candidates (39 returned full partner rows, one hit the API rate limit and is marked `GAP`). Dataset: `data/csv/partner_concentration_hs6.csv`.

The median top-three supplier share across those 39 products is **72%**. The most concentrated are industrial inputs, not consumer goods:

| HS6 | Product | Top supplier | Top-1 share | Top-3 share | HHI |
|---|---|---|---|---|---|
| 600690 | Knitted or crocheted fabrics | China | 95.2% | 98.0% | 0.906 |
| 540246 | Synthetic filament yarn | China | 93.4% | 98.9% | 0.874 |
| 540247 | Synthetic filament yarn | China | 89.5% | 97.4% | 0.805 |
| 291739 | Aromatic polycarboxylic acids | China | 83.5% | 96.0% | 0.707 |
| 151190 | Palm oil and fractions | Indonesia | 65.2% | 99.9% | 0.545 |

A single-origin share above 90% on a textile input is a supply risk that the import value alone does not show, and it is also the strongest case for localisation: the alternative supplier is not another country, it is a domestic plant.

## Data gaps that block the next step

No public HS6 production register exists. Until DR-001 and DR-002 in `data/csv/data_gap_register.csv` are answered, every statement about substitution capacity is a hypothesis. The verification stage is in report 3.
