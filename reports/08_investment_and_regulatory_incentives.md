# 8. Investment, tax and regulatory incentives

Dataset: `data/csv/legal_incentives.csv`. The rule applied throughout: a provision is recorded only as far as the cited source states it, and the status of the text is recorded with it.

## Investment Law No. 72 of 2017

| Item | Record |
|---|---|
| Instrument | Investment Law No. 72 of 2017, amended by Law No. 160 of 2023 |
| Provision recorded | Article 11, special investment incentive |
| What the accessible source states | Projects established after the law came into force, in accordance with the investment map, are granted an additional deduction incentive; the deduction may not exceed 80% of paid-up capital at the activity start date; the incentive period may not exceed seven years |
| Text status | PARTIAL_SECONDARY. Read from GAFI and IDA guidance documents, not from the Official Gazette |
| Confidence | MEDIUM |
| What is not recorded here | The percentage tiers by region and activity, the eligible activity list, and the conditions attached to each tier. These must be quoted from the Official Gazette text |

The law text PDF is published on the government investment portal (investinegypt.gov.eg). Any ministerial paper that cites specific percentages must cite that text, not this repository.

## General incentives

Recorded as `GAP`. The general incentive articles were not verified in this pass. No figure is stated.

## Customs Law No. 207 of 2020 and the Advance Cargo Information system

| Item | Record |
|---|---|
| Instrument | Customs Law No. 207 of 2020 |
| Provision | Article 39, Advance Cargo Information (ACI) |
| What the Customs Authority states | ACI is a customs system under Article 39 of the law; mandatory application to sea shipments from 1 October 2021; governed also by Minister of Finance decisions 38/2021 and 222/2021 |
| Text status | OFFICIAL_WEB_PAGE (the Authority's own service page) |
| Confidence | HIGH for the existence, legal basis and start date; the procedural detail sits in the referenced decisions |

## Export incentives

Recorded as `UNVERIFIED`. Arabic business press reported during 2024 that a new export support programme would apply from July 2024 with local value added as the main criterion, and that support levels were cut substantially relative to the previous programme. No decree text was retrieved, so no rate, cap or eligibility rule is stated in this repository. See report 9.

## What the incentive picture actually implies for a substitution programme

Three points follow from what is verified, without needing the unverified parts:

1. **The binding constraint is not the tax rate.** A project that cannot source its input locally at a competitive price does not become viable because of a deduction. The candidate list in report 2 shows the problem is input cost and capability, not tax.
2. **The incentive that matters most for import substitution is administrative speed.** ACI is mandatory and pre-shipment. Its clearance performance decides the working capital tied up in imported inputs, which for a converter is often larger than the tax saving.
3. **The incentive architecture cannot be evaluated from public data.** Eligibility lists, the investment map, and granted incentive values are held by GAFI and IDA and are not published in a form that allows computing effective tax rates by activity. That is a transparency gap, and closing it costs nothing.

## Requests that would close the gaps

| Gap | Holder | Request |
|---|---|---|
| Exact Article 11 tiers and conditions | GAFI / Official Gazette | cite the Gazette text in the repository |
| General incentives (Articles 12-14 as reported) | GAFI | same |
| Investment map and eligible activities | GAFI | machine-readable list with activity codes |
| Granted incentive values by project | GAFI, Ministry of Finance | aggregate by activity and region, not firm-level |
| Export support decree in force | Ministry of Finance, Export Development Fund | the decree text and the current rate table |

These are registered as DR-003 and related rows in `data/csv/data_gap_register.csv`.
