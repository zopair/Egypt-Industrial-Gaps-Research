# 3. Factory capacity and asset utilisation: the verification stage

This report exists because of one rule: an import is not a gap until domestic capability is checked. It records what was verified, what was not, and the exact protocol to complete it.

## Verification protocol used

For each screened candidate, in descending order of 2024 import value:

1. Search for a named Egyptian producer of the specific product or its immediate upstream step.
2. Accept only a source that states capacity or output: a company disclosure, an annual report, a plant page, or an official register.
3. Record the product, producer, capacity, unit, source URL and date.
4. Assign `VERIFIED_PRODUCER_EXISTS`, `UPSTREAM_VERIFIED_PRODUCT_NOT_VERIFIED`, `NO_EVIDENCE_FOUND` or `GAP`.
5. Never convert absence of a search hit into a claim that production does not exist.

Dataset: `data/csv/factory_capability_verification.csv`.

## What was verified

| Product | HS6 | Producer | Verified capacity | Status |
|---|---|---|---|---|
| Iron and steel semi-finished products | 720719 | Ezz Steel, Al Ezz Flat Steel (Suez) | DRI 1.9 Mt/yr; electric arc furnace steel 2.8 Mt/yr molten; combined long and flat output 2.3 Mt/yr (rebar 1.1 Mt, HRC 1.2 Mt) | VERIFIED_PRODUCER_EXISTS |
| Ethylene (upstream of ethylene glycol) | 290531 | SIDPEC, Sidi Kerir Petrochemicals | Ethylene plant 300,000 t/yr, ethane/propane feed | UPSTREAM_VERIFIED_PRODUCT_NOT_VERIFIED |

Sources: ezzsteel.com plant page and sidpec.com plant page, accessed 2026-12-18. Both are the companies' own disclosures about their own assets, which is the strongest accessible class of capacity evidence, but they are self-reported and are not audited production.

## What was not verified

| Product | HS6 | 2024 imports, USD m | Status | Why it matters |
|---|---|---|---|---|
| Refined copper cathodes | 740311 | 1,236 | GAP | Downstream copper rod exists (Elsewedy United Metals); cathode smelting and refining not verified |
| Terephthalic acid (PTA) | 291736 | 336 | GAP | No producer found in search; absence of evidence only, and PET converters exist that must be asked |
| Medicaments | 300490 | 2,336 | NOT_VERIFIED | Egypt has a large domestic pharmaceutical industry; the import is a portfolio and API problem, not an absence of plants |
| Passenger cars | 870323, 870322 | 2,396 | NOT_VERIFIED | Assembly capacity exists (GB Corp and others); the question is local content and model allocation, which is commercial, not technical |
| Ferrous scrap | 720449 | 1,546 | MOVE_UPSTREAM | Imported as metallic charge for existing steel capacity |

## Why the register is thin, stated plainly

The Ministry of Industry, the Industrial Development Authority and CAPMAS hold plant-level capacity and utilisation registers. They are not published as open, machine-readable, product-coded data. Without them, a researcher can verify a handful of large listed companies and nothing else.

That is the honest limit of this stage: **2 products verified, 4 assessed and left open, 141 candidates untouched** out of 147. Presenting the remaining 141 as verified opportunities would be fabrication.

## The utilisation question

Capacity is only half the question. Asset utilisation decides whether substitution can happen without new capital. No public utilisation series was found at product level. The only utilisation evidence available for Egypt is at company level (listed producers' disclosures), which covers a small share of the industrial base.

Consequence for policy: a programme built on "spare capacity" cannot be designed from public data today. It can be designed after DR-002 in `data/csv/data_gap_register.csv` is answered.

## The minimum dataset needed to finish this report

1. Plant-level installed capacity by product, with the product mapped to HS6 or CPC (Ministry of Industry / IDA).
2. Actual output for the same product and year, so utilisation is computed rather than assumed (CAPMAS).
3. Technology and age of the line, because technical substitutability depends on it (IDA licensing records).
4. Imported-input dependence per plant, which only the plant itself can state (FEI chamber survey).

With those four, the 147 candidates become a ranked list of real opportunities with a conversion time and a technical risk per product. Without them, the correct output is this register, and that is what has been produced.
