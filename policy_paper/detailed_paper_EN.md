# Egypt National Industrial Intelligence and Trade Opportunity Database
## Detailed policy paper, 2025-2026

**Research initiative and compilation: Aly Hussein Zopair** (علي حسين زبير — ALY HUSSEIN ZOPAIR)
Data access date: 18 December 2026. Trade values: Egypt official customs data, UN Comtrade reporter 818, partner World, HS 6-digit.
Original analysis, scoring, registers and policy design in this paper are the compiler's own work. Third-party data remains the property of its source and is cited by source id, URL and access date.

---

## 1. Purpose and what this paper refuses to do

The paper answers four questions a minister can act on: what Egypt imports, where domestic capability is verified, what a substitution would save in foreign currency after imported content, and which single government action moves each item.

It refuses four things that would make it look stronger and be less useful:

1. It does not treat a large import as a gap. Import size is a demand signal, not a capability finding.
2. It does not put an estimate in a field meant for an official number. Every register row carries `data_status` and `confidence`.
3. It does not present an incomplete national picture as complete. Where evidence is missing, the row says `GAP` and names the holder and the request.
4. It does not state a legal provision, a tariff, a wage or a factory capacity that was not read in a cited source.

## 2. Evidence and method

**Trade data.** `data/csv/egypt_trade_hs6_series.csv`, 32,694 rows. Imports for 2020-2024 (4,492 to 4,707 HS6 codes per year) and exports for 2020, 2023 and 2024 (3,070 to 3,338 codes). Retrieved from the UN Comtrade public preview endpoint in HS6 code batches, de-duplicated, with the exact query string and access date on every row. Validation (`scripts/validate_datasets.py`, run locally) confirms zero duplicate keys, zero malformed codes, zero rows without provenance, and that the series sums exactly to the published totals for every year.

**Why exports 2021 and 2022 are absent.** The anonymous API quota was exhausted before those years were retrieved. They are recorded as a gap. No value was interpolated.

**Verification stage.** Separate from the quantitative screen, because the two answer different questions. Screen: which imports are large, persistent and not offset by exports. Verification: does a plant exist that can make the product.

**Saving model.** Gross saving equals the import value. Net saving subtracts imported inputs, annualised imported capital and foreign currency operating costs. The coefficients are not public at HS6 level, so net fields are `GAP` with the missing coefficient named. This is the single most important methodological choice in the paper: a gross number presented as a saving overstates the benefit most in exactly the chains with the largest gross numbers.

## 3. Pillar 1: import substitution and industrial input gaps

Imports: **USD 70.44 bn (2020), 89.21 (2021), 96.19 (2022), 84.22 (2023), 94.70 (2024)**.
Exports: **USD 29.32 bn (2020), 42.55 (2023), 44.85 (2024)**. Goods deficit 2024: **USD 49.85 bn**.

Chapter structure, 2024 imports (share of total) against exports:

| Chapter | Imports | Share | Exports | Ratio |
|---|---|---|---|---|
| 27 Fuels and energy | 16.99 | 17.9% | 5.59 | 0.33 |
| 84 Machinery | 7.18 | 7.6% | 0.46 | 0.06 |
| 10 Cereals | 6.82 | 7.2% | 0.10 | 0.01 |
| 85 Electrical equipment | 6.24 | 6.6% | 3.00 | 0.48 |
| 72 Iron and steel | 5.18 | 5.5% | 2.21 | 0.43 |
| 87 Vehicles | 4.88 | 5.2% | 0.24 | 0.05 |
| 39 Plastics | 4.53 | 4.8% | 2.59 | 0.57 |
| 30 Pharmaceuticals | 3.52 | 3.7% | 0.45 | 0.13 |
| 29 Organic chemicals | 2.63 | 2.8% | 0.21 | 0.08 |

Three import-heavy asymmetries (machinery, vehicles, pharmaceuticals) and two two-way chapters (steel, plastics) that process and re-export rather than lack capacity.

The screen yields **147 candidates, USD 27.5 bn, 29.0% of 2024 imports**, split into 81 industrial inputs, 53 capital goods and 13 processed-food inputs, and classified by substitution logic as 81 `SUBSTITUTE_INDUSTRIAL_INPUT`, 43 `REPLACE_FINISHED_IMPORT`, 13 `MOVE_UPSTREAM`, 10 `LOCALISE_COMPONENT`. Each classification is analyst judgement from the HS description, marked as such.

## 4. Pillar 2: factory capacity and asset utilisation

Verified in this pass: **two products**.

- **Steel semi-finished (720719).** Ezz Steel's Suez complex reports 1.9 Mt/yr direct reduced iron, 2.8 Mt/yr electric arc furnace steel, 2.3 Mt/yr combined long and flat output, rebar 1.1 Mt and hot rolled coil 1.2 Mt. Import of USD 777 m coexists with this capacity. The import is product mix and metallic charge economics, not absence.
- **Ethylene glycol (290531).** SIDPEC reports a 300,000 t/yr ethylene plant. Glycol capacity itself was not verified. The upstream step exists; the product does not follow from it.

Assessed and left open: copper cathodes (downstream copper rod exists, refining not verified), PTA (no producer found), medicaments (domestic industry exists, portfolio gap), cars (assembly exists, content decision), ferrous scrap (input to existing steel).

Untouched: **141 of 147 candidates**. The reason is structural. Plant-level capacity and utilisation registers are held by the Ministry of Industry, the Industrial Development Authority and CAPMAS, and are not published as open, product-coded data. A researcher can verify listed companies and nothing else.

## 5. Pillar 3: export opportunity and global demand

Top 2024 exports: gold USD 3,244 m (+77.6% YoY), light petroleum oils USD 3,012 m, crude USD 1,409 m (-46.6%), urea USD 1,407 m (-18.7%), copper wire USD 961 m (+48.6%, 64%/yr since 2020), oranges USD 893 m, televisions USD 778 m, steel bars USD 630 m (+99.7%), vehicle wiring sets USD 539 m (+21.3%, 32%/yr since 2020), cement clinker USD 484 m.

The industrial export clusters with sustained growth are copper wire, vehicle wiring sets, steel long products, urea and processed food. Copper wire sits directly downstream of the cathode import: Egypt imports cathodes, exports wire, and the refining margin is earned elsewhere.

World demand by product is **not** stated in this paper. It requires world imports by destination (Comtrade full-reporter pull or ITC Trade Map, the latter excluded because it requires registration) and the tariff Egypt faces in each destination (Market Access Map also excluded; Egyptian Customs Authority and agreement texts are the official alternative). Those fields are `GAP` in `data/csv/export_opportunities.csv`.

## 6. Pillar 4: international supply chain relocation

The trade record shows Egypt inside the automotive value chain as a component supplier (wiring sets USD 539 m, growing 32%/yr) and outside it as a vehicle producer (vehicle imports USD 4,876 m, exports USD 237 m). That is a specific and actionable position: the marginal decision is depth of localisation in components, not whether to enter the chain.

Project-level relocation evidence (capex, jobs, origin country, sector) is not in this study and is not replaceable by trade data. Holders: GAFI, UNCTAD, commercial FDI databases. Status `GAP`.

## 7. Pillar 5: raw materials and domestic value addition

The metallic chains read as a processing economy that imports charge and exports product: scrap USD 1,546 m plus iron ore USD 1,641 m plus semi-finished steel USD 777 m against steel exports including bars USD 630 m and flat USD 483 m; copper cathodes USD 1,236 m against copper wire USD 961 m.

Chapter-level export/import ratios, which are observable: chapter 39 = 0.57, chapter 72 = 0.43, chapter 74 = 0.45, chapter 29 = 0.08.

Domestic value added per product is **not** reported. It requires a product-level input-output table, which is not published. No value-added percentage is asserted anywhere in this repository.

## 8. Pillar 6: energy and production cost competitiveness

| Item | Value | Status |
|---|---|---|
| Egypt industrial electricity | EGP 1.74-2.34/kWh from August 2024 schedule | secondary reporting of the official schedule; primary EgyptERA table pending |
| Egypt low-voltage industry | EGP 2.34/kWh | same |
| Turkey business electricity | USD 0.135/kWh | aggregator, 2023-2026 average |
| Morocco business electricity | USD 0.111/kWh | aggregator |
| Vietnam business electricity | USD 0.078/kWh | aggregator |
| Egypt minimum wage | EGP 7,000/month from 1 March 2025 | official, HIGH |
| Turkey minimum wage | net TRY 22,104.67, gross TRY 26,005.50, 2025 | official, HIGH |
| Egypt industrial gas | not recorded | GAP, official bulletins not machine-readable |
| Morocco, Vietnam wages | not recorded | GAP |

The dollar conversion of the Egyptian tariff (approximately USD 0.032-0.043/kWh at EGP 54.16/USD) is an `ESTIMATE` that mixes a 2024 tariff with a 2026 rate. It suggests Egyptian industrial power is not expensive in dollar terms relative to Turkish and Moroccan business rates, which contradicts a common claim and is precisely why the primary schedule must be read before either claim is repeated.

No unit labour cost comparison is made: minimum wage is not labour cost, and productivity data were not retrieved.

## 9. Pillar 7: investment, tax and regulatory incentives

Investment Law No. 72 of 2017, Article 11, is recorded from GAFI and IDA guidance: an additional deduction for projects established in accordance with the investment map, not exceeding 80% of paid-up capital at activity start, with an incentive period not exceeding seven years. **Status: partial secondary.** The percentage tiers and eligible activities are not quoted here because the Official Gazette text was not read. Nothing in this repository should be cited as the legal text.

Customs Law No. 207 of 2020, Article 39, is recorded from the Customs Authority's own page: the Advance Cargo Information system, mandatory for sea shipments since 1 October 2021, with Minister of Finance decisions 38/2021 and 222/2021 governing procedure. **Status: official, HIGH.**

Export support rules for 2024 are `UNVERIFIED`: press reported a new programme from July 2024 with local value added as the main criterion and substantially reduced rates; no decree text was retrieved.

The incentive architecture cannot be evaluated from public data, because eligibility lists, the investment map and granted incentive values are not published in computable form. That is a transparency gap whose closure costs nothing.

## 10. Pillar 8: customs, refunds and administrative bottlenecks

ACI is verified as a requirement with a legal basis and a start date. What is not verified is how long clearance takes. Nafeza records every timestamp; no published series exists. The entire administrative cost is a function of days, so this is the most valuable unpublished number in the customs system.

Other bottlenecks (inspection, standards, port dwell, foreign currency allocation for input imports) are listed as `GAP` with the holder named, not asserted as measured facts.

## 11. Pillar 9: industrial finance

`GAP` for every quantity. Industrial credit by activity, the lending spread, the foreign currency share of industrial credit, tenor distribution, support programme utilisation and sector NPL ratios are held by the Central Bank of Egypt and were not retrieved.

One hypothesis generated by the data and stated as a hypothesis: the candidate list concentrates in low unit value, working-capital-intensive chains (scrap, cathodes, polymers, oils), so if industrial credit is short-tenor and expensive, those chains are the first casualties regardless of technical capability. Two Central Bank series would test it.

## 12. Pillar 10: quality, technology and productivity

Two indirect measures exist in the data: the export/import unit value ratio within the same HS6, and the chapter export/import ratio. Neither is a productivity measure.

The practical constraint is certification, not technology. Buyers in the shortlisted chains are regulated manufacturers and exporters who require certificates before qualifying a supplier. A plant with spare capacity and no certificate cannot capture the substitution. Certification coverage by plant and standard is held by EOS and GOEIC and is `GAP` here.

## 13. Pillar 11: employment and skills

`GAP` for all Egyptian labour quantities. No employment, wage distribution, vacancy or skills-shortage series was retrieved, so no jobs figure is stated. The employment effect per dollar differs by an order of magnitude between capital-intensive refining and assembly, and the coefficient needed to convert substituted import value into jobs is plant data.

The one decision available without the missing data: expand in-plant training where component exports are already growing, because those employers already exist and already hire.

## 14. Pillar 12: national impact and three scenarios

Measured base: imports USD 94.70 bn, exports USD 44.85 bn, deficit USD 49.85 bn, candidates USD 27.50 bn (29.0%).

Let r be the share of candidate value replaceable inside existing capacity within three years. It is unknown and it is not 100%.

| Scenario | r | Gross import reduction | Share of 2024 deficit | Label |
|---|---|---|---|---|
| Conservative | 10% | USD 2.75 bn/yr | 5.5% | PROJECTION |
| Central | 20% | USD 5.50 bn/yr | 11.0% | PROJECTION |
| Ambitious | 30% | USD 8.25 bn/yr | 16.6% | PROJECTION |

Net saving is lower than gross in every case, most in the metals and plastics chains where the imported charge is the majority of material cost. The fraction is not assumed here.

Effects not captured: import concentration risk (partner-level concentration is being built), administrative cost, employment.

## 15. Data gaps and the official requests that close them

| Request | Data | Holder | Priority |
|---|---|---|---|
| DR-001 | Industrial production by product, HS6 or CPC mapped | CAPMAS | HIGH |
| DR-002 | Installed capacity and utilisation by plant and product | Ministry of Industry, IDA | HIGH |
| DR-003 | Licensed projects and products (investment map) | GAFI, IDA | MEDIUM |
| DR-004 | Factory survey of imported inputs and substitutability | FEI chambers | HIGH |
| DR-005 | ACI-to-release clearance times | Customs Authority, Nafeza | MEDIUM |
| DR-006 | Industrial electricity and gas tariff schedules as data | EgyptERA, Gas Regulatory Authority | HIGH |

Each is in `data/csv/data_gap_register.csv` with the format requested and the analysis it blocks.

## 16. Integrity statement

Every number in this paper traces to a source id in `sources/source_registry.csv` with a URL and an access date, or is labelled `ESTIMATE` or `PROJECTION` with its assumption stated in the same row. No import value, tariff, wage, shipping cost, capacity or investment figure was invented. No URL and no legal provision was fabricated. Where the evidence does not exist, the paper says so and names the institution that holds it.

The gap between 147 candidates and 2 verified products is the honest state of public evidence in Egypt today. Closing it is the first policy action, and it costs no new appropriation.
