# Official Vande Bharat fare rules used by this repo

| Rule | Source |
|---|---|
| Chair Car basic fare = 1.4 × Shatabdi CC; Executive = 1.3 × Shatabdi EC; reservation, superfast, catering, GST extra; no concession and no child fare (full adult tickets only) | Railway Board Commercial Circular No. 08 of 2019, 12 Feb 2019 — https://indianrailways.gov.in/railwayboard/uploads/directorate/traffic_comm/CC-2019/CC%2008%20of%202019.pdf |
| Catering tariff per service; zonal railway + IRCTC fix catering per station pair; Optional Catering Service applies to all Vande Bharat Express trains | Railway Board Commercial Circular No. 19 of 2019 — https://rb.indianrailways.gov.in/uploads/directorate/tourism/downloads/CC_49_2019.pdf ; TAG 2026 Menu_Meals.pdf |
| AC classes (incl. Vande Bharat) basic fares +2 paise/PKM from 26 Dec 2025; reservation fee and superfast charge unchanged; GST and rounding unchanged | Railway Board Commercial Circular No. 24 of 2025, 25 Dec 2025 — https://indianrailways.gov.in/railwayboard/uploads/directorate/traffic_comm/Comm_Cir_2025/CC_24_2025.pdf ; PIB PRID 2208532 |
| No plan for dynamic fares on Vande Bharat Chair Car or Sleeper; no fare concession on Vande Bharat | PIB PRID 2226596, 11 Feb 2026 — https://www.pib.gov.in/PressReleasePage.aspx?PRID=2226596 |
| Vande Bharat Sleeper: all-inclusive basic fare table, GST extra, 400 km minimum, no RAC | Railway Board Commercial Circular No. 06 of 2026, 15 Jan 2026 (supersedes CC 03 of 2026) — https://indianrailways.gov.in/railwayboard/uploads/directorate/traffic_comm/2026/CC%2006%20of%202026.pdf |
| Vande Bharat Sleeper catering included in fare, not levied separately | Railway Board Commercial Circular No. 05 of 2026 — https://rb.indianrailways.gov.in/uploads/directorate/traffic_comm/Comm_Cir_2026/CC%2005%20of%202026%20(1).pdf |

## Status of rupee amounts

The Railway Board and zonal sites could not be reached from the build host on 28 Nov 2026 (headless Chrome via Playwright: `ERR_CONNECTION_CLOSED`; curl: no response; fetch proxy: 504). The Wayback Machine has no snapshot of the 2025–26 fare PDFs.

The revised Passenger Fare Table w.e.f. 26.12.2025 was instead read from the CommercialPedia-hosted scan of Commercial Circular 24 of 2025 (61 pages, https://pdfs.commercialpedia.in/downloads/railway-letters/2025-commercial-circular-24-passenger-basic-fare-rationalization.pdf):

- page 4: "Other charges applicable on passenger fares" (AC Chair Car reservation ₹40 / superfast ₹45; Executive Class ₹60 / ₹75);
- pages 31–32: "Basic fare of Shatabdi, Tejas, Vande Bharat, Gatimaan Express Trains w.e.f. 26.12.2025", Vande Bharat columns (slabs 1–800 km transcribed to `vb_basic_fare_table_2025-12-26.csv`; pages 33–34 cover longer distances and have not been transcribed).

The scan was read by OCR plus visual checking. Independent OCR passes saw both values in 100 of 101 rows; the remaining row (51–55 km: ₹293 / ₹607) was confirmed by eye and by a published summary. The table agrees with the Indian Express basic-fare samples of 27 Dec 2025 (50 km ₹243/₹504, 100 km ₹305/₹638, 200 km ₹477, 300 km ₹636) and, with 5% GST rounded up, with 3 of 4 IRCTC totals recorded by a third-party site (the fourth is ₹1 off; see `fare_check.md`). Re-verify against the official PDF when it is reachable.

Fares **without** catering are computed in `computed_fares.csv` by `scripts/compute_fares.py`. Amounts **with** catering exist only as provisional observed IRCTC totals in `observed_fares.csv` (third-party record, 11–12 Nov 2026); no official per-origin–destination catering table was available.
