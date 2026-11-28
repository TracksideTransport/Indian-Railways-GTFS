#!/usr/bin/env python3
"""Build station-by-station fare charts for every all_pairs service from data/fares/computed_fares.csv.

Outputs: docs/fare_charts.md and data/fares/charts/<train>_<CC|EC>_{no_catering_indicative,with_catering,distance_km}.csv
Rows = origin, columns = destination, both in the train's stop order. Cells:
  no_catering   total for an opted-out ticket (model: next multiple of Rs5 at or above S + GST); model-derived, NOT directly observed
  with_catering official total for a ticket with catering (as shown by the IR fare enquiry); blank if not observed
  'n/s'         not sold (both stations in the Mumbai suburban area: CSMT, DR, TNA, KYN)
"""
import csv, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = lambda *p: os.path.join(ROOT, *p)
rd = lambda p: list(csv.DictReader(open(p, newline='', encoding='utf-8')))
comp = {(r['train_number'], r['from_code'], r['to_code'], r['class']): r for r in rd(D('data', 'fares', 'computed_fares.csv'))}
sub = {r['station_code'] for r in rd(D('data', 'fares', 'suburban_areas.csv'))}
names = {r['station_code']: r['stop_name'] for r in rd(D('data', 'stations.csv'))}
os.makedirs(D('data', 'fares', 'charts'), exist_ok=True)
md = ['# Fare charts: Mumbai CSMT – Solapur and CSMT – Sainagar Shirdi Vande Bharat', '',
      '> **UNOFFICIAL.** Always confirm fares on IRCTC / the official fare enquiry before buying a ticket. Fares are for adults, General quota, as shown by the Indian Railways fare enquiry for a journey on 29 Nov 2026 (observed 28 Nov 2026 by the project owner). Rates can change.', '',
      '**How to read these tables.** Rows are the boarding station and columns the destination, in the train\'s stop order. Each cell is `A / B` in rupees: **A** = indicative ticket **without catering** (opted out; not in the GTFS), **B** = ticket **with catering** (the total the enquiry showed). `n/s` = **not sold**: no ticket is sold between `CSMT`, `DR`, `TNA` and `KYN` (same Mumbai suburban area). `–` = the train does not run that way.', '',
      '- **B is an official observed total** for every pair in these tables.',
      '- **A is INDICATIVE ONLY and is NOT in the GTFS feed** (the feed carries only the official with-catering fares, B). A is computed, not observed; no opted-out price is published. The model reproduces all 148 observed fares exactly: table base + reservation + superfast, GST = ceil(5%), and the total rounded up to the next ₹5 (catering included in the rounding for B). A applies the same rounding without catering, which is an **assumption**: no opted-out fare has been observed. Catering opt-out exists at booking, so the real opted-out price may differ.',
      '- Catering differs by direction and segment, so the difference B − A is not constant.',
      '- Machine-readable copies are in `data/fares/charts/` (one CSV per train, class and kind). Method and data: [`data/fares/fare_check.md`](../data/fares/fare_check.md), [`data/fares/official_observed.csv`](../data/fares/official_observed.csv).', '']
svcs = [s for s in rd(D('data', 'feed_services.csv')) if s['fare_scope'] == 'all_pairs']
for s in svcs:
    tt = rd(D('data', 'timetables', s['timetable_file']))
    for train in (s['train_a'], s['train_b']):
        st = [r['station_code'] for r in tt if r['train_number'] == train]
        title = f"{train}: {names[st[0]]} → {names[st[-1]]}"
        md += [f'## {title}', '', 'Stations: ' + '; '.join(f'`{c}` {names[c]}' for c in st), '']
        for cls, cname in (('CC', 'Chair Car'), ('EC', 'Executive Chair Car')):
            hdr = ['from \\ to'] + st
            rows_md, no_c, with_c, dist = [], [], [], []
            for a in st:
                m, n, w, d = [f'`{a}`'], [a], [a], [a]
                for b in st:
                    if st.index(b) <= st.index(a): m.append('–'); n.append(''); w.append(''); d.append(''); continue
                    if a in sub and b in sub: m.append('n/s'); n.append('n/s'); w.append('n/s'); d.append('n/s'); continue
                    r = comp[(train, a, b, cls)]
                    assert r['fare_status'] == 'verified_official', (train, a, b, cls)
                    m.append(f"{r['total_without_catering_inr']} / {r['total_with_catering_official_inr']}")
                    n.append(r['total_without_catering_inr']); w.append(r['total_with_catering_official_inr']); d.append(r['distance_km_charged'])
                rows_md.append('| ' + ' | '.join(m) + ' |'); no_c.append(n); with_c.append(w); dist.append(d)
            md += [f'### {train} {cname} (`{cls}`): indicative without catering (not in GTFS) / official with catering, ₹', '', '| ' + ' | '.join(f'`{h}`' if h != 'from \\ to' else h for h in hdr) + ' |', '|' + '---|' * len(hdr)] + rows_md + ['']
            for kind, data in (('no_catering_indicative', no_c), ('with_catering', with_c), ('distance_km', dist)):
                with open(D('data', 'fares', 'charts', f'{train}_{cls}_{kind}.csv'), 'w', newline='') as f:
                    w = csv.writer(f, lineterminator='\n'); w.writerow(['from\\to'] + st); w.writerows(data)
        # distance matrix once per train (CC distances equal EC)
        d = {}
        md += [f'### {train} charged distance (km)', '', '| from \\ to | ' + ' | '.join(f'`{c}`' for c in st) + ' |', '|' + '---|' * (len(st) + 1)]
        for a in st:
            cells = []
            for b in st:
                if st.index(b) <= st.index(a): cells.append('–')
                elif a in sub and b in sub: cells.append('n/s')
                else: cells.append(comp[(train, a, b, 'CC')]['distance_km_charged'])
            md.append(f'| `{a}` | ' + ' | '.join(cells) + ' |')
        md.append('')
md += ['## Station key', '', '| Code | Station |', '|---|---|'] + [f'| `{c}` | {n} |' for c, n in sorted(names.items()) if c in {x for s in svcs for r in rd(D('data', 'timetables', s['timetable_file'])) for x in [r['station_code']]}]
open(D('docs', 'fare_charts.md'), 'w').write('\n'.join(md) + '\n')
print('ok')
