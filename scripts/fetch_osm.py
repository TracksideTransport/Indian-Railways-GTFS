#!/usr/bin/env python3
"""Read-only OpenStreetMap downloads via the Overpass API (no edits).

Usage: python3 scripts/fetch_osm.py   (skips services whose file exists; FORCE=1 refetches)
Writes data/osm/rail_<pair>.json.gz (all railway=rail ways incl. service track, in a bbox around each
pilot service's stations) (station coordinates are curated in data/stations.csv).
Data © OpenStreetMap contributors, ODbL 1.0.
"""
import csv, gzip, json, os, time, urllib.parse, urllib.request
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ENDPOINT = os.environ.get('OVERPASS_URL', 'https://maps.mail.ru/osm/tools/overpass/api/interpreter')
UA = 'Indian-Railways-GTFS/0.1 (read-only; github.com/TracksideTransport/Indian-Railways-GTFS)'

def overpass(q, path):
    data = urllib.parse.urlencode({'data': q}).encode()
    req = urllib.request.Request(ENDPOINT, data=data, headers={'User-Agent': UA})
    for attempt in range(3):
        try:
            body = urllib.request.urlopen(req, timeout=300).read()
            json.loads(body)
            gzip.open(path, 'wb').write(body); return
        except Exception as e:
            print('retry', attempt, e); time.sleep(10)
    raise SystemExit('Overpass failed for ' + path)

st = {r['station_code']: r for r in csv.DictReader(open(os.path.join(ROOT, 'data', 'stations.csv')))}
for svc in csv.DictReader(open(os.path.join(ROOT, 'data', 'feed_services.csv'))):
    out_path = os.path.join(ROOT, 'data', 'osm', f"rail_{svc['pair']}.json.gz")
    if os.path.exists(out_path) and not os.environ.get('FORCE'):
        print('exists, skipping (set FORCE=1 to refetch)', svc['pair']); continue
    codes = {r['station_code'] for r in csv.DictReader(open(os.path.join(ROOT, 'data', 'timetables', svc['timetable_file'])))}
    lats = [float(st[c]['lat']) for c in codes]; lons = [float(st[c]['lon']) for c in codes]
    pad = 0.25
    bbox = f"{min(lats)-pad},{min(lons)-pad},{max(lats)+pad},{max(lons)+pad}"
    q = f'[out:json][timeout:240];(way["railway"="rail"]({bbox}););out geom;'
    overpass(q, os.path.join(ROOT, 'data', 'osm', f"rail_{svc['pair']}.json.gz"))
    print('fetched', svc['pair'], bbox)
