# 6. Industrial raw materials and domestic value addition

## The structural fact

Egypt's 2024 imports include USD 1,546 million of ferrous waste and scrap (HS 720449), USD 1,641 million of agglomerated iron ores (HS 260112) and USD 1,236 million of refined copper cathodes (HS 740311). At the same time Egypt exported USD 630 million of hot-rolled steel bars and rods and USD 961 million of refined copper wire.

Read together, these four lines describe a processing economy that imports its metallic charge and exports semi-finished and finished metal. That is not a weakness in itself. It becomes a weakness only if the value added per tonne is low and the imported charge is exposed to price and freight shocks.

## Where value is added and where it leaks

| Chain | Import side (2024) | Export side (2024) | Reading |
|---|---|---|---|
| Steel | scrap 1,546 m + iron ore 1,641 m + semi-finished 777 m | bars and rods 630 m + flat products 483 m + other steel exports | charge imported, long products exported |
| Copper | cathodes 1,236 m | wire 961 m | one refining step missing between cathode and wire |
| Plastics | polymers imported (chapter 39 imports 4.53 bn) | chapter 39 exports 2.59 bn | conversion capacity exists, resin imported |
| Fertilisers | gas feedstock | urea 1,407 m | domestic gas converted to export product |
| Petrochemicals | chapter 29 imports 2.63 bn, exports 0.21 bn | | very weak export position in organic chemicals |

The copper chain is the clearest single case in the dataset: Egypt imports cathodes and exports wire, so the smelting and refining margin is earned elsewhere. The chapter 29 position is the weakest: USD 2.63 billion of organic chemical imports against USD 0.21 billion of exports.

## Value addition: what can be measured, and what cannot

Measured, from official trade data:
- Export unit values can be compared with import unit values for the same HS6 where both exist, which shows whether Egypt exports a more or less processed version of the same product. This is computed in `data/csv/hs6_import_profile_2024.csv` (unit value fields are in the series dataset) and is available per code.
- The ratio of a chapter's exports to its imports is a coarse value-addition proxy. Chapter 39 is 0.57, chapter 72 is 0.43, chapter 74 is 0.45, chapter 29 is 0.08.

Not measurable from accessible sources:
- Domestic value added per product. That requires an input-output table at product level, which CAPMAS produces at aggregate sector level only.
- Imported content of Egyptian exports. Same constraint.

Both are recorded as `GAP` and requested in `data/csv/data_gap_register.csv` (DR-001, DR-004).

## The specific decision this supports

For each chain, the choice is between importing the charge and importing the intermediate. The data says:

- **Copper:** the missing step is cathode refining. Before recommending it, the capability register must confirm whether any refining capacity exists (currently `GAP`), and the electricity intensity of refining must be priced against the industrial tariff in report 7.
- **Steel:** capacity is verified and large. The decision is about metallic charge economics, not about building capacity.
- **Plastics:** conversion capacity is verified by the export flow. The decision is about resin supply, which is an investment question in crackers, not a factory-level one.
- **Organic chemicals:** the weakest position in the data. Any move here is a new-investment decision with a long lead time, and should not be presented as a quick substitution.

## What must not be claimed

No domestic value added percentage is reported in this repository for any product. The numbers above are trade ratios, which are observable, not value-added estimates, which are not.
