# Egypt Industrial Data Request Framework

Purpose: allow the Ministry of Industry to link HS6 trade lines to domestic production, design capacity, actual capacity, utilisation, imports and exports, so that import substitution can be verified instead of assumed.
Prepared by Aly Hussein Zopair as part of the Egypt Industrial Gaps Research initiative, 18 December 2026.
Status of every request below: **not yet sent**. Each is ready to send.

Common provisions for all requests:
- Aggregation: all data requested at establishment level is delivered to the ministry, but published only in aggregate, and any cell covering fewer than three establishments is suppressed.
- Purpose limitation: use limited to industrial policy analysis and programme design.
- Legal basis: the requesting ministry's mandate over industrial statistics and the confidentiality protections in the statistics law; the receiving body may state its own conditions, which the ministry accepts.
- Format: machine-readable CSV or Excel with a data dictionary, plus a codebook mapping to HS6 or CPC.

## 1. CAPMAS — industrial production by product

| Item | Detail |
|---|---|
| Data requested | Annual industrial production: quantity and value by product, for establishments above 10 employees |
| Detail level | Product code (CPC or national code) plus an HS6 crosswalk column; governorate; establishment identifier replaced by a pseudo-id for the ministry's own linkage |
| Period | 2015-2025 |
| Purpose | Determine, for each of the 147 imported products screened, whether domestic production exists and at what scale |
| Confidentiality | Published only as aggregates; cells with fewer than three establishments suppressed; no firm names published without written consent |
| Reference in repository | DR-001 |

## 2. Ministry of Industry and Transport — capacity and utilisation register

| Item | Detail |
|---|---|
| Data requested | Installed design capacity, actual output and utilisation rate by plant and product; technology and year of installation; operating status (operating, suspended, under modernisation) |
| Detail level | Plant and production line; product mapped to HS6 where possible |
| Period | 2020-2025, with the most recent quarter for utilisation |
| Purpose | Establish whether substitution can happen inside existing factories without new capital, and identify idle or under-used lines |
| Confidentiality | Plant-level data used internally; published only as sector aggregates and counts of plants by utilisation band |
| Reference in repository | DR-002 |

## 3. Industrial Development Authority (IDA) — licensed projects

| Item | Detail |
|---|---|
| Data requested | Licensed industrial projects: product, capacity, investment, governorate, status (licensed, under construction, operating), start date |
| Detail level | Project, with product code |
| Period | 2018-2026 |
| Purpose | Anticipate capacity that will change the import picture, and avoid recommending capacity that is already being built |
| Confidentiality | Aggregate publication by sector and governorate |
| Reference in repository | DR-003 |

## 4. Federation of Egyptian Industries and the industrial chambers — factory survey

| Item | Detail |
|---|---|
| Data requested | For each member plant: imported inputs by HS6, annual volume, supplier country, whether the input is technically replaceable locally, qualification time if replaced, certificates held (ISO 9001, ISO 22000, IATF 16949, CE), and current utilisation band (below 50%, 50-75%, above 75%) |
| Detail level | Plant response, aggregated to chamber level for publication |
| Period | Current year, with a repeat after 12 months |
| Purpose | The only way to learn which imported inputs factories can actually replace, and in what time |
| Confidentiality | Responses collected by the chamber; published only as counts and percentages by chamber and product |
| Reference in repository | DR-004 |

## 5. Egyptian Customs Authority — clearance time and product detail

| Item | Detail |
|---|---|
| Data requested | (a) ACI registration to release: median and 90th percentile days by port and HS chapter, monthly; (b) import and export values by HS6 and partner country, quarterly |
| Detail level | Port and HS chapter; HS6 and partner country |
| Period | 2021-2026 for clearance times; 2015-2026 for trade values |
| Purpose | Quantify the administrative cost of importing, and provide the partner-level detail needed for concentration and export targeting |
| Confidentiality | No firm-level data requested |
| Reference in repository | DR-005 and DR-007 |

## 6. Ministry of Investment and Foreign Trade — agreements, tariffs and rules of origin

| Item | Detail |
|---|---|
| Data requested | For a named list of products and destination markets: applied tariff, preferential rate under each agreement in force, the rule of origin that applies, and the competent authority for certificates |
| Detail level | Product (HS6 or national line) and destination market |
| Period | Current, with effective dates |
| Purpose | Establish whether an export opportunity is real after tariffs and origin rules, without relying on commercial databases |
| Confidentiality | No confidential content |
| Reference in repository | DR-008 |

## 7. Central Bank of Egypt — industrial finance

| Item | Detail |
|---|---|
| Data requested | Industrial credit outstanding by activity (ISIC); lending and deposit rates; foreign currency share of industrial credit; tenor distribution; non-performing loan ratio for industry; utilisation of industrial support facilities |
| Detail level | Sector aggregates |
| Period | 2015-2026 |
| Purpose | Establish whether the binding constraint on substitution is financing cost and tenor rather than capability |
| Confidentiality | Sector aggregates only |
| Reference in repository | DR-009 |

## 8. EgyptERA and the Gas Regulatory Authority — energy prices as data

| Item | Detail |
|---|---|
| Data requested | Industrial electricity tariffs by voltage level and industrial natural gas prices, with effective dates |
| Detail level | Tariff category |
| Period | 2015-2026 |
| Purpose | Cost competitiveness per product, without relying on press reports |
| Confidentiality | No confidential content |
| Reference in repository | DR-006 |

## Sequencing

Requests 1, 2 and 4 decide whether any substitution programme is real, and should be sent together. Requests 3 and 8 support them. Requests 5, 6 and 7 decide the export and financing side and can follow within the quarter.

## What the ministry gets that it does not have today

A single joinable table: product, imported value and quantity, domestic capacity, actual output, utilisation, imported inputs, certificates held. Every recommendation in this programme depends on that join, and no part of it exists in public data today.
