# Indian-Railways-GTFS

> **UNOFFICIAL.** This project is not produced, endorsed, verified or supported by Indian Railways, the Railway Board, CRIS, IRCTC or any zonal railway. Schedules and fares may be wrong or out of date. **Always confirm times and fares on official channels (IRCTC, NTES, station enquiry) before travelling or buying a ticket.**

A community GTFS feed for Indian Railways, starting with a **Vande Bharat Express pilot** that includes **GTFS Fares v2**. Data is built from open sources: OpenStreetMap, Wikipedia and Government of India circulars and press releases. It does not scrape NTES or IRCTC and does not use any private or unofficial APIs.

## Scope (feed version `vb-20261128`)

| Route | Trains | Runs | Stops | Timetable source |
|---|---|---|---|---|
| Howrah Jn – New Jalpaiguri Jn | `22301` / `22302` | daily except Wednesday | `HWH` `BHP` `MLDT` `BOE` `KNE` `NJP` | Wikipedia "Howrah–New Jalpaiguri Vande Bharat Express", rev [1387091400](https://en.wikipedia.org/w/index.php?oldid=1387091400) |
| Varanasi Jn – New Delhi | `22435` / `22436` | daily except Thursday | `BSB` `PRYJ` `CNB` `NDLS` | Wikipedia "New Delhi – Varanasi Vande Bharat Express", rev [1388041114](https://en.wikipedia.org/w/index.php?oldid=1388041114) (article cites RailRadar) |
| **Mumbai CSMT – Solapur** | `22225` / `22226` | `22225` except Wednesday, `22226` except Thursday | `CSMT` `DR` `TNA` `KYN` `PUNE` `DD` `KWV` `SUR` | Wikipedia "Mumbai CSMT–Solapur Vande Bharat Express", rev [1387725930](https://en.wikipedia.org/w/index.php?oldid=1387725930) with small corrections, see `data/timetables/22225_22226.sources.md` |

All three pairs appear in the official list in [PIB PRID 2288381](https://www.pib.gov.in/PressReleasePage.aspx?PRID=2288381) (23 Jul 2026): #1 `22435/22436`, #7 `22301/22302`, #10 `22225/22226`.

- **Feed:** `release/indian-railways-gtfs-vb.zip`. Unzipped copy in `gtfs/`.
- **Validation:** MobilityData gtfs-validator 8.0.1, `--country_code in`: **0 errors**. There is 1 warning type (`stop_too_far_from_shape_using_user_distance`, 2 notices): the OSM station node for New Delhi is about 169 m from the routed track. Report: `release/validation/`.
- **Calendar:** 28 Nov 2026 – 27 Nov 2027. Service changes, cancellations and special trains are **not** modelled.

### Mumbai-terminus services

The PIB list of 23 Jul 2026 and the Wikipedia Services table give six Chair Car pairs with a terminus at a Mumbai station (`CSMT` or Mumbai Central `MMCT`; there are none at LTT, Dadar or Bandra). `data/mumbai_services.csv` tracks each one:

| Pair | Service | In feed? |
|---|---|---|
| `22225/22226` | Mumbai CSMT – Solapur | **yes** |
| `22223/22224` | Mumbai CSMT – Sainagar Shirdi | no, no current timetable source |
| `22229/22230` | Mumbai CSMT – Madgaon | no, no current timetable source |
| `20705/20706` | Hazur Sahib Nanded – Mumbai CSMT (the former Jalna service, extended in Aug 2025) | no, no current timetable source |
| `20901/20902` | Mumbai Central – Gandhinagar Capital | no, no current timetable source |
| `22961/22962` | Mumbai Central – Ahmedabad | no, no current timetable source |

**Why only one of the six is in the feed.** The current Wikipedia articles for the other five have no timetable: the editors removed them in September 2025 under WP:NOT and WP:RS. The last revisions that carried one are archived in `data/sources/wikipedia_mumbai_historic_revisions.json`. They are stale, because their times disagree with the Railway Board "Days of services" table (March 2025) and with later reports (for example Madgaon arrival 16:00 against 13:10; the Manmad halt added to Shirdi on 27 Nov 2026). The official sources that would settle this (zonal and Railway Board sites, NTES) are unreachable or off limits (see Fares below), and the aggregator sites' terms forbid bulk copying. So the five pairs are listed but **not published**. To add one, put its timetable in `data/timetables/`, add a row to `data/feed_services.csv`, and run the scripts below.

### Fares (GTFS Fares v2)

Vande Bharat fares suit a static feed because they are **fixed, not dynamic**. Per [PIB PRID 2226596](https://www.pib.gov.in/PressReleasePage.aspx?PRID=2226596) (11 Feb 2026), the Ministry has no plan for dynamic fares and gives no concession on Vande Bharat.

How the fare data is modelled:

- `routes.network_id` takes one network per train pair, so these fares do not apply to other trains on the same tracks.
- Each station has an `areas.txt` / `stop_areas.txt` entry.
- `fare_leg_rules.txt` maps origin → destination to `fare_products.txt`. Products are per class (Chair Car, Executive) and meal option (with or without catering). Catering is optional per Commercial Circular 19 of 2019 and its charge is set per origin–destination pair.
- Only adult fares are included. Per Commercial Circular 08 of 2019, Vande Bharat Chair Car has no concession and no child fare.

**Fares without catering are computed from the official Railway Board table.** `scripts/compute_fares.py` uses these inputs:

- the basic fare for the distance slab, from the Vande Bharat columns of the revised Passenger Fare Table w.e.f. 26 Dec 2025 (enclosure to Commercial Circular 24 of 2025; slabs 1–800 km transcribed into `data/fares/vb_basic_fare_table_2025-12-26.csv`)
- the reservation fee (Chair Car ₹40, Executive ₹60)
- the superfast surcharge (Chair Car ₹45, Executive ₹75)
- 5% GST on the sum, rounded up to a whole rupee

The full breakdown is in `data/fares/computed_fares.csv`.

Checked against the IRCTC totals recorded by a third-party site (`data/fares/fare_check.md`), **3 of 4 figures match to the rupee** and the fourth differs by ₹1:

| Train | OD | Class | Computed | Observed |
|---|---|---|---|---|
| `22301` | `HWH→NJP` | CC | ₹1,207 | ₹1,207 |
| `22301` | `HWH→NJP` | EC | ₹2,412 | ₹2,412 |
| `22436` | `NDLS→BSB` | CC | ₹1,472 | ₹1,472 |
| `22436` | `NDLS→BSB` | EC | ₹2,966 | ₹2,967 |

The Indian Express (27 Dec 2025) basic-fare samples at 50, 100, 200 and 300 km also agree with the table.

**Distances.** Charged distance is the tariff distance, which can differ from timetable km (for `22436`, IRCTC uses 771 km against 759 km in the timetable).
- `22225/22226`: fares are computed for **every stop pair in both directions**, from timetable km differences (stops involving `DD` use an estimated chainage). Each product name says "distance from timetable km", so treat these as good estimates.
- `22301/22302` and `22435/22436`: only the full end-to-end journey in both directions, using the IRCTC sample distance. The reverse direction mirrors that distance.

**With catering is provisional.** The catering charge is not in any table available to this project. A "with catering" product exists only where an IRCTC with-catering total was observed, as recorded by a third-party site (`data/fares/observed_fares.csv`). Those are `22301` `HWH→NJP`, `22436` `NDLS→BSB`, `22225` `CSMT→SUR` and `CSMT→PUNE`, and `22226` `SUR→CSMT`. The implied catering charges (observed total minus computed fare) are ₹86–₹433, positive in every case, higher in Executive, and different by direction. They are listed in `fare_check.md`.

**Where the official table came from.** The Railway Board and zonal sites (`indianrailways.gov.in`, `rb.indianrailways.gov.in`, `cr.`, `wr.`, `er.`, `nr.`, `scr.` and `ncr.indianrailways.gov.in`) refuse connections from the build host (headless Chrome via Playwright: `ERR_CONNECTION_CLOSED`; curl: no response; fetch proxy: 504). The Wayback Machine has no snapshot of the 2025–26 PDFs. The enclosure was read from the CommercialPedia-hosted scan of Commercial Circular 24 of 2025 (61 pages): the fare table is on pages 31–32 and the "Other charges" table on page 4. The scan was read by OCR plus visual checking, and 100 of 101 slab rows were confirmed by independent OCR. Please re-verify against the official PDF when it is reachable.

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
| [Commercial Circular 24 of 2025](https://indianrailways.gov.in/railwayboard/uploads/directorate/traffic_comm/Comm_Cir_2025/CC_24_2025.pdf) and the enclosed revised Passenger Fare Table (read from the [CommercialPedia copy](https://pdfs.commercialpedia.in/downloads/railway-letters/2025-commercial-circular-24-passenger-basic-fare-rationalization.pdf), pp. 4, 31–32) | +2 paise/km on AC classes from 26 Dec 2025; **basic fare table, reservation fee and superfast surcharge used by `compute_fares.py`** |
| Railway Board "Days of services" table for Vande Bharat trains, March 2025 ([copy](https://www.timesbull.com/wp-content/uploads/2025/03/Vande_Bharat_Trains_1742534040956.pdf)) | Cross-check of running days and terminal times |
| [vandebharatexpress.info](https://vandebharatexpress.info/routes/mumbai-solapur/) (checked 11–12 Nov 2026) | Cross-check of `22225/22226` stops and times; provisional with-catering totals. Used only for the few values listed in `data/timetables/22225_22226.sources.md` (its terms forbid bulk republication) |
| [Commercial Circular 06 of 2026](https://indianrailways.gov.in/railwayboard/uploads/directorate/traffic_comm/2026/CC%2006%20of%202026.pdf) and [Commercial Circular 05 of 2026](https://rb.indianrailways.gov.in/uploads/directorate/traffic_comm/Comm_Cir_2026/CC%2005%20of%202026%20(1).pdf) | Vande Bharat Sleeper fare structure and catering (documented only; not yet in the feed) |
| Wikipedia [Vande Bharat Express](https://en.wikipedia.org/w/index.php?oldid=1388324122) rev 1388324122 (2026-11-27 16:28 UTC), plus 81 route articles (revision IDs in `data/sources/wikipedia_route_articles.json` and `data/services.csv`) | **Secondary** service index and timetables, cross-checked against PIB |
| OpenStreetMap via Overpass (read-only), OSM base 2026-11-28 05:21 UTC | Railway geometry for `shapes.txt` and station coordinates |
| [vandebharatexpress.info ticket prices](https://vandebharatexpress.info/booking/ticket-price/) (IRCTC enquiry results observed 11 Nov 2026) | Observed totals used to check the computed fares, and the provisional with-catering amounts (secondary source) |

### Wikipedia vs official conflicts

`scripts/crosscheck_services.py` matches the 79 rows in the Wikipedia Services table against the 81 PIB pairs; 78 pairs match by train number. The conflicts are listed in `data/services_conflicts.md`, with hand-checked context in `data/services_conflicts_notes.md`:

- renumbering: Mangaluru–Thiruvananthapuram is `26659/26660` on Wikipedia but `20631/20632` in PIB
- Surat–Udaipur City vs Udaipur–Asarva
- Yesvantpur–Madgaon replacing Madgaon–Mangaluru
- Tatanagar–Patna: PIB lists three pairs, Wikipedia two
- distance differences between sources
- `22225/22226`: Wikipedia lacks the Daund stop and lists a Khandala stop; two 22225 times differ (details in `data/timetables/22225_22226.sources.md`)
- the five other Mumbai-terminus pairs: Wikipedia has no current timetable (see above)

Where Wikipedia and the official sources disagree, the official source wins. The feed uses only services that both list with the same numbers.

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
python3 scripts/compute_fares.py      # fares without catering from the Railway Board table -> data/fares/computed_fares.csv
python3 scripts/build_gtfs.py         # write gtfs/ and release/indian-railways-gtfs-vb.zip
java -jar gtfs-validator-cli.jar -i release/indian-railways-gtfs-vb.zip -o release/validation --country_code in
python3 scripts/crosscheck_services.py  # re-run the Wikipedia vs PIB cross-check
```

| Shape | OSM-routed length | Published distance |
|---|---|---|
| HWH–NJP | 567.8 km | 566 km (Wikipedia) |
| NDLS–BSB | 758.2 km | 759 km (timetable) |
| CSMT–SUR | 452.2 km | 454 km (timetable) |

## Not included (by design)

This is a static feed only; there is **no realtime (GTFS-RT)**. No public, licensed real-time source for Indian Railways train positions exists today:

- NTES terms forbid systematic download and commercial reuse.
- CRIS and IRCTC APIs are available only under agreement.

## Next steps

- Get current official or zonal timetables for the five other Mumbai-terminus pairs (`data/mumbai_services.csv`), then add them to the feed.
- Extend the transcribed fare table beyond 800 km (pages 33–34 of the circular enclosure), and re-verify the table against the official PDF.
- Get per-origin–destination catering charges, so with-catering products can be generated for every pair.
- Extend to all 81 Chair Car pairs from `data/services.csv` once timetables can be cited from official or zonal sources.
- Add the Vande Bharat Sleeper fare table (CC 06 of 2026).
