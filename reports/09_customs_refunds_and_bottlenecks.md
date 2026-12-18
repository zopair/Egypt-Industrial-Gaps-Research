# 9. Customs, export refunds and administrative bottlenecks

Dataset: `data/csv/bottleneck_register.csv`.

## Verified: the Advance Cargo Information system

The Egyptian Customs Authority states on its own service page that the Advance Cargo Information system (ACI) is a customs system established under Article 39 of Customs Law No. 207 of 2020, that it became mandatory for sea shipments on 1 October 2021, and that it operates under Minister of Finance decisions 38/2021 and 222/2021. Cargo that does not complete ACI is not released.

What this means operationally: the importer must register and transmit shipment data before the goods sail, and any error is discovered before arrival. For a factory importing inputs, ACI shifts the compliance burden earlier in the cycle and makes data accuracy a precondition for production continuity.

Status: `OFFICIAL_REPORTED`, HIGH confidence for existence, legal basis and start date.

## Not verified: how long clearance actually takes

No official clearance-time statistic was retrieved. The register records this as `GAP` (BN-002). This is the single most important missing number in the bottleneck analysis, because the entire cost of the administrative burden is a function of days.

The data exists inside the system: Nafeza processes every declaration and therefore holds arrival, registration, inspection and release timestamps. Publishing a monthly median and 90th percentile by port and HS chapter would cost the Authority nothing and would let industry and the Ministry measure the effect of any reform.

## Export refunds

Status `UNVERIFIED`, LOW confidence. Business press reported during 2024 that a new export support programme would apply from July 2024, with local value added as the principal criterion, and that support rates were cut substantially. No decree was retrieved, so this repository states no rate.

For an import substitution programme the relevance is direct: if refunds reward audited domestic value added, then a factory that replaces an imported input with a local one increases its refund base. If refunds reward gross export value regardless of origin, they subsidise imported content. Which of the two applies is a factual question about the decree in force, and it is currently unanswered here.

## Other bottlenecks named in the pillars

| Bottleneck | Status | What would evidence it |
|---|---|---|
| Pre-shipment registration burden (ACI) | VERIFIED as a requirement; cost unmeasured | clearance-time statistics (DR-005) |
| Inspection and testing delays | GAP | Customs and GOEIC inspection turnaround data |
| Standards and conformity assessment for imported inputs | GAP | GOEIC and EOS data on testing times and rejection rates |
| Port dwell time | GAP | port authority statistics |
| Foreign currency availability for input imports | GAP | CBE data on letters of credit and priority allocation |

None of these are asserted in this repository as measured facts. They are listed so the next phase of work has named targets.

## The zero-budget reform that follows directly

Publish what the system already records. A monthly clearance-time table by port and chapter, from Nafeza, turns an anecdotal complaint into a measured baseline, and makes any subsequent reform assessable. It is registered as PA-03 in `data/csv/policy_actions.csv`, with a KPI of median clearance days published monthly, and no new appropriation.
