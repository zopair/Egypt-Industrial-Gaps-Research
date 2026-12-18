# 15. Factory conversion opportunities

Dataset: `data/csv/factory_conversion_opportunities.csv` (14 products, class C). Supply gaps: `data/csv/domestic_supply_gaps.csv` (36 products, classes A, B and C).

## What class C means

A product is class C when a process of the same family is known to operate in Egypt, but no producer of the specific line was verified. Conversion is therefore plausible, not established. Nothing in this file is an investment recommendation.

| Product group | HS6 | Import value 2024, USD m | Line type that would be needed | Why it is a conversion candidate |
|---|---|---|---|---|
| Knitted and pile fabrics | 600690, 600192 | 301 | Circular or flat knitting, dyeing, finishing | Apparel export base implies knitting capacity; import concentration above 90% from China suggests the specification is not made locally |
| Woven synthetic fabrics | 551219 | 115 | Weaving, dyeing, finishing | Textile finishing exists; this construction unverified |
| Paper and board converting | 481920, 480257 | 202 | Carton converting, paper machine grades | Mills and converters operate in Egypt |
| Plastics film and articles | 392190, 392690 | 395 | Extrusion, thermoforming, injection | Large converter sector |
| Appliance assembly and parts | 841810, 841590, 845090, 841869 | 386 | Assembly lines, metal forming, foaming, controls | Appliance assembly exists in Egypt |
| Processed food | 160414, 190110, 230990 | 332 | Canning, spray drying, feed milling | Food processing sector exists |

## What a conversion actually requires

Four things, and the data currently supports none of them fully:

1. **Specification match.** The buyer's specification must be met by the existing line, or the line must be modified. No public source states this for any of the 14.
2. **Qualification.** Certification and buyer approval take months, and in regulated chains they gate the sale regardless of capacity (report 11).
3. **Utilisation.** A line running at full capacity cannot absorb anything. No utilisation figure exists publicly for any Egyptian plant (report 14).
4. **Cost basis.** No documented capex figure was found for any of these conversions, so every capex field is `GAP`. Inventing one would create a number that looks like a plan.

## What the ministry can do without a study budget

Ask the chambers. The Federation of Egyptian Industries chambers know which member plants have which lines and which are underloaded. A structured survey (DR-004) asking each plant four questions, line type, current utilisation band, imported inputs it could replace, and certificates held, would convert this file from "plausible" to "named plant, named line".

That is the single highest-return action in the programme, because it costs nothing and it is the only route to a real conversion pipeline.

## Ranking caution

The 14 products are ordered by import value in the dataset for readability only. Ordering by import value would repeat the phase-1 error of treating size as opportunity. The real ranking requires utilisation, specification match and qualification time, all three of which are `GAP`.
