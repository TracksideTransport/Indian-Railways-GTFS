#!/usr/bin/env python3
"""Fit a 'tariff chainage' (km from the origin of train_a) per all_pairs service that reproduces every official
chargeable distance in data/fares/official_observed.csv under the model  charged_km(i,j) = ceil(|chain[j] - chain[i]|).

Why: official pair distances are not the rounded difference of the timetable's whole-km chainage (e.g. CSMT-SUR is
455 km officially, 454.0 by timetable; PUNE-KWV 185 vs 184). Whole-km IR tariff distances behave like ceil() of
differences of a finer chainage. For each service the fitted chainage is the set of 0.1 km grid points closest (L1) to
the timetable chainage of train_a that satisfies all observed distances of BOTH trains of the pair. Stations never
observed keep the timetable value; distances involving them are ESTIMATES. Deterministic (depth-first, ascending grid,
first minimum wins). Output: data/fares/tariff_chainage.csv  (pair, station_code, timetable_km, tariff_chainage_km, basis).
"""
import csv, math, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = lambda *p: os.path.join(ROOT, 'data', *p)
rd = lambda p: list(csv.DictReader(open(p, newline='', encoding='utf-8')))
obs_all = [r for r in rd(D('fares', 'official_observed.csv')) if r['status'] == 'ok']
rows_out = []
for s in rd(D('feed_services.csv')):
    if s['fare_scope'] != 'all_pairs': continue
    trains = {s['train_a'], s['train_b']}
    tt = [r for r in rd(D('timetables', s['timetable_file'])) if r['train_number'] == s['train_a']]
    km = {r['station_code']: float(r['distance_km']) for r in tt}; origin = tt[0]['station_code']
    obs = sorted({(r['from_code'], r['to_code'], int(r['dist_km'])) for r in obs_all if r['train_number'] in trains})
    free = sorted({c for a, b, _ in obs for c in (a, b)} - {origin}, key=lambda c: km[c])
    grid = {c: [round(km[c] + d / 10, 1) for d in range(-12, 13)] for c in free}
    cons = {c: [] for c in free}                       # constraints checked when the later-assigned endpoint is set
    pos = {c: i for i, c in enumerate(free)}
    for a, b, k in obs:
        last = max((x for x in (a, b) if x != origin), key=lambda c: pos[c]); cons[last].append((a, b, k))
    best = [None, None]
    def dfs(i, ch, cost):
        if best[0] is not None and cost >= best[0] - 1e-9: return
        if i == len(free): best[0], best[1] = cost, dict(ch); return
        c = free[i]
        for v in grid[c]:
            ch[c] = v
            if all(math.ceil(round(abs(ch[b] - ch[a]), 6)) == k for a, b, k in cons[c]):
                dfs(i + 1, ch, cost + abs(v - km[c]))
        del ch[c]
    dfs(0, {origin: 0.0}, 0.0)
    assert best[1], f"no chainage reproduces all official distances for {s['pair']}"
    ch = {**km, **best[1]}
    for c in sorted(ch, key=lambda c: ch[c]):
        rows_out.append([s['pair'], c, km[c], f'{ch[c]:.1f}', 'origin' if c == origin else ('fitted_to_official_2026-11-28' if c in free else 'timetable_unobserved')])
    print(s['pair'], 'L1 deviation from timetable', round(best[0], 1), {c: ch[c] for c in sorted(ch, key=lambda c: ch[c])})
with open(D('fares', 'tariff_chainage.csv'), 'w', newline='') as f:
    w = csv.writer(f, lineterminator='\n'); w.writerow(['pair', 'station_code', 'timetable_km', 'tariff_chainage_km', 'basis']); w.writerows(rows_out)
