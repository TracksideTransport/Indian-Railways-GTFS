#!/usr/bin/env python3
"""Fit a 'tariff chainage' (km from CSMT) for 22225/22226 stations that reproduces every official chargeable
distance in data/fares/official_observed.csv under the model  charged_km(i,j) = ceil(chain[j] - chain[i]).

Why: official pair distances are not the rounded difference of the timetable's 1-decimal chainage (e.g. CSMT-SUR is
455 km officially, 454.0 by timetable; PUNE-KWV 185 vs 184). Whole-km IR tariff distances behave like ceil() of
differences of a finer chainage. The fitted chainage is the 0.1 km grid point set closest (L1) to the timetable
chainage that satisfies all observed distances. Stations never observed (DR, TNA) keep the timetable value;
distances involving them are ESTIMATES. Output: data/fares/tariff_chainage.csv  (deterministic).
"""
import csv, itertools, math, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = lambda *p: os.path.join(ROOT, 'data', *p)
rd = lambda p: list(csv.DictReader(open(p, newline='', encoding='utf-8')))
tt = {r['station_code']: float(r['distance_km']) for r in rd(D('timetables', '22225_22226.csv')) if r['train_number'] == '22225'}
obs = [(r['from_code'], r['to_code'], int(r['dist_km'])) for r in rd(D('fares', 'official_observed.csv')) if r['status'] == 'ok']
obs = sorted(set(obs))
# 22226 runs the same route in reverse: SUR->X distance == X->SUR chargeable km
cons = [(a, b, k) if a in tt and b in tt else None for a, b, k in obs]
def ok(ch, a, b, k):
    lo, hi = (a, b) if ch[a] <= ch[b] else (b, a)
    return math.ceil(round(ch[hi] - ch[lo], 6)) == k
free = ['KYN', 'PUNE', 'DD', 'KWV', 'SUR']
grid = lambda v: [round(v + d / 10, 1) for d in range(-12, 13)]
best = None
for combo in itertools.product(*[grid(tt[s]) for s in free]):
    ch = dict(tt); ch.update(zip(free, combo)); ch['CSMT'] = 0.0
    if all(ok(ch, a, b, k) for a, b, k in obs):
        cost = sum(abs(ch[s] - tt[s]) for s in free)
        if best is None or cost < best[0] - 1e-9: best = (cost, ch)
assert best, 'no chainage reproduces all official distances'
cost, ch = best
with open(D('fares', 'tariff_chainage.csv'), 'w', newline='') as f:
    w = csv.writer(f, lineterminator='\n'); w.writerow(['station_code', 'timetable_km', 'tariff_chainage_km', 'basis'])
    for s in sorted(ch, key=lambda s: ch[s]):
        w.writerow([s, tt[s], f'{ch[s]:.1f}', 'fitted_to_official_2026-11-28' if s in free else ('origin' if s == 'CSMT' else 'timetable_unobserved')])
print('L1 deviation from timetable', round(cost, 1)); print({s: ch[s] for s in sorted(ch, key=lambda s: ch[s])})
