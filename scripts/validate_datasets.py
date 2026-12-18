#!/usr/bin/env python3
"""Local validation for the Egypt Industrial Gaps Research datasets.

GitHub Actions billing is stopped on this account, so validation runs locally.
Run from the repository root:  python3 scripts/validate_datasets.py
Every result printed here is locally measured on the committed files.
"""
import csv, json, os, sys
from collections import Counter, defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, 'data', 'csv')
fails, warns = [], []

def rows(name):
    p = os.path.join(DATA, name)
    with open(p, newline='') as f:
        return list(csv.DictReader(f))

def check(name, cond, msg):
    (fails if not cond else []).append('%s: %s' % (name, msg)) if not cond else None

# 1. trade series
s = rows('egypt_trade_hs6_series.csv')
print('egypt_trade_hs6_series.csv rows: %d' % len(s))
keys = [(r['hs6'], r['year'], r['flow']) for r in s]
dups = [k for k, c in Counter(keys).items() if c > 1]
print('  duplicate (hs6, year, flow) keys: %d' % len(dups))
if dups: fails.append('trade series: %d duplicate keys' % len(dups))
bad = [r['hs6'] for r in s if not (len(r['hs6']) == 6 and r['hs6'].isdigit())]
print('  malformed HS6 codes: %d' % len(bad))
if bad: fails.append('trade series: malformed HS6 codes')
by = defaultdict(int)
for r in s:
    by[(r['flow'], int(r['year']))] += 1
for k in sorted(by):
    print('  %s %s: %d HS6 codes' % (k[0], k[1], by[k]))
missing_src = [r for r in s if not r['source_query'] or not r['access_date']]
print('  rows missing source_query or access_date: %d' % len(missing_src))
if missing_src: fails.append('trade series: rows without provenance')

# 2. totals consistency
t = {r['year']: r for r in rows('egypt_trade_totals.csv')}
for y, r in t.items():
    ssum = sum(float(x['value_usd'] or 0) for x in s if x['flow'] == 'import' and x['year'] == y)
    printed = float(r['import_value_usd'])
    diff = abs(ssum - printed)
    rel = diff / printed * 100 if printed else 0
    ok = rel < 0.5
    print('  %s import total: series %.2f vs totals file %.2f (%.4f%% diff) %s' % (y, ssum, printed, rel, 'OK' if ok else 'MISMATCH'))
    if not ok: fails.append('totals: %s import mismatch %.2f%%' % (y, rel))

# 3. registers
for name, idcol, statuses in [
    ('import_substitution_candidates.csv', 'hs6', None),
    ('export_opportunities.csv', 'hs6', None),
    ('factory_capability_verification.csv', 'capability_id', None),
    ('data_gap_register.csv', 'request_id', None),
    ('policy_actions.csv', 'action_id', None),
    ('cost_benchmarks.csv', 'benchmark_id', None),
    ('legal_incentives.csv', 'legal_id', None),
    ('bottleneck_register.csv', 'bottleneck_id', None),
    ('fx_savings_gross_net.csv', 'fx_id', None),
    ('conversion_matrix.csv', 'cm_id', None),
]:
    r = rows(name)
    ids = [x[idcol] for x in r]
    dup = [i for i, c in Counter(ids).items() if c > 1]
    status = Counter(x.get('data_status', '') for x in r)
    print('%s rows: %d, duplicate ids: %d' % (name, len(r), len(dup)))
    print('   status mix: %s' % dict(status))
    if dup: fails.append('%s: duplicate ids' % name)
    gap_no_note = [x for x in r if x.get('data_status') == 'GAP' and len(x.get('notes', '')) < 15]
    if gap_no_note: fails.append('%s: GAP rows without a note' % name)

# 4. candidates must not contain primary commodities
prim = [x for x in rows('import_substitution_candidates.csv') if x.get('substitution_class') == 'PRIMARY_COMMODITY']
print('candidates classified PRIMARY_COMMODITY (must be 0): %d' % len(prim))
if prim: fails.append('candidates: primary commodities present')

# 5. source ids referenced must exist in the registry
srcs = {x['source_id'] for x in csv.DictReader(open(os.path.join(ROOT,'sources','source_registry.csv')))}
refs = set()
for f in os.listdir(DATA):
    if not f.endswith('.csv'): continue
    for x in rows(f):
        v = x.get('source_id', '') or ''
        for part in v.replace('/', ',').split(','):
            part = part.strip()
            if part.startswith('SRC-'):
                refs.add(part)
missing = sorted(r for r in refs if r not in srcs)
print('source ids referenced: %d, missing from registry: %s' % (len(refs), missing or 'none'))
if missing: fails.append('registry: missing source ids %s' % missing)

print('\nFAILURES: %d' % len(fails))
for f in fails: print('  -', f)
print('RESULT:', 'PASS' if not fails else 'FAIL')
sys.exit(0 if not fails else 1)
