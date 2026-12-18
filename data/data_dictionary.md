# Data dictionary

## `data/csv/egypt_trade_hs6_series.csv`

One row per HS6 code, year and flow, partner = World.

| Column | Type | Description |
|---|---|---|
| `hs6` | string(6) | HS 6-digit commodity code |
| `hs6_description` | string | Official HS description as served by Comtrade |
| `year` | integer | Reference year of the customs record |
| `flow` | enum | `import` or `export` |
| `value_usd` | decimal | Trade value in US dollars, as reported |
| `net_weight_kg` | decimal | Net weight in kilograms where reported |
| `quantity` | decimal | Quantity in the reported unit where supplied |
| `quantity_unit` | string | Unit abbreviation (e.g. `kg`, `m3`, `N/A`) |
| `unit_value_usd_per_kg` | decimal | Derived: value / net weight. `ESTIMATE`-grade, never an official figure |
| `value_flag` | enum | `REPORTED` or `ESTIMATED_BY_REPORTER` |
| `quantity_flag` | enum | `REPORTED` or `ESTIMATED_BY_REPORTER` |
| `reporter` | string | Reporting economy |
| `partner` | string | Partner economy (World for aggregate) |
| `classification` | string | Classification version used by the API |
| `data_status` | enum | See README vocabulary |
| `source` | string | Source name |
| `source_query` | string | Exact query string used to retrieve the series |
| `access_date` | date | Date the source was queried |

## `data/csv/egypt_trade_hs2_aggregates.csv`

Chapter-level roll-up derived from the HS6 series: `hs2`, `year`, import value, export value, trade balance.

## Register files

Each register carries `data_status`, a `confidence` field (`HIGH`/`MEDIUM`/`LOW`/`UNKNOWN`) and its `source_id`, so an official value is never confused with an estimate.
