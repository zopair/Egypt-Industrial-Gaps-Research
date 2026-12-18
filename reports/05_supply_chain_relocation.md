# 5. International supply chain relocation

## What this report can and cannot evidence

Relocation is a claim about investment decisions: which production moved, from where, to where, and why. The evidence that would settle it is project-level foreign direct investment data (fDi Markets, UNCTAD investment statistics, GAFI project registers) and customs data showing a shift in sourcing origin over time.

This study has the customs side partially and the investment side not at all. So this report states what the trade record shows, and registers the rest as a gap rather than repeating the relocation narrative that circulates in policy speeches.

## What the trade record shows

From Egypt's 2024 import structure (`data/csv/egypt_trade_totals.csv`, `data/csv/hs2_chapter_profile_2024.csv`):

- Machinery (chapter 84) imports USD 7.18 billion against exports of USD 0.46 billion. This is the single largest industrial asymmetry in the data and the most plausible target for relocation-driven localisation, because machinery demand is domestic and continuous.
- Electrical and electronic equipment (chapter 85) imports USD 6.24 billion against exports of USD 3.00 billion. Unlike machinery, this chapter already has a two-way flow, which means assembly and component capability exists and the marginal decision is about depth of localisation, not presence.
- Vehicles (chapter 87) imports USD 4.88 billion against exports of USD 0.24 billion, while vehicle wiring sets (HS 854430) are a USD 539 million export growing 32% a year. Egypt is inside the automotive value chain as a component supplier, not as a vehicle producer.

That combination, component export strength with finished-goods import dominance, is the signature of a country that has won outsourcing contracts at the component tier and has not yet converted them into vehicle-level assembly content.

## What is missing

| Question | Evidence needed | Holder | Status |
|---|---|---|---|
| How much production relocated to Egypt in 2020-2025, by sector and origin country | project-level FDI announcements with capex and jobs | GAFI, fDi Markets, UNCTAD | GAP |
| Which imported products come from a single dominant origin, indicating concentration risk | partner-level import data by HS6 | UN Comtrade partner dimension | DONE for the 39 largest candidates: median top-3 share 72%, several textile inputs above 90% from China (`data/csv/partner_concentration_hs6.csv`) |
| Whether Egypt's export growth in components reflects relocation or existing contracts | contract and buyer data from the exporting firms | FEI chambers, company disclosures | GAP |
| Cost of relocation to Egypt versus Morocco, Turkey and Vietnam | wage, energy, logistics and tax comparison at product level | this study partially; see report 7 | PARTIAL |

## Why this matters for the ministerial decision

A relocation strategy that is not anchored in verified project data turns into an incentive auction: offering tax treatment to attract investment that may have come anyway. The defensible sequence is the reverse: identify the HS6 codes where Egypt already exports components at scale, establish which imported inputs those exporters still buy abroad, and target those specific inputs. That sequence uses data Egypt already holds.

The three concrete steps are already in `data/csv/policy_actions.csv` (PA-01, PA-02, PA-05) and do not require a new budget line.
