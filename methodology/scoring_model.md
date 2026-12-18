# Scoring model

## What the screen score is, and what it is not

`screen_score` ranks candidates for human review. It is not a forecast of feasibility and it is not a policy priority. It combines three measurable things:

```
screen_score = 20 * min(import_2024_usd / 1e9, 5)      # size, capped at 100 points
             + 0.75 * min(max(cagr_2020_2024_pct, -10), 40)   # direction of travel
             + 15 * (1 - min(export_import_ratio_2024, 1))    # weak domestic export presence
```

Caps exist because an uncapped size term lets one commodity dominate the list and an uncapped growth term rewards products that grew from almost nothing.

## Ordering used in the published dataset

`import_substitution_candidates.csv` is sorted by 2024 import value, not by score, so a reader can see the money first. `screen_rank` follows that order. The score is carried as an attribute.

## Verification status vocabulary

| Status | Meaning |
|---|---|
| `VERIFIED_PRODUCER_EXISTS` | A named producer and a disclosed capacity were found for the product or its immediate upstream step |
| `UPSTREAM_VERIFIED_PRODUCT_NOT_VERIFIED` | Capacity exists for a precursor, not for the product itself |
| `NO_EVIDENCE_FOUND` | Searches returned no producer; this is absence of evidence, not evidence of absence |
| `GAP` | The verification was not attempted or could not be completed from accessible sources |
| `NOT_VERIFIED` | Default state for every screened candidate until stage two reaches it |

## Confidence rules

- `HIGH`: official statistical source, or a producer's own disclosure of its own capacity.
- `MEDIUM`: a named secondary source reporting an official figure, or an analyst classification from a clear textual basis.
- `LOW`: derived value whose inputs are mixed in date or method.
- `UNKNOWN`: no basis.

## Scenario model

`reports/13_policy_impact_and_scenarios.md` presents three scenarios. Every scenario number is labelled `PROJECTION` and depends on an explicit assumption about the share of candidate imports that can actually be replaced inside existing capacity. That share is unknown until the capability register is complete, so the scenarios are presented as arithmetic on a stated assumption, not as forecasts of what will happen.
