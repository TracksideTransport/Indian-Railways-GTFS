#!/usr/bin/env python3
"""Compute Vande Bharat Chair Car / Executive fares from the Railway Board table.

Model. It reproduces all 148 official fare-enquiry rows of 28 Nov 2026 (22225, 22226, 22223, 22224) with NO
per-train or per-slab overrides:

  S      = table_base(slab of charged km) + reservation + superfast        (CC 40 + 45, EC 60 + 75)
  GST    = ceil(5% x S)                                                    (whole rupees, rounded up)
  total  = the next multiple of Rs5 at or above (S + GST + catering)       (catering = 0 if opted out)
  The enquiry's "base fare" line is a BALANCING item: total - catering - reservation - superfast - GST. It equals the
  table base plus the Rs0-4 needed to round the total up to a multiple of 5. That is why the enquiry's base differs
  from the Railway Board table by 0-4 rupees and differs between directions/trains (the catering amount differs, so the
  rounding amount differs). The table transcription (CC 24 of 2025) is correct.

Opted-out (no catering) totals have not been observed directly: applying the same round-up-to-Rs5 to S + GST is an
assumption (flagged in the README and in the product names).

Distance: whole km, per origin-destination. Where an official distance was observed for the pair it is used directly; otherwise all_pairs services use ceil(|tariff chainage difference|) from
data/fares/tariff_chainage.csv (per pair, fitted by scripts/fit_chainage.py so every official distance is reproduced).
Other services: only the end-to-end OD with a distance from a published sample (data/fares/tariff_distance_overrides.csv).
Suburban rule: no fare for pairs inside the Mumbai suburban area (data/fares/suburban_areas.csv).
Catering is NOT computed: official observed catering is attached only to the exact (train, from, to, class) observed.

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

def gst(S): return -(-S // 20)                 # ceil(5% of S)
def up5(x): return -(-x // 5) * 5              # next multiple of 5 at or above x
def totals(S, cat=0): return up5(S + gst(S) + cat)

svcs = rd(D('feed_services.csv'))
obs_rows = [r for r in rd(D('fares', 'official_observed.csv')) if r['status'] == 'ok']
obs = {(r['train_number'], r['from_code'], r['to_code'], r['class']): r for r in obs_rows}
obs_pairs = {(s['pair'], frozenset((r['from_code'], r['to_code']))) for s in svcs for r in obs_rows if r['train_number'] in (s['train_a'], s['train_b'])}
chain = {(r['pair'], r['station_code']): float(r['tariff_chainage_km']) for r in rd(D('fares', 'tariff_chainage.csv'))}
sub_area = {r['station_code'] for r in rd(D('fares', 'suburban_areas.csv'))}
ov = {(r['train_number'], r['from_code'], r['to_code']): r for r in rd(D('fares', 'tariff_distance_overrides.csv'))}

out = []; misfit_rows = []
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
            elif (train, A, B, 'CC') in obs or (train, A, B, 'EC') in obs:
                o_ = obs.get((train, A, B, 'CC')) or obs[(train, A, B, 'EC')]
                km_raw = float(o_['dist_km']); dbasis = 'official_observed_distance'   # official distance used directly
            else:
                km_raw = round(abs(chain[(s['pair'], B)] - chain[(s['pair'], A)]), 1)
                dbasis = 'official_observed_distance' if (s['pair'], frozenset((A, B))) in obs_pairs else 'fitted_chainage_estimate'
            km = math.ceil(km_raw - 1e-9)
            for cls in ('CC', 'EC'):
                slab, tab = slab_of(km)
                if slab is None: continue
                bf = tab[cls]; S = bf + RES[cls] + SF[cls]; g = gst(S); tot = totals(S)
                o = obs.get((train, A, B, cls)); line = ''
                if o:
                    c = int(o['catering_inr']); T = totals(S, c); line = T - c - RES[cls] - SF[cls] - g
                    if not (km == int(o['dist_km']) and (line, g, T) == (int(o['base_inr']), int(o['gst_inr']), int(o['total_inr']))): misfit_rows.append((train, A, B, cls, (km, line, g, T), (o['dist_km'], o['base_inr'], o['gst_inr'], o['total_inr'])))
                    status, cat_v, tw = 'verified_official', c, T
                else:
                    status, cat_v, tw = 'estimated', '', ''
                out.append([train, A, B, cls, km_raw, km, dbasis, f'{slab[0]}-{slab[1]}', bf, RES[cls], SF[cls], S, g, tot, cat_v, tw, line, status])
hdr = ['train_number', 'from_code', 'to_code', 'class', 'distance_km_raw', 'distance_km_charged', 'distance_basis', 'slab_km', 'table_basic_fare_inr',
       'reservation_fee_inr', 'superfast_inr', 'subtotal_inr', 'gst_inr', 'total_without_catering_inr', 'catering_official_inr',
       'total_with_catering_official_inr', 'enquiry_base_line_inr', 'fare_status']
with open(D('fares', 'computed_fares.csv'), 'w', newline='') as f:
    w = csv.writer(f, lineterminator='\n'); w.writerow(hdr); w.writerows(out)
idx = {(r[0], r[1], r[2], r[3]): r for r in out}

# ---- report
L = ['# Computed vs official fares', '',
     'Official = Indian Railways fare enquiry, observed manually by the project owner on 28 Nov 2026 (journey date 29 Nov 2026, GN quota; `data/fares/official_observed.csv`).',
     'Computed = `scripts/compute_fares.py` (model in its docstring): `S` = table base + reservation + superfast; GST = ceil(5% of S); total = next multiple of Rs5 at or above S + GST + catering; the enquiry "base" line is the balancing item.', '']
bad = []; adj_hist = collections.Counter()
L += ['## 1. Official rows reproduced (base line, GST, total)', '',
      '| Train | OD | Class | km | Table base | Enquiry base line | Rounding adj. | GST | Catering | Total official | Total computed | Match |', '|---|---|---|---|---|---|---|---|---|---|---|---|']
for r in obs_rows:
    k = (r['train_number'], r['from_code'], r['to_code'], r['class']); c = idx[k]
    ok = (c[16] == int(r['base_inr']) and c[12] == int(r['gst_inr']) and c[15] == int(r['total_inr']) and c[5] == int(r['dist_km']))
    if not ok: bad.append(k)
    adj = c[16] - c[8]; adj_hist[adj] += 1
    L.append(f"| `{k[0]}` | `{k[1]}→{k[2]}` | {k[3]} | {r['dist_km']} | {c[8]} | {r['base_inr']} | {adj:+d} | {r['gst_inr']} | {r['catering_inr']} | ₹{r['total_inr']} | ₹{c[15]} | {'yes' if ok else '**NO**'} |")
L += ['', f'Rows not reproduced: **{len(bad)}** of {len(obs_rows)}' + (' ' + str(bad) if bad else ''), '',
      'Rounding adjustment (enquiry base line minus table base) histogram: ' + ', '.join(f'{k:+d}: {v}' for k, v in sorted(adj_hist.items())) + '. It is always between 0 and 4, as expected for rounding a total up to a multiple of Rs5.', '',
      '## 2. Third-party pilot rows (not official; services not yet verified)', '',
      'vandebharatexpress.info (11 Nov 2026) records IRCTC with-catering totals and a catering line; its no-catering figure is the with-catering total minus that line (it is the pre-rounding amount: base line + reservation + superfast + GST on a ticket that includes catering). The computed opted-out total below also rounds up to a multiple of Rs5 (an assumption, never observed), so it is up to Rs4 above the third-party figure; the third-party figure equals S + GST (before rounding) in 3 of the 4 rows.', '',
      '| Train | OD | Class | Slab km | Computed no-catering | Third-party no-catering (derived) | Diff |', '|---|---|---|---|---|---|---|']
for r in rd(D('fares', 'observed_fares.csv')):
    if r['meal'] != 'no_meal': continue
    c = idx.get((r['train_number'], r['from_code'], r['to_code'], r['class']))
    if c: L.append(f"| `{r['train_number']}` | `{r['from_code']}→{r['to_code']}` | {r['class']} | {c[7]} | ₹{c[13]} | ₹{r['total_inr']} | {int(c[13]) - int(r['total_inr']):+d} |")
open(D('fares', 'fare_check.md'), 'w').write('\n'.join(L) + '\n')
print(len(out), 'fare rows;', 'official rows not reproduced:', len(bad), misfit_rows); print('\n'.join(L[:8])); print('\n'.join(L[-18:]))
