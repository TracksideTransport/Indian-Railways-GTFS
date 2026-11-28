#!/usr/bin/env python3
"""Assemble the pilot GTFS feed (static schedule + GTFS Fares v2) from data/.

Inputs: data/pilot_services.csv, data/timetables/*.csv, data/stations.csv,
data/shapes.csv + data/stop_shape_dist.csv (from build_shapes.py), data/fares/computed_fares.csv, data/fares/observed_fares.csv.
Outputs: gtfs/*.txt and release/indian-railways-gtfs-vb.zip
"""
import csv, datetime, os, zipfile
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = lambda *p: os.path.join(ROOT, 'data', *p)
OUT = os.path.join(ROOT, 'gtfs'); os.makedirs(OUT, exist_ok=True)
REL = os.path.join(ROOT, 'release'); os.makedirs(REL, exist_ok=True)
REPO = 'https://github.com/TracksideTransport/Indian-Railways-GTFS'
START = os.environ.get('FEED_START', '20261128'); END = os.environ.get('FEED_END', '20271127')
VERSION = os.environ.get('FEED_VERSION', 'vb-' + datetime.date.today().strftime('%Y%m%d'))
DAYS = ['monday', 'tuesday', 'wednesday', 'thursday', 'friday', 'saturday', 'sunday']
CLASS = {'CC': 'Chair Car (CC)', 'EC': 'Executive Chair Car (EC)'}
MEAL = {'with_meal': 'with catering', 'no_meal': 'without catering (opted out)'}

def rd(p): return list(csv.DictReader(open(p, newline='', encoding='utf-8')))
def wr(name, header, rows):
    with open(os.path.join(OUT, name), 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow(header); w.writerows(rows)

svcs = rd(D('feed_services.csv')); st = {r['station_code']: r for r in rd(D('stations.csv'))}
sdist = {(r['train_number'], r['stop_sequence']): r['dist_km'] for r in rd(D('stop_shape_dist.csv'))}

wr('agency.txt', ['agency_id', 'agency_name', 'agency_url', 'agency_timezone', 'agency_lang'],
   [['IR', 'Indian Railways', 'https://indianrailways.gov.in/', 'Asia/Kolkata', 'en']])

routes, trips, stop_times, cal, used = [], [], [], [], set()
for s in svcs:
    rid = f"VB_{s['pair']}"
    routes.append([rid, 'IR', f"{s['train_a']}/{s['train_b']}", s['route_long_name'], 2, '', f"vb_{s['pair']}"])
    tt = rd(D('timetables', s['timetable_file']))
    for di, (train, exc) in enumerate(((s['train_a'], s['runs_except_a']), (s['train_b'], s['runs_except_b']))):
        sid = 'except_' + exc.lower()
        if sid not in {c[0] for c in cal}:
            cal.append([sid] + [0 if d == exc.lower() else 1 for d in DAYS] + [START, END])
        rows = [r for r in tt if r['train_number'] == train]
        trips.append([rid, sid, train, st[rows[-1]['station_code']]['stop_name'], train, di, f'shp_{train}'])
        for r in rows:
            arr = r['arrival'] or r['departure']; dep = r['departure'] or r['arrival']
            stop_times.append([train, arr + ':00', dep + ':00', r['station_code'], r['stop_sequence'],
                               0, 0, sdist[(train, r['stop_sequence'])], 1])
            used.add(r['station_code'])
# pickup_type/drop_off_type: no drop-off at origin, no pickup at destination
fixed = []
for row in stop_times:
    train, seq = row[0], int(row[4])
    last = max(int(x[4]) for x in stop_times if x[0] == train)
    fixed.append(row[:5] + [1 if seq == last else 0, 1 if seq == 1 else 0] + row[7:])
wr('routes.txt', ['route_id', 'agency_id', 'route_short_name', 'route_long_name', 'route_type', 'route_url', 'network_id'], routes)
wr('calendar.txt', ['service_id'] + DAYS + ['start_date', 'end_date'], cal)
wr('trips.txt', ['route_id', 'service_id', 'trip_id', 'trip_headsign', 'trip_short_name', 'direction_id', 'shape_id'], trips)
wr('stop_times.txt', ['trip_id', 'arrival_time', 'departure_time', 'stop_id', 'stop_sequence', 'pickup_type', 'drop_off_type', 'shape_dist_traveled', 'timepoint'], fixed)
wr('stops.txt', ['stop_id', 'stop_code', 'stop_name', 'stop_lat', 'stop_lon', 'location_type'],
   [[c, c, st[c]['stop_name'], st[c]['lat'], st[c]['lon'], 0] for c in sorted(used)])
wr('shapes.txt', ['shape_id', 'shape_pt_sequence', 'shape_pt_lat', 'shape_pt_lon', 'shape_dist_traveled'],
   [[r['shape_id'], r['seq'], r['lat'], r['lon'], r['dist_km']] for r in rd(D('shapes.csv'))])

# --- GTFS Fares v2 ---
# no_meal products: computed by scripts/compute_fares.py (Railway Board table calibrated to official observations).
# with_meal products: only where a with-catering total has been observed: official (IR enquiry, 28 Nov 2026) rows from
# computed_fares.csv, plus third-party pilot rows from observed_fares.csv (provisional). No catering is ever extrapolated.
comp = rd(D('fares', 'computed_fares.csv')); obs = [f for f in rd(D('fares', 'observed_fares.csv')) if f['meal'] == 'with_meal']
pair_of = {}
for s in svcs: pair_of[s['train_a']] = pair_of[s['train_b']] = s['pair']
products, legs = [], []
BASIS = {'timetable_km': 'distance from timetable km', 'irctc_sample': 'distance from IRCTC sample', 'irctc_sample_mirrored': 'distance mirrored from IRCTC sample',
         'official_observed_distance': 'official chargeable distance', 'fitted_chainage_estimate': 'estimated chargeable distance'}
def leg(f, pid): legs.append([f"vb_{pair_of[f['train_number']]}", f['from_code'], f['to_code'], pid, f"leg_{f['train_number']}_{f['from_code']}_{f['to_code']}"])
for f in comp:
    ver = f['fare_status'] == 'verified_official'
    pid = f"{f['train_number']}_{f['from_code']}_{f['to_code']}_{f['class']}_no_meal"
    how = ('base fare and distance verified against IR fare enquiry 28 Nov 2026; opted-out total derived, rounded up to Rs5 (not directly observed)' if ver
           else f"ESTIMATE, not observed: {BASIS.get(f['distance_basis'], f['distance_basis'])}; table fare + GST, total rounded up to Rs5 (model fits all official observations)")
    products.append([pid, f"{CLASS[f['class']]} {MEAL['no_meal']}, {f['from_code']}-{f['to_code']} ({how})", f"{int(f['total_without_catering_inr']):.2f}", 'INR'])
    leg(f, pid)
    if f['catering_official_inr'] != '':
        pid = f"{f['train_number']}_{f['from_code']}_{f['to_code']}_{f['class']}_with_meal"
        products.append([pid, f"{CLASS[f['class']]} {MEAL['with_meal']}, {f['from_code']}-{f['to_code']} (official IR fare enquiry 28 Nov 2026, catering Rs{f['catering_official_inr']} included)", f"{int(f['total_with_catering_official_inr']):.2f}", 'INR'])
        leg(f, pid)
for f in obs:
    pid = f"{f['train_number']}_{f['from_code']}_{f['to_code']}_{f['class']}_with_meal"
    products.append([pid, f"{CLASS[f['class']]} {MEAL['with_meal']}, {f['from_code']}-{f['to_code']} (provisional third-party record of IRCTC total, {f['observed_on']}; unverified)", f"{int(f['total_inr']):.2f}", 'INR'])
    leg(f, pid)
wr('fare_products.txt', ['fare_product_id', 'fare_product_name', 'amount', 'currency'], products)
wr('areas.txt', ['area_id', 'area_name'], [[c, st[c]['stop_name']] for c in sorted(used)])
wr('stop_areas.txt', ['area_id', 'stop_id'], [[c, c] for c in sorted(used)])
wr('fare_leg_rules.txt', ['network_id', 'from_area_id', 'to_area_id', 'fare_product_id', 'leg_group_id'], legs)

wr('feed_info.txt', ['feed_publisher_name', 'feed_publisher_url', 'feed_lang', 'feed_start_date', 'feed_end_date', 'feed_version', 'feed_contact_url'],
   [['Indian-Railways-GTFS contributors (UNOFFICIAL, not affiliated with Indian Railways/CRIS/IRCTC). Shapes and stop locations © OpenStreetMap contributors, ODbL 1.0',
     REPO, 'en', START, END, VERSION, REPO]])
wr('attributions.txt', ['attribution_id', 'organization_name', 'is_producer', 'is_operator', 'is_authority', 'attribution_url'],
   [['osm', '© OpenStreetMap contributors, ODbL 1.0 (shapes.txt, stop coordinates)', 1, 0, 0, 'https://www.openstreetmap.org/copyright'],
    ['wikipedia', 'Wikipedia contributors, CC BY-SA 4.0 (timetables; see README for article revisions)', 1, 0, 0, 'https://en.wikipedia.org/wiki/Vande_Bharat_Express'],
    ['ir', 'Indian Railways (operator; fare rules per Railway Board commercial circulars; 22223/22224 timetable and 22223-22226 sample fares from official Indian Railways enquiry pages)', 0, 1, 1, 'https://indianrailways.gov.in/'],
    ['ttx', 'Indian-Railways-GTFS contributors (unofficial compilation)', 1, 0, 0, REPO]])

zp = os.path.join(REL, 'indian-railways-gtfs-vb.zip')
with zipfile.ZipFile(zp, 'w', zipfile.ZIP_DEFLATED) as z:
    for n in sorted(os.listdir(OUT)):
        if n.endswith('.txt'): z.write(os.path.join(OUT, n), n)
print('wrote', zp, sorted(os.listdir(OUT)))
