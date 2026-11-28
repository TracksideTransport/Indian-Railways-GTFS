# Data licensing

The **code** in `scripts/` is MIT (see `LICENSE`). The **data** is not MIT.

| Path | Derived from | Licence / terms |
|---|---|---|
| `data/osm/*.json.gz`, `data/osm/stations_pilot.json`, `data/osm/stations_mumbai_shirdi.json` | OpenStreetMap via Overpass API (read-only) | **ODbL 1.0** — © OpenStreetMap contributors |
| `data/shapes.csv`, `data/stop_shape_dist.csv`, `gtfs/shapes.txt`, stop coordinates in `data/stations.csv` / `gtfs/stops.txt` | Routed/extracted from OpenStreetMap | **ODbL 1.0** (Derived Database) — © OpenStreetMap contributors |
| `data/timetables/*.csv`, `data/services.csv`, `data/sources/wikipedia_*` | English Wikipedia (revisions listed in README) | **CC BY-SA 4.0** — Wikipedia contributors |
| `data/sources/pib_2288381_vb_chair_car_pairs.csv`, `data/fares/fare_rules_official.md` | Press Information Bureau / Railway Board commercial circulars (Government of India) | Facts cited from public government documents; source URLs given. Not an official copy. |
| `data/fares/vb_basic_fare_table_2025-12-26.csv`, `data/fares/computed_fares.csv`, `data/fares/fare_check.md`, `data/fares/charts/*.csv`, `docs/fare_charts.md` | Railway Board revised Passenger Fare Table w.e.f. 26.12.2025 (enclosure to Commercial Circular 24 of 2025), transcribed from a CommercialPedia-hosted scan | Government of India tariff facts, transcribed; cited, not an official copy; may contain transcription errors |
| `data/timetables/22225_22226.csv`, `.sources.md`; `data/mumbai_services.csv`; `data/sources/wikipedia_mumbai_historic_revisions.json` | English Wikipedia (revisions cited), cross-checked against the Railway Board "Days of services" table (Mar 2025) and a third-party site (few corrected values, cited) | **CC BY-SA 4.0** — Wikipedia contributors |
| `data/fares/official_observed.csv`, `data/fares/tariff_chainage.csv`, `data/fares/suburban_areas.csv`, `gtfs/fare_products.txt` amounts for `22225`/`22226`/`22223`/`22224` | Indian Railways fare enquiry, 148 fares read manually by the project owner on 28 Nov 2026 (captcha solved by the owner; not scraped); chainage fitted to those distances | Factual price observations, cited; not an official copy; no page dumps stored |
| `data/fares/observed_fares.csv`, `gtfs/fare_products.txt` amounts for `22301`, `22436` | IRCTC fare-enquiry totals as recorded by a third-party site (vandebharatexpress.info), 11 Nov 2026 | Factual price observations, cited; **provisional** |
| `data/timetables/22223_22224.csv`, `.sources.md` | Indian Railways Reserved Train Schedule (`indianrail.gov.in`), retrieved 28 Nov 2026 and supplied by the project owner; station coordinates for `NK`, `MMR`, `SNSI` from OpenStreetMap | Facts from an official public schedule, cited; not an official copy; coordinates ODbL 1.0 |
| `gtfs/` and `release/*.zip` as a whole | All of the above | **ODbL 1.0** as a database (it contains OSM-derived shapes and stop locations), with CC BY-SA 4.0 attribution to Wikipedia contributors for timetable content |

## Share-alike (ODbL) — what it means for users of this feed

`shapes.txt` and stop coordinates are a **Derived Database** of OpenStreetMap. If you publicly use or redistribute this feed, or a database derived from it (e.g. you merge these shapes into your own GTFS), you must:

1. keep the attribution "© OpenStreetMap contributors, ODbL 1.0" (it is also in `feed_info.txt` and `attributions.txt`), and
2. offer the derived database (or the changes / a way to recreate it) under ODbL 1.0.

Produced Works (e.g. a rendered map image, a trip planner's results) only need attribution, not share-alike. See https://www.openstreetmap.org/copyright and https://osmfoundation.org/wiki/Licence/Community_Guidelines.

If you need the timetable/fare data without the share-alike condition, drop `shapes.txt` and the OSM stop coordinates and supply your own.

## No OpenStreetMap edits

This project only **reads** OpenStreetMap. It makes no edits, imports or automated changes to OSM. Any OSM data issues noted in `data/services_conflicts.md` are for human review through normal OSM community channels.
