# Indian-Railways-GTFS

> **UNOFFICIAL.** This project is not produced, endorsed, verified or supported by Indian Railways, the Railway Board, CRIS, IRCTC or any zonal railway. Schedules and fares may be wrong or out of date. **Always confirm times and fares on official channels (IRCTC, NTES, station enquiry) before travelling or buying a ticket.**

A community GTFS feed for Indian Railways, starting with a **Vande Bharat Express pilot** that includes **GTFS Fares v2**. Data is built from open sources: OpenStreetMap, Wikipedia and Government of India circulars and press releases. It does not scrape NTES or IRCTC and does not use any private or unofficial APIs.

## Pilot scope (feed version `vb-pilot-20261128`)

| Route | Trains | Runs | Stops | Timetable source |
|---|---|---|---|---|
| Howrah Jn – New Jalpaiguri Jn | `22301` / `22302` | daily except Wednesday | `HWH` `BHP` `MLDT` `BOE` `KNE` `NJP` | Wikipedia "Howrah–New Jalpaiguri Vande Bharat Express", rev [1387091400](https://en.wikipedia.org/w/index.php?oldid=1387091400) |
| Varanasi Jn – New Delhi | `22435` / `22436` | daily except Thursday | `BSB` `PRYJ` `CNB` `NDLS` | Wikipedia "New Delhi – Varanasi Vande Bharat Express", rev [1388041114](https://en.wikipedia.org/w/index.php?oldid=1388041114) (article cites RailRadar) |

Both pairs appear in the official list in [PIB PRID 2288381](https://www.pib.gov.in/PressReleasePage.aspx?PRID=2288381) (23 Jul 2026): #1 `22435/22436` and #7 `22301/22302`.

- **Feed:** `release/indian-railways-gtfs-vb-pilot.zip`. Unzipped copy in `gtfs/`.
- **Validation:** MobilityData gtfs-validator 8.0.1, `--country_code in`: **0 errors**. There are 2 warnings (`stop_too_far_from_shape_using_user_distance`): the OSM station node for New Delhi is about 169 m from the routed track. Report: `release/validation/`.
- **Calendar:** 28 Nov 2026 – 27 Nov 2027. Service changes, cancellations and special trains are **not** modelled.

### Fares (GTFS Fares v2)

Vande Bharat fares suit a static feed because they are **fixed, not dynamic**. Per [PIB PRID 2226596](https://www.pib.gov.in/PressReleasePage.aspx?PRID=2226596) (11 Feb 2026), the Ministry has no plan for dynamic fares and gives no concession on Vande Bharat.

How the fare data is modelled:

- `routes.network_id` takes one network per train pair, so these fares do not apply to other trains on the same tracks.
- Each station has an `areas.txt` / `stop_areas.txt` entry.
- `fare_leg_rules.txt` maps origin → destination to `fare_products.txt`, with **four alternative products**: Chair Car or Executive Chair Car, each **with or without catering**. Catering is optional on Chair Car and Executive per Commercial Circular 19 of 2019, and the meal charge is set per origin–destination pair.
- Only adult fares are included. Per Commercial Circular 08 of 2019, Vande Bharat Chair Car has no concession and no child fare.

> ⚠️ **The fare amounts are PROVISIONAL.** They are IRCTC fare-enquiry totals (base + reservation + superfast + GST, ± catering), as recorded by a third-party site on 11 Nov 2026: `22301` `HWH→NJP` and `22436` `NDLS→BSB`.
>
> The current official Vande Bharat basic fare table (revised 26 Dec 2025 by CC 24 of 2025) could not be retrieved from the Railway Board site when this was built. Other origin–destination pairs and the reverse directions have **no fare rule yet**.
>
> See `data/fares/observed_fares.csv` and `data/fares/fare_rules_official.md`.

GTFS has nothing that captures the following, so they are only documented here:

- Tatkal quota and charges
- the IRCTC convenience fee
- PwD (Divyangjan) quota seats
- Vande Bharat Sleeper rules: an all-inclusive fare, a 400 km minimum, no RAC, and catering included (CC 06 of 2026 and CC 05 of 2026)

## Sources and circulars cited

| Source | Used for |
|---|---|
| [PIB PRID 2288381](https://www.pib.gov.in/PressReleasePage.aspx?PRID=2288381), 23 Jul 2026 | Official service list: 81 Chair Car pairs (162 services) plus 2 Sleeper services. Copy in `data/sources/pib_2288381_vb_chair_car_pairs.csv` |
| [PIB PRID 2226596](https://www.pib.gov.in/PressReleasePage.aspx?PRID=2226596), 11 Feb 2026 | No dynamic fare; no concession |
| [PIB PRID 2208532](https://www.pib.gov.in/PressReleasePage.aspx?PRID=2208532) | Fare revision of 26 Dec 2025 |
| [Commercial Circular 08 of 2019](https://indianrailways.gov.in/railwayboard/uploads/directorate/traffic_comm/CC-2019/CC%2008%20of%202019.pdf) | Vande Bharat Chair Car fare structure (1.4× Shatabdi CC, 1.3× Shatabdi EC); charges levied separately; no concession or child fare |
| Commercial Circular 19 of 2019 ([rb.indianrailways.gov.in copy](https://rb.indianrailways.gov.in/uploads/directorate/tourism/downloads/CC_49_2019.pdf)); [TAG 2026 Menu_Meals.pdf](https://rb.indianrailways.gov.in/uploads/directorate/coaching/TAG_2026/Menu_Meals.pdf) | Catering tariff; optional catering on Vande Bharat |
| [Commercial Circular 24 of 2025](https://indianrailways.gov.in/railwayboard/uploads/directorate/traffic_comm/Comm_Cir_2025/CC_24_2025.pdf) | +2 paise/km on AC classes from 26 Dec 2025 |
| [Commercial Circular 06 of 2026](https://indianrailways.gov.in/railwayboard/uploads/directorate/traffic_comm/2026/CC%2006%20of%202026.pdf) and [Commercial Circular 05 of 2026](https://rb.indianrailways.gov.in/uploads/directorate/traffic_comm/Comm_Cir_2026/CC%2005%20of%202026%20(1).pdf) | Vande Bharat Sleeper fare structure and catering (documented only; not yet in the feed) |
| Wikipedia [Vande Bharat Express](https://en.wikipedia.org/w/index.php?oldid=1388324122) rev 1388324122 (2026-11-27 16:28 UTC), plus 81 route articles (revision IDs in `data/sources/wikipedia_route_articles.json` and `data/services.csv`) | **Secondary** service index and timetables, cross-checked against PIB |
| OpenStreetMap via Overpass (read-only), OSM base 2026-11-28 05:21 UTC | Railway geometry for `shapes.txt` and station coordinates |
| [vandebharatexpress.info](https://vandebharatexpress.info/booking/ticket-price/) (IRCTC enquiry results observed 11 Nov 2026) | Provisional fare amounts (secondary source) |

### Wikipedia vs official conflicts

`scripts/crosscheck_services.py` matches the 79 rows in the Wikipedia Services table against the 81 PIB pairs; 78 pairs match by train number. The conflicts are listed in `data/services_conflicts.md`, with hand-checked context in `data/services_conflicts_notes.md`:

- renumbering: Mangaluru–Thiruvananthapuram is `26659/26660` on Wikipedia but `20631/20632` in PIB
- Surat–Udaipur City vs Udaipur–Asarva
- Yesvantpur–Madgaon replacing Madgaon–Mangaluru
- Tatanagar–Patna: PIB lists three pairs, Wikipedia two
- distance differences between sources

Where Wikipedia and the official sources disagree, the official source wins. The pilot uses only services that both list with the same numbers.

## Licensing and attribution

- **Code** (`scripts/`): MIT — see `LICENSE`.
- **Data**: licensed separately — see `DATA_LICENSE.md`. In summary:
  - **© OpenStreetMap contributors, ODbL 1.0** — `shapes.txt` and the stop coordinates are derived from OpenStreetMap ([copyright](https://www.openstreetmap.org/copyright)).
  - **Wikipedia contributors, CC BY-SA 4.0** — the timetables and service index.
  - Government circulars and press releases are cited as sources of fact.
- This attribution also appears in `gtfs/feed_info.txt`, `gtfs/attributions.txt` and the top-level `attributions.txt`.

### Share-alike note for the shapes

`shapes.txt` and the stop locations are a **Derived Database of OpenStreetMap**. As a result, the GTFS feed as a whole is offered under **ODbL 1.0**. If you redistribute the feed, or a database you build from it (for example, these shapes merged into another GTFS), you must:

- keep the OSM attribution, and
- release that derived database under ODbL.

Maps or journey-planner output made from the feed are Produced Works and only need attribution. To avoid share-alike, drop `shapes.txt` and the OSM stop coordinates.

**This project never edits OpenStreetMap.** All OSM access is read-only.

## Rebuild

Needs Python 3.10+ (standard library only) and Java 17+ for validation.

```sh
python3 scripts/fetch_osm.py          # optional: refresh data/osm/*.json.gz from Overpass (read-only)
python3 scripts/build_shapes.py       # route shapes over the OSM rail graph (Dijkstra; service track penalised)
python3 scripts/build_gtfs.py         # write gtfs/ and release/indian-railways-gtfs-vb-pilot.zip
java -jar gtfs-validator-cli.jar -i release/indian-railways-gtfs-vb-pilot.zip -o release/validation --country_code in
python3 scripts/crosscheck_services.py  # re-run the Wikipedia vs PIB cross-check
```

| Shape | OSM-routed length | Published distance |
|---|---|---|
| HWH–NJP | 567.8 km | 566 km (Wikipedia) |
| NDLS–BSB | 758.2 km | 759 km (timetable) |

## Not included (by design)

This is a static feed only; there is **no realtime (GTFS-RT)**. No public, licensed real-time source for Indian Railways train positions exists today:

- NTES terms forbid systematic download and commercial reuse.
- CRIS and IRCTC APIs are available only under agreement.

## Next steps

- Get the current official Vande Bharat basic fare table and catering-per-OD data, so fares can be generated for every origin–destination pair and direction.
- Extend to all 81 Chair Car pairs from `data/services.csv` once timetables can be cited from official or zonal sources.
- Add the Vande Bharat Sleeper fare table (CC 06 of 2026).
