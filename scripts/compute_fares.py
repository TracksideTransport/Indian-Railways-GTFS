#!/usr/bin/env python3
"""Compute Vande Bharat Chair Car / Executive fares from the Railway Board table, calibrated to official observations.

Model (reproduces all 24 official rows observed on 28 Nov 2026, see data/fares/fare_check.md):
  total_without_catering = base + reservation + superfast + GST
  base         slab lookup on the charged km. Source order per (train, class, slab):
               1. official_observed        a base seen on the IR fare enquiry for THIS train in that slab
               2. official_observed_partner_train  the same slab observed on the paired train (22225<->22226), an estimate
               3. scan_table               Railway Board CC 24 of 2025 table as transcribed (vb_basic_fare_table_2025-12-26.csv)
  reservation  CC 40 / EC 60;  superfast CC 45 / EC 75
  GST          empirical: S=base+reservation+superfast; gst = floor(S/20) if S mod 20 <= 2 else ceil(S/20)
               (i.e. 5% rounded up only when the fraction is >= 0.15). Fits all 24 official rows (residues 3..19 round up,
               0..2 round down); the mechanism is not documented by IR; residues 7, 8, 11, 14, 15 were never observed.
  distance     whole km. 22225/22226: ceil(|tariff chainage difference|) using data/fares/tariff_chainage.csv, a chainage
               fitted so that every official distance is reproduced (scripts/fit_chainage.py). Other services: only the
               end-to-end OD with a distance from a published sample (data/fares/tariff_distance_overrides.csv).
  suburban     no fare for pairs inside the Mumbai suburban area (data/fares/suburban_areas.csv).
  catering     NOT computed; official observed catering is attached only for the exact (train, from, to, class) observed.
Outputs: data/fares/computed_fares.csv and data/fares/fare_check.md
"""
import csv, math, os, collections
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = lambda *p: os.path.join(ROOT, 'data', *p)
rd = lambda p: list(csv.DictReader(open(p, newline='', encoding='utf-8')))
TABLE = [(int(r['km_from']), int(r['km_to']), int(r['ac_chair_car_inr']), int(r['executive_class_inr'])) for r in rd(D('fares', 'vb_basic_fare_table_2025-12-26.csv'))]
RES = {'CC': 40, 'EC': 60}; SF = {'CC': 45, 'EC': 75}

def slab_of(km):
    for a, b, cc, ec in TABLE:
        if a <= km <= b: return (a, b), {'CC': cc, 'EC': ec}
    return None, None

def gst(s): return (s + 17) // 20          # ceil(S/20) when S mod 20 >= 3 else floor(S/20)

svcs = rd(D('feed_services.csv'))
partner = {}
for s in svcs: partner[s['train_a']] = s['train_b']; partner[s['train_b']] = s['train_a']

# ---- official observations
obs_rows = [r for r in rd(D('fares', 'official_observed.csv')) if r['status'] == 'ok']
obs = {(r['train_number'], r['from_code'], r['to_code'], r['class']): r for r in obs_rows}
obs_base = {}                              # (train, class, slab) -> base
for r in obs_rows:
    slab, _ = slab_of(int(r['dist_km'])); k = (r['train_number'], r['class'], slab)
    assert obs_base.setdefault(k, int(r['base_inr'])) == int(r['base_inr']), ('conflicting bases in one slab', k)
obs_pairs = {frozenset((r['from_code'], r['to_code'])) for r in obs_rows}

def base(train, cls, km):
    slab, tab = slab_of(km)
    if slab is None: return None, None, None
    if (train, cls, slab) in obs_base: return obs_base[(train, cls, slab)], slab, 'official_observed'
    p = partner.get(train)
    if p and (p, cls, slab) in obs_base: return obs_base[(p, cls, slab)], slab, 'official_observed_partner_train'
    return tab[cls], slab, 'scan_table'

# ---- distances
chain = {r['station_code']: float(r['tariff_chainage_km']) for r in rd(D('fares', 'tariff_chainage.csv'))}
sub_area = {r['station_code'] for r in rd(D('fares', 'suburban_areas.csv'))}
ov = {(r['train_number'], r['from_code'], r['to_code']): r for r in rd(D('fares', 'tariff_distance_overrides.csv'))}
cat = {(r['train_number'], r['from_code'], r['to_code'], r['class']): int(r['catering_inr']) for r in obs_rows}

out = []
for s in svcs:
    tt = rd(D('timetables', s['timetable_file']))
    for train in (s['train_a'], s['train_b']):
        stops = [r for r in tt if r['train_number'] == train]
        pairs = [(stops[0], stops[-1])] if s['fare_scope'] == 'full_od_only' else [(stops[i], stops[j]) for i in range(len(stops)) for j in range(i + 1, len(stops))]
        for a, b in pairs:
            A, B = a['station_code'], b['station_code']
            if A in sub_area and B in sub_area: continue          # same suburban area: no ticket sold
            if s['fare_scope'] == 'full_od_only':
                if (train, A, B) not in ov: continue
                km_raw = float(ov[(train, A, B)]['tariff_km']); dbasis = ov[(train, A, B)]['basis']
            else:
                km_raw = round(abs(chain[B] - chain[A]), 1)
                dbasis = 'official_observed_distance' if frozenset((A, B)) in obs_pairs else 'fitted_chainage_estimate'
            km = math.ceil(km_raw - 1e-9)
            for cls in ('CC', 'EC'):
                bf, slab, bsrc = base(train, cls, km)
                if bf is None: continue
                S = bf + RES[cls] + SF[cls]; g = gst(S); tot = S + g
                o = obs.get((train, A, B, cls))
                if o:
                    assert km == int(o['dist_km']) and (bf, g, tot + int(o['catering_inr'])) == (int(o['base_inr']), int(o['gst_inr']), int(o['total_inr'])), ('official row not reproduced', o)
                    status = 'verified_official'
                else:
                    status = 'estimated'
                c = cat.get((train, A, B, cls))
                out.append([train, A, B, cls, km_raw, km, dbasis, f'{slab[0]}-{slab[1]}', bsrc, bf, RES[cls], SF[cls], S, g, tot,
                            '' if c is None else c, '' if c is None else tot + c, status])
hdr = ['train_number', 'from_code', 'to_code', 'class', 'distance_km_raw', 'distance_km_charged', 'distance_basis', 'slab_km', 'base_source', 'basic_fare_inr',
       'reservation_fee_inr', 'superfast_inr', 'subtotal_inr', 'gst_inr', 'total_without_catering_inr', 'catering_official_inr', 'total_with_catering_official_inr', 'fare_status']
with open(D('fares', 'computed_fares.csv'), 'w', newline='') as f:
    w = csv.writer(f, lineterminator='\n'); w.writerow(hdr); w.writerows(out)
idx = {(r[0], r[1], r[2], r[3]): r for r in out}

# ---- report
L = ['# Computed vs official fares', '',
     'Official = Indian Railways fare enquiry, observed manually by the project owner on 28 Nov 2026 (journey date 29 Nov 2026, GN quota; `data/fares/official_observed.csv`).',
     'Computed = `scripts/compute_fares.py` (see its docstring for the model).', '']
bad = []
L += ['## 1. Official rows reproduced by the computed fares (base, GST, total incl. official catering)', '',
      '| Train | OD | Class | Official km | Chainage-derived km | Base official | Base from scan table | Scan Δ | Base source used | GST official/computed | Total official | Total computed (no catering + catering) | Match |', '|---|---|---|---|---|---|---|---|---|---|---|---|---|']
scan_diffs = collections.OrderedDict()
for r in obs_rows:
    k = (r['train_number'], r['from_code'], r['to_code'], r['class']); c = idx[k]
    slab, tab = slab_of(int(r['dist_km'])); scan = tab[r['class']]; d = int(r['base_inr']) - scan
    tot = int(c[14]) + int(c[15]); m = (tot == int(r['total_inr']) and int(c[13]) == int(r['gst_inr']) and int(c[9]) == int(r['base_inr']))
    if not m: bad.append(k)
    scan_diffs[(r['train_number'], r['class'], slab)] = (scan, int(r['base_inr']), d)
    L.append(f"| `{k[0]}` | `{k[1]}→{k[2]}` | {k[3]} | {r['dist_km']} | {c[5]} | {r['base_inr']} | {scan} | {d:+d} | {c[8]} | {r['gst_inr']}/{c[13]} | ₹{r['total_inr']} | ₹{tot} | {'yes' if m else '**NO**'} |")
L += ['', f'Rows not reproduced: **{len(bad)}**' + (' ' + str(bad) if bad else ''), '',
      '## 2. Official base fare vs the Railway Board scan table, by slab', '',
      'The CC 24 of 2025 scan table was re-read at 400 dpi: the transcription is faithful to the scan (e.g. 136-140 km VB shows CC 374 / EC 774). The official enquiry returns different bases in these slabs, so the enquiry value is used (`official_observed`).', '',
      '| Train | Slab km | Class | Scan table | Official | Δ |', '|---|---|---|---|---|---|']
for (t, cls, slab), (sc, of, d) in sorted(scan_diffs.items(), key=lambda x: (x[0][0], x[0][2], x[0][1])):
    L.append(f"| `{t}` | {slab[0]}-{slab[1]} | {cls} | {sc} | {of} | {d:+d} |")
n_ne = sum(1 for v in scan_diffs.values() if v[2]); L += ['', f'{n_ne} of {len(scan_diffs)} observed (train, class, slab) cells differ from the scan table.', '']
L += ['## 3. Third-party pilot rows (not official; services not yet verified)', '',
      'These totals come from vandebharatexpress.info (11 Nov 2026), whose no-catering figure is its with-catering total minus the catering line. Computed here with the same model (GST rule above).', '',
      '| Train | OD | Class | Slab km | Computed | Third-party | Diff |', '|---|---|---|---|---|---|---|']
for r in rd(D('fares', 'observed_fares.csv')):
    if r['meal'] != 'no_meal': continue
    c = idx.get((r['train_number'], r['from_code'], r['to_code'], r['class']))
    if c: L.append(f"| `{r['train_number']}` | `{r['from_code']}→{r['to_code']}` | {r['class']} | {c[7]} | ₹{c[14]} | ₹{r['total_inr']} | {int(c[14]) - int(r['total_inr']):+d} |")
open(D('fares', 'fare_check.md'), 'w').write('\n'.join(L) + '\n')
print(len(out), 'fare rows;', 'official rows not reproduced:', len(bad)); print('\n'.join(L))
