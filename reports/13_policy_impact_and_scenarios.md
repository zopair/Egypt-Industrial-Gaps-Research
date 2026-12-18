# 13. National policy impact and three scenarios

Every number in this report is a `PROJECTION` built by arithmetic on a stated assumption. None of them is a forecast of what will happen, and none should be quoted without the assumption attached.

## The measured base

From official 2024 data (`data/csv/egypt_trade_totals.csv`, `data/csv/import_substitution_candidates.csv`):

- Total goods imports: USD 94.70 billion.
- Total goods exports: USD 44.85 billion.
- Goods deficit: USD 49.85 billion.
- Screened substitution candidates: 147 HS6 codes worth USD 27.50 billion, 29.0% of imports.
- Candidates with verified domestic capability: 2 products (steel semi-finished, and ethylene as upstream of ethylene glycol). The other 145 are unverified.

## The variable that decides everything

The share of candidate imports that could actually be replaced inside existing Egyptian capacity within three years. Call it **r**. It is unknown. It is not 100%: scrap and ore are inputs to existing steelmaking, palm and sunflower oil cannot be grown domestically, and cars depend on commercial allocation decisions by global manufacturers.

Three scenarios are shown as arithmetic on r. They are not recommendations.

| Scenario | Assumption for r | Gross import reduction, USD bn/yr | Share of the 2024 goods deficit | Label |
|---|---|---|---|---|
| Conservative | 10% of the candidate value | 2.75 | 5.5% | PROJECTION |
| Central | 20% of the candidate value | 5.50 | 11.0% | PROJECTION |
| Ambitious | 30% of the candidate value | 8.25 | 16.6% | PROJECTION |

## Gross is not net

The gross figures above are the value of imports no longer bought. The foreign currency actually saved is lower, because the replacement production imports inputs, equipment and possibly fuel:

```
net_saving = gross - imported_inputs - annualised imported_capital - fx_operating_costs
```

The coefficients to compute this are not published at product level. `data/csv/fx_savings_gross_net.csv` therefore carries gross values from official data and marks every net field `GAP` with the missing coefficient named. Any paper that reports the gross number as a saving is overstating it, and the overstatement is largest exactly in the chains with the biggest gross numbers: steel (imported ore and scrap), plastics (imported resin), copper (imported concentrate).

A rough sense of the scale of the correction, labelled as the illustrative estimate it is: in a metals chain the imported charge is typically the majority of the material cost, so the net saving per dollar of import replaced is a fraction of the gross. The fraction differs by chain and is not assumed here.

## What would make the scenarios real

1. The plant-level capacity and utilisation register (DR-002). Without it, r cannot be estimated, only assumed.
2. The imported-input coefficients per product (DR-001, DR-004), which convert gross to net.
3. The energy prices for the target chains (DR-006), because a substitution that consumes electricity at an unknown price cannot be shown to be viable.

## Non-economic effects that the scenarios do not capture

- **Import concentration risk.** Partner-level concentration per HS6 is being built (`data/csv/partner_concentration_hs6.csv`). A product imported from a single origin carries a supply risk that the value figures do not show.
- **Customs and administrative cost.** ACI compliance and clearance time affect working capital; unmeasured here (report 9).
- **Employment.** Not quantified; report 12 states why.

## The recommendation that survives all three scenarios

Whatever r turns out to be, the first action is the same: measure it. Publish the production register, publish clearance times, publish tariff and energy schedules as data, and survey the factories that would have to do the substitution. Those five actions cost no new appropriation, they are all inside existing institutional mandates, and each produces a number that today does not exist.

`data/csv/policy_actions.csv` holds them with owner, cost status, duration and KPI.
