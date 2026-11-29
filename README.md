# Indian-Railways-GTFS

[![Validate GTFS](https://github.com/TracksideTransport/Indian-Railways-GTFS/actions/workflows/validate.yml/badge.svg)](https://github.com/TracksideTransport/Indian-Railways-GTFS/actions/workflows/validate.yml)

> **UNOFFICIAL.** This project is not produced, endorsed, verified or supported by Indian Railways, the Railway Board, CRIS, IRCTC or any zonal railway. Schedules and fares may be wrong or out of date. **Always confirm times and fares on official channels (IRCTC, NTES, station enquiry) before travelling or buying a ticket.**

A community GTFS feed for Indian Railways, starting with a **Vande Bharat Express pilot** that includes **GTFS Fares v2**. Data is built from open sources: OpenStreetMap, Wikipedia and Government of India circulars and press releases. It does not scrape NTES or IRCTC and does not use any private or unofficial APIs. A few fares were read manually from the official fare enquiry by a person (see Fares).

## Scope (feed version `vb-20261128`)

| Route | Trains | Runs | Stops | Timetable source |
|---|---|---|---|---|
| Howrah Jn – New Jalpaiguri Jn | `22301` / `22302` | daily except Wednesday | `HWH` `BHP` `MLDT` `BOE` `KNE` `NJP` | Wikipedia "Howrah–New Jalpaiguri Vande Bharat Express", rev [1387091400](https://en.wikipedia.org/w/index.php?oldid=1387091400) |
| Varanasi Jn – New Delhi | `22435` / `22436` | daily except Thursday | `BSB` `PRYJ` `CNB` `NDLS` | Wikipedia "New Delhi – Varanasi Vande Bharat Express", rev [1388041114](https://en.wikipedia.org/w/index.php?oldid=1388041114) (article cites RailRadar) |
| **Mumbai CSMT – Solapur** | `22225` / `22226` | `22225` except Wednesday, `22226` except Thursday | `CSMT` `DR` `TNA` `KYN` `PUNE` `DD` `KWV` `SUR` | Wikipedia "Mumbai CSMT–Solapur Vande Bharat Express", rev [1387725930](https://en.wikipedia.org/w/index.php?oldid=1387725930) with small corrections, see `data/timetables/22225_22226.sources.md` |
| **Mumbai CSMT – Sainagar Shirdi** | `22223` / `22224` | daily except Tuesday | `CSMT` `DR` `TNA` `KYN` `NK` `MMR` `SNSI` (non-halting `KSRA`, `IGP`, `ANK` omitted) | Indian Railways Reserved Train Schedule (`indianrail.gov.in`), retrieved 28 Nov 2026, supplied by the project owner; see `data/timetables/22223_22224.sources.md` |

All four pairs appear in the official list in [PIB PRID 2288381](https://www.pib.gov.in/PressReleasePage.aspx?PRID=2288381) (23 Jul 2026): #1 `22435/22436`, #7 `22301/22302`, #9 `22223/22224`, #10 `22225/22226`.

- **Feed:** `release/indian-railways-gtfs-vb.zip`. Unzipped copy in `gtfs/`.
- **Validation:** MobilityData gtfs-validator 8.0.1, `--country_code in`: **0 errors**. There is 1 warning type (`stop_too_far_from_shape_using_user_distance`, 4 notices): the OSM station nodes for New Delhi (`22435`/`22436`, about 169 m) and Sainagar Shirdi (`22223`, about 139 m; the shape ends at the nearest main-line node) are not on the routed track. Report: `release/validation/`.
- **Calendar:** 28 Nov 2026 – 27 Nov 2027. Service changes, cancellations and special trains are **not** modelled.

### Mumbai-terminus services

The PIB list of 23 Jul 2026 and the Wikipedia Services table give six Chair Car pairs with a terminus at a Mumbai station (`CSMT` or Mumbai Central `MMCT`; there are none at LTT, Dadar or Bandra). `data/mumbai_services.csv` tracks each one:

| Pair | Service | In feed? |
|---|---|---|
| `22225/22226` | Mumbai CSMT – Solapur | **yes** |
| `22223/22224` | Mumbai CSMT – Sainagar Shirdi | **yes** (timetable from the official Reserved Train Schedule, 28 Nov 2026) |
| `22229/22230` | Mumbai CSMT – Madgaon | no, no current timetable source |
| `20705/20706` | Hazur Sahib Nanded – Mumbai CSMT (the former Jalna service, extended in Aug 2025) | no, no current timetable source |
| `20901/20902` | Mumbai Central – Gandhinagar Capital | no, no current timetable source |
| `22961/22962` | Mumbai Central – Ahmedabad | no, no current timetable source |

**Why only two of the six are in the feed.** `22223/22224` was added from the official Indian Railways schedule (28 Nov 2026), which includes the Manmad Jn halt added in Nov 2026. The current Wikipedia articles for the other four have no timetable: the editors removed them in September 2025 under WP:NOT and WP:RS. The last revisions that carried one are archived in `data/sources/wikipedia_mumbai_historic_revisions.json`. They are stale, because their times disagree with the Railway Board "Days of services" table (March 2025) and with later reports (for example Madgaon arrival 16:00 against 13:10; the Manmad halt added to Shirdi on 27 Nov 2026). The official sources that would settle this (zonal and Railway Board sites, NTES) are unreachable or off limits (see Fares below), and the aggregator sites' terms forbid bulk copying. So the four pairs are listed but **not published**. To add one, put its timetable in `data/timetables/`, add a row to `data/feed_services.csv`, and run the scripts below.

### Fares (GTFS Fares v2)

Vande Bharat fares suit a static feed because they are **fixed, not dynamic**. Per [PIB PRID 2226596](https://www.pib.gov.in/PressReleasePage.aspx?PRID=2226596) (11 Feb 2026), the Ministry has no plan for dynamic fares and gives no concession on Vande Bharat.

How the fare data is modelled:

- `routes.network_id` takes one network per train pair, so these fares do not apply to other trains on the same tracks.
- Each station has an `areas.txt` / `stop_areas.txt` entry.
- `fare_leg_rules.txt` maps origin → destination to `fare_products.txt`. **The fares in the GTFS are the official bookable fares only**: the totals quoted by the Indian Railways fare enquiry (`indianrail.gov.in`) on 28 Nov 2026 for a General-quota ticket **including catering** (148 fares, one product per train, pair and class, named `AC Chair Car (incl. catering)` or `Executive Chair Car (incl. catering)`). Catering opt-out exists at booking, but its price is not published, so no opted-out fares are included. Nothing estimated, model-derived or third-party is published as a fare. `22301/22302` and `22435/22436` are in the feed as routes and trips **without fares**.
- Only adult fares are included. Per Commercial Circular 08 of 2019, Vande Bharat Chair Car has no concession and no child fare.

#### Fare verification status (as of 28 Nov 2026)

| Service | Status |
|---|---|
| `22225` / `22226` (Mumbai CSMT ↔ Solapur) | **Every sold stop pair, both classes, in both directions is verified against the official Indian Railways fare enquiry on 28 Nov 2026** (44 rows for each train; 22 non-suburban pairs × 2 classes). |
| `22223` / `22224` (Mumbai CSMT ↔ Sainagar Shirdi) | **Every sold stop pair, both classes, in both directions is verified** the same way (30 rows for each train; 15 pairs × 2 classes). |
| `22301` / `22302` (Howrah ↔ New Jalpaiguri) | **No fares in the GTFS** (not yet observed on the official enquiry). |
| `22435` / `22436` (New Delhi ↔ Varanasi) | **No fares in the GTFS** (not yet observed on the official enquiry). |

The 148 official rows (`data/fares/official_observed.csv`) were read **manually by the project owner** from the [Indian Railways fare enquiry](https://www.indianrail.gov.in/enquiry/FARE/FareEnquiry.html?locale=en) (journey date 29 Nov 2026, General quota; fuel, concession, tatkal and dynamic charges all 0). The captcha was solved by the owner, and nothing in this repository queries that site or bypasses its captcha. **Fare charts** for all four trains are in [`docs/fare_charts.md`](docs/fare_charts.md) (CSV copies in `data/fares/charts/`). New observations drop into that file: one row per (train, from, to, class), then re-run `scripts/fit_chainage.py` and `scripts/compute_fares.py`.

**Method.** `scripts/compute_fares.py` **reproduces all 148 official rows exactly** (distance, base line, GST line, total including the official catering), with no per-train or per-slab overrides and no misfits. The result is in `data/fares/fare_check.md`. The model:

- **`S`** = table base for the distance slab + reservation + superfast. The table is the Vande Bharat columns of the Railway Board fare table w.e.f. 26 Dec 2025 (Commercial Circular 24 of 2025, `data/fares/vb_basic_fare_table_2025-12-26.csv`). Reservation is Chair Car ₹40 / Executive ₹60 and superfast is ₹45 / ₹75.
- **GST** = `ceil(5% × S)`, in whole rupees.
- **Total** = the next multiple of ₹5 at or above `S + GST + catering`. Every official total is a multiple of 5.
- **The enquiry's "base fare" line is a balancing item**: total − catering − reservation − superfast − GST. It equals the table base plus the ₹0–4 needed to round the total up to ₹5. This explains why the enquiry's base differed from the table by 0–4 rupees in 108 of the 148 observed rows (rounding adjustment +0: 36, +1: 27, +2: 20, +3: 24, +4: 41), and why it differs between trains and directions (their catering differs, so the rounding differs). The table transcription is correct.
- **Distance.** The charged distance is a whole km, **per origin–destination**; it is not the difference of whole-km timetable chainages (for example `CSMT→SUR` is 455 km officially against 454.0 by the timetable, and `PUNE→KWV` is 185 against 184). Official distances are now known for every sold pair and are used directly. They are consistent with `ceil()` of a difference of a finer chainage; `scripts/fit_chainage.py` fits one per service (`data/fares/tariff_chainage.csv`, within about 1.6 km of the timetable) that reproduces all of them. The chainage only matters for pairs not yet observed (none on these four trains).
- **Indicative opted-out totals (not in the GTFS).** `docs/fare_charts.md` and `data/fares/computed_fares.csv` also carry a without-catering total, computed by applying the same round-up-to-₹5 to `S + GST`. No opted-out fare has been observed, so it is **indicative only** and is deliberately left out of `fare_products.txt`. The model scripts stay in the repository.
- **Other services.** `22301/22302` and `22435/22436` have fares for the full end-to-end journey only (distance from a published IRCTC sample, mirrored for the reverse direction; `22436` is 771 km against 759 km in the timetable).
- **No tickets within the Mumbai suburban area.** The enquiry rejects `CSMT→DR`, `CSMT→TNA` and `CSMT→KYN` ("SRC DESTINATION PAIR OF SAME SUBURBAN AREA IS INVALID"). The feed has **no fare rules** among `CSMT`, `DR`, `TNA` and `KYN` (`data/fares/suburban_areas.csv`). Only `CSMT→` was tested, so `DR`/`TNA`/`KYN` among themselves follow the same rule by assumption. `KYN→PUNE` is sold normally.

**Catering is official but sparse, and depends on direction and segment.** It is set by origin–destination and by the meal service on that segment (Commercial Circular 19 of 2019); there is no formula. Observed values (CC / EC): `22225` `CSMT`/`KYN`→`PUNE` ₹85 / ₹124; `22225` `CSMT`→`DD`/`KWV`/`SUR` ₹307 / ₹368; `22225` from `PUNE`, `DD` or `KWV`→`DD`/`KWV`/`SUR` ₹241 / ₹263; `22226` `SUR`→`PUNE`/`CSMT` ₹156 / ₹189; `22223` `CSMT`→`NK`/`MMR`/`SNSI` ₹156 / ₹189, `NK→MMR` ₹34 / ₹34, `MMR→SNSI` ₹141 / ₹174; `22224` `SNSI`→`MMR`/`NK` ₹85 / ₹124 and `SNSI→CSMT` ₹307 / ₹368. The full per-pair values are in `data/fares/official_observed.csv` and the fare charts. A "with catering" product is generated **only for the exact pairs observed** (148 official rows, plus 4 provisional third-party rows for `22301` `HWH→NJP` and `22436` `NDLS→BSB`). Every other pair has a "without catering (opted out)" product only; nothing is extrapolated.

Only adult fares are included. The full breakdown, including `fare_status` (`verified_official` or `estimated`) and `distance_basis` for every row, is in `data/fares/computed_fares.csv`. What remains unknown: opted-out prices (indicative only, not in the GTFS), and fares for `22301/22302` and `22435/22436`.

**Where the Railway Board table came from.** The Railway Board and zonal sites (`indianrailways.gov.in`, `rb.indianrailways.gov.in`, `cr.`, `wr.`, `er.`, `nr.`, `scr.` and `ncr.indianrailways.gov.in`) refuse connections from the build host (headless Chrome via Playwright: `ERR_CONNECTION_CLOSED`; curl: no response; fetch proxy: 504). The Wayback Machine has no snapshot of the 2025–26 PDFs. The enclosure was read from the CommercialPedia-hosted scan of Commercial Circular 24 of 2025 (61 pages): the fare table is on pages 31–32 and the "Other charges" table on page 4. The table transcription was re-checked at 400 dpi and is faithful; the model above reproduces every official fare from it.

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
- the four other Mumbai-terminus pairs: Wikipedia has no current timetable (see above)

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
python3 scripts/fit_chainage.py       # optional: refit tariff chainage to official distances -> data/fares/tariff_chainage.csv
python3 scripts/compute_fares.py      # fares (no catering) calibrated to official observations -> data/fares/computed_fares.csv, fare_check.md
python3 scripts/build_fare_charts.py # docs/fare_charts.md and data/fares/charts/*.csv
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

- Get current official or zonal timetables for the four other Mumbai-terminus pairs (`data/mumbai_services.csv`), then add them to the feed.
- Add fares for `22301/22302` and `22435/22436` (all sold pairs) the same way: a manual, captcha-solved enquiry lookup by a person, saved in `data/fares/official_observed.csv`.
- Extend the transcribed fare table beyond 800 km (pages 33–34 of the circular enclosure), and explain the 1–4 rupee differences between the scan table and the enquiry.
- Observe an opted-out fare on the official enquiry (or an official table of the opt-out price), so a without-catering product can be published.
- Extend to all 81 Chair Car pairs from `data/services.csv` once timetables can be cited from official or zonal sources.
- Add the Vande Bharat Sleeper fare table (CC 06 of 2026).
