#!/usr/bin/env python3
"""Compute Vande Bharat Chair Car/Executive fares WITHOUT catering from the Railway Board table.

Inputs
  data/fares/vb_basic_fare_table_2025-12-26.csv  basic fare per distance slab (Railway Board revised
      Passenger Fare Table w.e.f. 26.12.2025, 'Basic fare of Shatabdi, Tejas, Vande Bharat, Gatimaan Express
      Trains', Vande Bharat columns, slabs 1-800 km transcribed)
  Reservation fee / superfast surcharge: 'Other charges applicable on passenger fares' page of the same
      enclosure: AC Chair Car Rs40 + Rs45, Executive Class Rs60 + Rs75.
  GST: 5% on (basic + reservation + superfast), rounded UP to a whole rupee (matches IRCTC itemisations).
  data/feed_services.csv, data/timetables/*.csv, data/fares/tariff_distance_overrides.csv
Outputs
  data/fares/computed_fares.csv  (full breakdown)  and  data/fares/fare_check.md  (vs IRCTC samples)

Tariff distance: 'all_pairs' services use timetable km differences (ceil to whole km), which may differ
from IRCTC's tariff distance; 'full_od_only' services use only the end-to-end OD with a distance observed in
a published IRCTC sample. Rows record the basis so users can judge confidence.
"""
import csv, math, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = lambda *p: os.path.join(ROOT, 'data', *p)
rd = lambda p: list(csv.DictReader(open(p, newline='', encoding='utf-8')))
TABLE = [(int(r['km_from']), int(r['km_to']), int(r['ac_chair_car_inr']), int(r['executive_class_inr'])) for r in rd(D('fares', 'vb_basic_fare_table_2025-12-26.csv'))]
RES = {'CC': 40, 'EC': 60}; SF = {'CC': 45, 'EC': 75}

def base(km, cls):
    for a, b, cc, ec in TABLE:
        if a <= km <= b: return (cc if cls == 'CC' else ec), f'{a}-{b}'
    return None, None

ov = {(r['train_number'], r['from_code'], r['to_code']): r for r in rd(D('fares', 'tariff_distance_overrides.csv'))}
out = []
for s in rd(D('feed_services.csv')):
    tt = rd(D('timetables', s['timetable_file']))
    for train in (s['train_a'], s['train_b']):
        stops = [r for r in tt if r['train_number'] == train]
        pairs = [(stops[0], stops[-1])] if s['fare_scope'] == 'full_od_only' else [(stops[i], stops[j]) for i in range(len(stops)) for j in range(i + 1, len(stops))]
        for a, b in pairs:
            key = (train, a['station_code'], b['station_code'])
            if s['fare_scope'] == 'full_od_only':
                if key not in ov: continue
                km_raw = float(ov[key]['tariff_km']); basis = ov[key]['basis']
            else:
                km_raw = round(float(b['distance_km']) - float(a['distance_km']), 1); basis = 'timetable_km'
            km = math.ceil(km_raw)
            for cls in ('CC', 'EC'):
                bf, slab = base(km, cls)
                if bf is None: continue  # beyond transcribed slabs
                sub = bf + RES[cls] + SF[cls]; gst = math.ceil(sub * 0.05 - 1e-9)
                out.append([train, a['station_code'], b['station_code'], cls, km_raw, km, basis, slab, bf, RES[cls], SF[cls], sub, gst, sub + gst])
hdr = ['train_number', 'from_code', 'to_code', 'class', 'distance_km_raw', 'distance_km_charged', 'distance_basis', 'slab_km', 'basic_fare_inr', 'reservation_fee_inr', 'superfast_inr', 'subtotal_inr', 'gst_5pct_roundup_inr', 'total_without_catering_inr']
with open(D('fares', 'computed_fares.csv'), 'w', newline='') as f:
    w = csv.writer(f, lineterminator='\n'); w.writerow(hdr); w.writerows(out)

# compare with observed IRCTC totals (no catering, derived by a third-party site)
idx = {(r[0], r[1], r[2], r[3]): r for r in out}
lines = ['# Computed vs observed fares (no catering)', '',
         'Computed = Railway Board table w.e.f. 26.12.2025 + reservation + superfast + 5% GST (rounded up). Observed = IRCTC fare-enquiry totals as recorded by vandebharatexpress.info on 11 Nov 2026 (the no-catering figure there is the with-catering total minus the catering line).', '',
         '| Train | OD | Class | Slab km | Computed | Observed | Diff |', '|---|---|---|---|---|---|---|']
for r in rd(D('fares', 'observed_fares.csv')):
    if r['meal'] != 'no_meal': continue
    c = idx.get((r['train_number'], r['from_code'], r['to_code'], r['class']))
    if not c: continue
    diff = int(c[13]) - int(r['total_inr'])
    lines.append(f"| `{r['train_number']}` | `{r['from_code']}→{r['to_code']}` | {r['class']} | {c[7]} | ₹{c[13]} | ₹{r['total_inr']} | {diff:+d} |")
lines += ['', '## Implied catering (observed with-catering total minus computed no-catering fare)', '',
          'The catering charge is set per origin–destination by zonal railways/IRCTC (CC 19/2019), so it is not computed here; the values below are only a consistency check.', '',
          '| Train | OD | Class | Observed with catering | Computed without | Implied catering |', '|---|---|---|---|---|---|']
for r in rd(D('fares', 'observed_fares.csv')):
    if r['meal'] != 'with_meal': continue
    c = idx.get((r['train_number'], r['from_code'], r['to_code'], r['class']))
    if not c: continue
    lines.append(f"| `{r['train_number']}` | `{r['from_code']}→{r['to_code']}` | {r['class']} | ₹{r['total_inr']} | ₹{c[13]} | ₹{int(r['total_inr']) - int(c[13])} |")
open(D('fares', 'fare_check.md'), 'w').write('\n'.join(lines) + '\n')
print(len(out), 'fare rows'); print('\n'.join(lines))
