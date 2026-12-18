# 4. Export opportunity and global demand

Export values: Egypt official customs data, UN Comtrade reporter 818, partner World, access date 2026-12-18. Dataset: `data/csv/export_opportunities.csv` (300 HS6 codes with 2024 exports of at least USD 20 million).

## Coverage note

Exports were retrieved for all five years 2020-2024 (3,070 to 3,338 HS6 codes per year). Year-on-year growth is computed for 2023 to 2024 and the five-year CAGR for 2020 to 2024 where a 2020 record exists; where it does not, the field is blank rather than assumed.

Export totals: USD 29.32 bn (2020), 43.64 (2021), 52.12 (2022), 42.55 (2023), 44.85 (2024). The 2022 peak has not been recovered.

## Egypt's largest 2024 exports

| HS6 | Product | 2024, USD m | YoY 2023-24 | CAGR 2020-24 |
|---|---|---|---|---|
| 710812 | Gold, non-monetary, unwrought | 3,244 | +77.6% | +2.6% |
| 271012 | Light petroleum oils | 3,012 | +1,169% | +9.3% |
| 270900 | Crude petroleum oils | 1,409 | -46.6% | +4.3% |
| 310210 | Urea | 1,407 | -18.7% | +6.2% |
| 740811 | Refined copper wire | 961 | +48.6% | +64.0% |
| 080510 | Oranges, fresh or dried | 893 | +12.3% | +7.4% |
| 852872 | Television reception apparatus | 778 | +15.6% | +1.8% |
| 721420 | Hot-rolled steel bars and rods | 630 | +99.7% | n/a (no 2020 record) |
| 854430 | Ignition wiring sets for vehicles | 539 | +21.3% | +31.9% |
| 252310 | Cement clinkers | 484 | +0.9% | +67.2% |

## What this composition means

The export base is narrow at the top and heavily weighted to gold, energy and one agricultural line. Gold at USD 3.24 billion is 7.2% of goods exports and is not an industrial capability. Petroleum oils and crude together are USD 4.42 billion. Urea is a genuine industrial export built on domestic gas, and it fell 18.7% year on year.

The genuinely industrial export clusters that show sustained growth are:

- **Copper wire (HS 740811): USD 961 m in 2024, 64% a year since 2020.** This is the strongest industrial export growth in the dataset, and it sits directly downstream of the cathode import gap: Egypt imports cathodes and exports wire.
- **Vehicle wiring sets (HS 854430): USD 539 m, 32% a year.** A component export inside global automotive value chains, not a vehicle export.
- **Steel long products (HS 721420): USD 630 m in 2024, roughly doubled year on year.** Built on domestic steelmaking capacity, which confirms the chapter 72 picture.
- **Cement clinker (HS 252310): USD 484 m.** Energy-intensive, and therefore exposed to the electricity and gas price path.

## Global demand: what this version can and cannot say

A proper export opportunity analysis needs world import demand by product, growth of that demand, and Egypt's market share in each destination. That requires either ITC Trade Map (registration required, excluded by design) or a full world-reporter pull from Comtrade, which the anonymous quota could not support in this pass.

What this version therefore does **not** claim:
- It does not name products as "opportunities" on the basis of Egyptian supply alone.
- It does not state a world market size for any product.

What it does claim, with the cited data: the products where Egypt already exports at scale and with sustained growth are the realistic base for an export expansion programme, because capability is demonstrated by the trade record rather than assumed. That shortlist is copper wire, vehicle wiring sets, steel long products, urea and processed food lines.

## The next analytical step, specified

For each shortlisted HS6, three queries are needed: world imports of the product by destination (Comtrade, reporter = each destination, partner = 0), Egypt's share in each destination, and the tariff that applies to Egypt in that destination (Egyptian Customs Authority and the relevant agreement text, since Market Access Map is excluded).

Those three fields are recorded as `GAP` in `data/csv/export_opportunities.csv` rather than filled with estimates.
