# 14. Industrial capacity verification: all 147 products

Dataset: `data/csv/industrial_capacity_verification.csv` (one row per HS6, 147 rows). Manufacturer map: `data/csv/egyptian_manufacturers.csv` (18 named manufacturers). Corrections to phase 1: `CORRECTIONS.md`.

## Classification result

| Class | Meaning | Products | Import value 2024 |
|---|---|---|---|
| A | Proven matching domestic production | 1 | USD 777 m |
| B | Partial or insufficient domestic production | 20 | see dataset |
| C | An existing line type in Egypt could be converted | 14 | see dataset |
| D | Manufacturable but unproven; needs a technical study | 34 | see dataset |
| E | Insufficient evidence | 78 | see dataset |

**Class A is one product, and it is one more than phase 1 could justify on the evidence it had used.** That is the honest state: 21 products have some verified domestic capability (A plus B), 14 more sit in a conversion category where the process type exists in Egypt, and 112 have no verified producer.

## What "verified" means here

A product reaches class A or B only when a source states that a named Egyptian company makes the product or its immediate specification, with a capacity or output figure. The evidence classes are:

- Company disclosure of its own plant and capacity (Ezz Steel, Suez Steel, SIDPEC, ETHYDCO, EPC, Elsewedy UMC, Misrayon, Qena Paper, GB Corp, EVA Pharma, Lecico, AlexFert).
- State holding-company register (ECHEM lists its petrochemical affiliates and capacities).
- Trade record as capability evidence (a product Egypt exports at scale is proven to be made domestically).

## The one class A product, and why it matters

**HS 720719, steel semi-finished of non-rectangular cross-section.** Suez Steel's Steel Melting Plant 2 documents design capacity of 1,280,000 t/yr producing square billets 130-200 mm and **round billets of 220, 280, 350 and 400 mm**. Round billet is the non-rectangular form the tariff line covers. Plant 1 adds 800,000 t/yr of square billets.

Phase 1 had credited this line to Ezz Steel on the strength of a steel plant existing. Ezz's documented semi-products are square and rectangular, so that claim would not have held under product-match review. The correction is in `CORRECTIONS.md` C-01.

## Class B: 20 products where domestic industry exists but does not cover the import

| HS6 | Product | Verified capability | What is unproven |
|---|---|---|---|
| 390110 | Polyethylene, density below 0.94 | SIDPEC 225,000 t/yr PE; ETHYDCO 400 KTA ethylene/PE complex | the specific density grade |
| 720837, 720851 | Flat-rolled steel, coil and plate | Ezz Steel 2,300,000 t/yr hot strip | thickness and grade split |
| 540247, 540246, 540233 | Polyester filament yarn | Misrayon: POY and textured filament, ~120 t/day fibre | the exact decitex |
| 300490, 300410, 300420, 294190 | Medicaments and antibiotics | Large domestic formulation base; one EU-approved site reports 206 million units/yr | which products and which APIs |
| 390319 | Polystyrene | Estyrenics (ECHEM affiliate) | capacity undisclosed |
| 480255 | Printing and writing paper | Qena Paper and other mills | capacity not extracted |
| 870323, 870322, 870324, 870421, 870600 | Vehicles and chassis | GB Corp Prima, GB Bus, Citi plants; Nissan Egypt | model and engine-class allocation |
| 870899, 870829 | Vehicle parts | Component sector proven by USD 539 m of wiring-set exports | this specific part |
| 401110 | Car tyres | About 1.5 m of ~10 m tyres consumed domestically in FY2022; Sailun complex ramping to 24 m | specification coverage |

For every one of these, the reason the import persists is **not** established by public data. The plausible reasons are specification mismatch, qualification time, capacity allocation or price, and telling them apart needs the plant-level utilisation and specification register (DR-002) plus the chamber survey (DR-004).

## Class C: 14 products where the line type exists

Knitted and pile fabrics, woven synthetic fabrics, folding cartons, some paper grades, plastics film and articles, appliance and appliance-part assembly, fish and infant food, animal feed. In each case a process of that family operates in Egypt, but no producer of the specific line was verified. These are conversion candidates for a technical study, not opportunities.

## Class D and E: what a serious programme would do next

Class D (34 products) covers chemicals and capital goods where manufacture is technically established but no Egyptian producer was found: polypropylene, acrylic polymers, PTA, MEG, ferro-silico-manganese, aluminium oxide, soda ash, titanium dioxide, lubricating additives, some machinery and instruments.

Class E (78 products) has no producer evidence at all. This includes the largest single candidate, medicaments at USD 2.34 bn, where the industry is verified but the product-level mapping is not, and refined copper cathodes at USD 1.24 bn, where the verified capability is downstream rod.

**Class E is not a finding that Egypt does not produce the product.** It is a finding that public evidence does not establish who does. The 78 rows name the request that would settle it.

## What is still missing, and from whom

| Missing | Holder | Request |
|---|---|---|
| Plant-level installed capacity and utilisation by product | Ministry of Industry, IDA | DR-002 |
| Industrial production by product, HS6-mapped | CAPMAS | DR-001 |
| Which imported inputs factories can technically replace | FEI chambers | DR-004 |
| Licensed projects and products | GAFI, IDA | DR-003 |
| Product-level export destinations for capability-led export targeting | Customs Authority, Comtrade partner pull | DR-007 (new) |

## Method limits, stated plainly

- 18 manufacturers are named. Egypt has thousands of industrial establishments. The map is a start, not a census.
- No utilisation rate is published for any of them, so "idle capacity" is `GAP` in every row.
- No investment figure is estimated anywhere, because no documented cost basis was found for any of these products.
- Absence of a producer in this file is a statement about public evidence, not about Egyptian industry.
