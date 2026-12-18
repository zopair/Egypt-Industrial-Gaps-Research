# 16. Verified import substitution: what can be claimed today

Dataset: `data/csv/import_substitution_verified.csv` (21 products: 1 class A, 20 class B). Full verification file: `industrial_capacity_verification.csv`.

## The claim this report makes, and the one it refuses

It claims: for 21 products, a named Egyptian company makes the product or its immediate specification, and the capacity or output is documented.

It refuses: to state that the import would fall if those plants produced more. That requires utilisation, specification coverage and price, none of which are public.

## Class A

**HS 720719, steel semi-finished of non-rectangular cross-section, USD 777 m imported in 2024, growing 30.4% a year since 2020.**
Suez Steel's Steel Melting Plant 2 documents 1,280,000 t/yr of design capacity including round billets 220-400 mm, and Plant 1 adds 800,000 t/yr. The form is proven; the volume allocated to it is not published.

Reading this correctly: Egypt both imports USD 777 m of semi-finished steel and operates roughly 2.1 Mt/yr of billet casting capacity at one company. The import is a mix, grade and price outcome, not an absence of capability.

## Class B, by sector

**Petrochemicals and plastics.** Polyethylene (390110): SIDPEC 225,000 t/yr PE and ETHYDCO 400 KTA ethylene/PE complex; the density grade is the open question. Polystyrene (390319): Estyrenics exists, capacity undisclosed.

**Steel.** Flat products (720837, 720851): Ezz Steel 2,300,000 t/yr hot strip; the thickness and grade split is not published.

**Textiles.** Polyester filament yarn (540247, 540246, 540233): Misrayon produces POY and textured polyester filament from imported PTA and MEG. This is the most useful finding in the file, because it links three import lines into one chain: PTA (USD 336 m), MEG (USD 166 m) and filament yarn.

**Pharmaceuticals.** Medicaments (300490, 300410, 300420) and antibiotics (294190): a large formulation base exists, one EU-approved site alone reporting 206 million units/yr. The gap is portfolio and imported active ingredients, which is a different programme from building capacity.

**Vehicles and components.** Cars and chassis (870323, 870322, 870324, 870421, 870600): assembly plants exist (GB Corp Prima, GB Bus, Citi; Nissan Egypt). Parts (870899, 870829): the component tier is proven by USD 539 m of vehicle wiring-set exports growing 32% a year.

**Tyres.** (401110): about 1.5 m of roughly 10 m tyres consumed domestically in FY2022 were made locally, and a new complex targets 24 m units. This is a case where announced capacity may change the import picture within two years.

**Paper.** Printing and writing paper (480255): Qena Paper and other mills. Tobacco (240399) was moved to class E: a domestic tobacco industry is well known, but no source read here documents processing of that specific form, so it cannot sit in a verified list.

## The chain that deserves the first technical study

Polyester: PTA (imported, USD 336 m) plus MEG (imported, USD 166 m) plus a verified fibre and filament producer (Misrayon) plus a fabric import bill of USD 301 m in knitted and pile fabrics and USD 115 m in woven synthetics.

Every link is documented. The missing link is upstream: no PTA plant and no MEG unit were verified in Egypt. That makes the polyester chain the clearest case in the whole dataset for a serious pre-feasibility study, and it is a study, not a claim.

## What is not in this report

- No saving is calculated. Gross import values are official; net saving needs imported-content coefficients that are not public (`data/csv/fx_savings_gross_net.csv`).
- No product is presented as a gap when the verified capability is upstream or downstream of it.
- No investment figure, conversion time or capacity utilisation is stated for any product where a source did not state it.
