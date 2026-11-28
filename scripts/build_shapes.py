#!/usr/bin/env python3
"""Build GTFS shapes from OpenStreetMap railway geometry (read-only; no OSM edits).

For each pilot train, route over the OSM railway=rail graph (shortest path by length)
between consecutive stations, then simplify. Output: data/shapes.csv (shape_id, seq, lat, lon,
dist_km) and data/stop_shape_dist.csv (per trip stop, cumulative km along the shape).
Shapes are a Derived Database of OpenStreetMap and are licensed ODbL 1.0.
"""
import csv, gzip, heapq, json, math, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def hav(a, b):
    R = 6371.0088
    la1, lo1, la2, lo2 = map(math.radians, (a[0], a[1], b[0], b[1]))
    h = math.sin((la2-la1)/2)**2 + math.cos(la1)*math.cos(la2)*math.sin((lo2-lo1)/2)**2
    return 2*R*math.asin(math.sqrt(h))

SERVICE_PENALTY = 4.0
LEN = {}

def load_graph(path):
    d = json.load(gzip.open(path, 'rt', encoding='utf-8'))
    coord, adj = {}, {}
    for w in d['elements']:
        if w.get('type') != 'way' or 'geometry' not in w: continue
        ns, gs = w['nodes'], w['geometry']
        # Prefer running lines: service track (yard/siding/crossover/spur) costs SERVICE_PENALTY x length.
        pen = SERVICE_PENALTY if w.get('tags', {}).get('service') else 1.0
        for n, g in zip(ns, gs):
            if g: coord[n] = (g['lat'], g['lon'])
        for a, b in zip(ns, ns[1:]):
            if a in coord and b in coord:
                dd = hav(coord[a], coord[b])
                adj.setdefault(a, []).append((b, dd*pen)); adj.setdefault(b, []).append((a, dd*pen))
                LEN[(a, b)] = LEN[(b, a)] = dd
                continue
                adj.setdefault(a, []).append((b, dd)); adj.setdefault(b, []).append((a, dd))
    main = {n for w in d['elements'] if w.get('type') == 'way' and 'geometry' in w and not w.get('tags', {}).get('service') for n in w['nodes'] if n in coord}
    return coord, adj, main, d.get('osm3s', {}).get('timestamp_osm_base', '')

def nearest(coord, adj, mainline, p):
    best, bd = None, 1e9
    for n in mainline:
        dd = hav(coord[n], p)
        if dd < bd: best, bd = n, dd
    return best, bd

def dijkstra(adj, s, t):
    dist, prev, pq = {s: 0.0}, {}, [(0.0, s)]
    while pq:
        d, u = heapq.heappop(pq)
        if u == t: break
        if d > dist.get(u, 1e18): continue
        for v, w in adj.get(u, ()):
            nd = d + w
            if nd < dist.get(v, 1e18):
                dist[v] = nd; prev[v] = u; heapq.heappush(pq, (nd, v))
    if t not in dist: return None
    path = [t]
    while path[-1] != s: path.append(prev[path[-1]])
    return path[::-1]

def simplify(pts, tol_km=0.01):
    if len(pts) < 3: return pts
    keep = [False]*len(pts); keep[0] = keep[-1] = True; stack = [(0, len(pts)-1)]
    while stack:
        i, j = stack.pop(); a, b = pts[i], pts[j]; idx, md = None, 0
        for k in range(i+1, j):
            p = pts[k]
            # cross-track distance approx in local equirectangular km
            ax = 0; ay = 0
            bx = (b[1]-a[1])*111.32*math.cos(math.radians(a[0])); by = (b[0]-a[0])*110.57
            px = (p[1]-a[1])*111.32*math.cos(math.radians(a[0])); py = (p[0]-a[0])*110.57
            L = math.hypot(bx, by)
            dd = abs(bx*py - by*px)/L if L else math.hypot(px, py)
            if dd > md: idx, md = k, dd
        if idx is not None and md > tol_km:
            keep[idx] = True; stack += [(i, idx), (idx, j)]
    return [p for p, k in zip(pts, keep) if k]

st = {r['station_code']: r for r in csv.DictReader(open(os.path.join(ROOT, 'data', 'stations.csv')))}
shapes_out, stopdist_out, report = [], [], []
for svc in csv.DictReader(open(os.path.join(ROOT, 'data', 'pilot_services.csv'))):
    coord, adj, main, ts = load_graph(os.path.join(ROOT, 'data', 'osm', f"rail_{svc['pair']}.json.gz"))
    rows = list(csv.DictReader(open(os.path.join(ROOT, 'data', 'timetables', svc['timetable_file']))))
    for train in (svc['train_a'], svc['train_b']):
        stops = [r for r in rows if r['train_number'] == train]
        snaps = []
        for r in stops:
            n, dd = nearest(coord, adj, main, (float(st[r['station_code']]['lat']), float(st[r['station_code']]['lon'])))
            if dd > 1.5: raise SystemExit(f"{r['station_code']} snaps {dd:.2f} km from track")
            snaps.append(n)
        full, cum, stop_km = [], 0.0, [0.0]
        for a, b in zip(snaps, snaps[1:]):
            p = dijkstra(adj, a, b)
            if not p: raise SystemExit(f'no rail path {train} {a}->{b}')
            seg = [coord[n] for n in p]
            for x, y in zip(seg, seg[1:]): cum += hav(x, y)
            full += seg if not full else seg[1:]
            stop_km.append(cum)
        simp = simplify(full)
        sid = f'shp_{train}'
        c = 0.0
        for i, p in enumerate(simp):
            if i: c += hav(simp[i-1], p)
            shapes_out.append((sid, i+1, round(p[0], 6), round(p[1], 6), round(c, 3)))
        scale = c / cum if cum else 1
        for r, k in zip(stops, stop_km):
            stopdist_out.append((train, r['stop_sequence'], r['station_code'], round(k*scale, 3)))
        tt_km = stops[-1]['distance_km']
        report.append(f"{train}: OSM route {cum:.1f} km (simplified {c:.1f} km, {len(simp)} pts); timetable km {tt_km or 'n/a'}; OSM base {ts}")
with open(os.path.join(ROOT, 'data', 'shapes.csv'), 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['shape_id', 'seq', 'lat', 'lon', 'dist_km']); w.writerows(shapes_out)
with open(os.path.join(ROOT, 'data', 'stop_shape_dist.csv'), 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['train_number', 'stop_sequence', 'station_code', 'dist_km']); w.writerows(stopdist_out)
open(os.path.join(ROOT, 'data', 'shapes_report.txt'), 'w').write('\n'.join(report) + '\n')
print('\n'.join(report))
