# Service conflicts — hand-checked notes

Checked by hand on 28 Nov 2026. Covers the conflicts in `services_conflicts.md` plus extras the script does not detect.

- **Mangaluru–Thiruvananthapuram**: Wikipedia table row and article use 26659/26660; PIB PRID 2288381 (23 Jul 2026) lists 20631/20632. Likely renumbering after the PIB list — needs official (Southern Railway) confirmation.
- **Surat–Udaipur City 26903/26904**: not in PIB list (service reported starting 3–4 Oct 2026, after PIB). PIB #31 Udaipur–Asarva 26963/26964 has no Wikipedia row; likely extended/replaced. Unconfirmed.
- **Yesvantpur–Madgaon 26655/26656**: Wikipedia says it replaced PIB #37 Madgaon–Mangaluru 20645/20646, which (per Wikipedia citing The Hindu) ran its final trip on 14 Nov 2026. Some route-article infoboxes still show other numbers (e.g. the Mangaluru Central–Madgaon article shows 26657/26658).
- **Tatanagar–Patna**: PIB lists three pairs (20893/20894, 21893/21894, 21895/21896); the Wikipedia article text describes two.
- **Distances**: Wikipedia gives HWH–NJP as 566 km; the IRCTC fare-enquiry sample records 561 km; the OSM-routed shape is 567.8 km. NDLS–BSB: Wikipedia/RailRadar timetable 759 km; IRCTC sample records 771 km; OSM shape 758.2 km. (Fare distances can differ from physical distance; the shape uses OSM physical distance.)
- **Sleeper**: PIB counts 2 Vande Bharat Sleeper services; the Wikipedia Services table lists chair-car services only.
- **OSM (not edited)**: OSM has only 8 Vande Bharat `route=train` relations; one has `ref=22332` while its name says 22232. Reported here only — no OSM edits are made by this project.

## Mumbai-terminus expansion (28 Nov 2026)

- **22225/22226 Mumbai CSMT–Solapur**: Wikipedia rev 1387725930 lacks Daund Jn, lists a Khandala stop in 22226 only, and has 22225 Kalyan / Kurduvadi times 3 and 8 minutes later than the cross-check source. Resolved in `data/timetables/22225_22226.sources.md`. The article text says "except Wednesdays" for the pair; the Railway Board table (Mar 2025) says 22225 except Wednesday and 22226 except Thursday.
- **Other four Mumbai-terminus pairs**: Wikipedia timetables were removed in Sept 2025 (WP:NOT/WP:RS); the archived revisions disagree with the Railway Board table (e.g. 22229/22230 Madgaon times). Not published; see `data/mumbai_services.csv`. (22223/22224 was added on 28 Nov 2026 from the official Reserved Train Schedule, which includes the Manmad halt added in Nov 2026.)
- **20705/20706**: PIB names it Nanded–CSMT; the Railway Board Mar 2025 table has it as Jalna–CSMT (extended to Nanded from 27 Aug 2025).
- **Distances**: CSMT–Solapur is 454.0 km in Wikipedia, 455 km on the cross-check page; the OSM-routed shape is 452.2 km.
