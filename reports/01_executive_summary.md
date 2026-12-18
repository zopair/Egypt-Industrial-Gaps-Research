# 1. Executive summary

**Research initiative and compilation: Aly Hussein Zopair.** All trade values are Egypt's officially reported customs data as published by UN Comtrade (reporter 818, partner World), retrieved 2026-12-18. Nothing in this summary is estimated unless it says so.

## What the data shows

Egypt imported **USD 94.70 billion** of goods in 2024 against **USD 44.85 billion** of exports, a goods deficit of **USD 49.85 billion**, the widest of the five years. Imports were USD 70.44 billion in 2020, USD 89.21 billion in 2021, USD 96.19 billion in 2022 and USD 84.22 billion in 2023, so the 2024 level is below the 2022 peak but 34% above 2020. Exports were USD 29.32 billion in 2020, 43.64 in 2021, 52.12 in 2022, 42.55 in 2023 and 44.85 in 2024, which means the 2024 deficit is wider than 2022 because exports fell while imports held.

The composition of the increase matters more than the level. Between 2020 and 2024 the largest absolute increases were energy and food staples, not industrial inputs:

| HS6 | Product | 2024 imports, USD m | Change vs 2020, USD m |
|---|---|---|---|
| 271012 | Light petroleum oils and preparations | 7,106 | +5,633 |
| 271111 | Liquefied natural gas | 4,901 | +4,512 |
| 271019 | Other petroleum oils | 2,139 | +1,888 |
| 100119 | Durum wheat | 4,390 | +1,174 |
| 740311 | Refined copper cathodes | 1,236 | +807 |
| 720449 | Ferrous waste and scrap | 1,546 | +782 |
| 260112 | Agglomerated iron ores | 1,641 | +744 |

Chapter 27 (mineral fuels and energy) alone is **USD 16.99 billion, 17.9% of 2024 imports**, and Egypt exported only USD 5.59 billion of the same chapter.

## Where industrial substitution actually sits

Applying the screen in `methodology/methodology.md` to 906 HS6 codes with imports of at least USD 10 million produces **147 candidates worth USD 27.5 billion, 29.0% of 2024 imports**. Of those, 81 are industrial inputs, 53 are capital goods and 13 are processed food inputs. The largest are medicaments (USD 2,336 m), ferrous scrap (USD 1,546 m), passenger cars (USD 1,452 m and USD 944 m in two engine classes), palm oil (USD 1,243 m), refined copper cathodes (USD 1,236 m), steel semi-finished products (USD 777 m), sunflower oil (USD 727 m) and communication apparatus (USD 676 m).

These are candidates, not gaps. The distinction is not academic: iron and steel semi-finished products grew 30% a year while Ezz Steel's Suez complex reports 1.9 Mt/yr of direct reduced iron, 2.8 Mt/yr of electric arc furnace steel and 2.3 Mt/yr of finished output. Import presence there reflects product mix and input economics, not a missing industry.

## What could not be established

The single largest gap is domestic production data. There is no public, HS6-linked register of Egyptian industrial output or installed capacity. That is why this repository reports **147 screened candidates and a small number of verified producers**, not 50 to 100 verified substitution opportunities. Reaching that number requires the four official data requests in `data/csv/data_gap_register.csv`, above all the plant-level capacity and utilisation register held by the Ministry of Industry and the Industrial Development Authority.

## Cost competitiveness

Industrial electricity was priced at **EGP 1.74 to 2.34 per kWh** from the August 2024 schedule (secondary reporting of the official schedule; primary EgyptERA table pending). Aggregator business electricity prices for comparison are USD 0.135/kWh in Turkey, USD 0.111 in Morocco and USD 0.078 in Vietnam. The Egyptian minimum wage for the private sector is **EGP 7,000 per month from 1 March 2025** (official); Turkey's 2025 net minimum wage is **TRY 22,104.67** (official). Morocco and Vietnam wage figures and Egyptian industrial gas prices are recorded as `GAP`, not estimated.

## What a minister can act on now, at no new budget

1. Publish an HS6-linked industrial production register (CAPMAS with the Ministry of Industry). Without it, every import-substitution decision rests on inference.
2. Publish ACI-to-release clearance times monthly from Nafeza data the Customs Authority already holds.
3. Publish industrial electricity and gas tariff schedules as data tables with effective dates.
4. Run a chamber survey through the Federation of Egyptian Industries on which imported inputs factories can technically replace, and in what time.
5. Pilot substitution only where capability is verified, and publish gross and net foreign currency saving per product.

Each action, its owner, cost status, duration and KPI is in `data/csv/policy_actions.csv`.
