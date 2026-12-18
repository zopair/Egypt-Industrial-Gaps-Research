# Limitations

## Trade data

- Egypt's 2025 annual HS6 data was not published in UN Comtrade at the access date (2026-12-18). The series stops at 2024. Any 2025 or 2026 figure in this repository is a `PROJECTION` or is absent.
- The anonymous quota limited how much could be retrieved per session; the full 2020-2024 series for both flows was completed across sessions, so no year is missing in the published data.
- The public preview endpoint caps each response at 500 rows. Retrieval was batched; the validation script checks per-year HS6 counts and key uniqueness, but a code that Comtrade never returned cannot be detected this way.
- Reporter-flagged estimated values (`isValueEstimated`, `isQtyEstimated`) are preserved per row. Where the reporter flagged a value, the unit value derived from it is weaker than a reported value.
- Unit values are derived as value divided by net weight. For codes where weight is not reported, the unit value is blank rather than estimated.

## Domestic production

This is the largest limitation in the study. There is no accessible, public, HS6-linked register of Egyptian industrial production or installed capacity. CAPMAS publishes industrial statistics at aggregate levels and in publications that are not open machine-readable data; the Ministry of Industry and the Industrial Development Authority hold plant-level capacity registers that are not public.

Consequences:
- The 147 screened candidates are candidates, not confirmed gaps.
- Only a handful of products could be verified in this pass, each against a named producer disclosure.
- Any statement of the form "Egypt imports X and could make it locally" requires the capability register, and is marked `GAP` until then.

## Market access and tariffs

ITC Trade Map and Market Access Map require registration and were excluded by design. Tariff lines are therefore not analysed in this version. The Egyptian tariff schedule and preferential agreement rates must be read from the Egyptian Customs Authority and the relevant agreement texts before any market-access conclusion is drawn.

## Cost benchmarks

- Industrial electricity for Egypt is reported from a secondary source describing the August 2024 schedule; the primary schedule is published by EgyptERA and must replace it before ministerial use.
- Cross-country business electricity prices come from an aggregator series covering a multi-year average, while the Egyptian figure is a tariff for a specific date. The comparison is order-of-magnitude only.
- Natural gas prices for industry were not retrievable in machine-readable form from the Gas Regulatory Authority bulletins in this pass. They are recorded as `GAP`, not estimated.
- Minimum wages: Egypt (official, EGP 7,000 from 1 March 2025) and Turkey (official, 2025 table) are verified. Morocco and Vietnam are `GAP` in this version.

## Legal

- Investment Law 72 of 2017 is recorded from a secondary summary of Article 11 only. The exact tiers, eligible activities and conditions must be quoted from the Official Gazette text. Nothing in this repository should be cited as the legal text itself.
- The Advance Cargo Information system is recorded from the Egyptian Customs Authority's own page, including its legal basis (Article 39, Customs Law 207 of 2020) and its mandatory start date for sea shipments (1 October 2021).
- No legal provision is paraphrased beyond what the cited source states.

## Method

- The substitution logic classification is analyst judgement from HS descriptions. It is marked `ANALYST_CLASSIFICATION` with medium confidence.
- The screen score is a review-ordering device, not a feasibility model.
- Scenario numbers are arithmetic on a stated assumption, not forecasts.
