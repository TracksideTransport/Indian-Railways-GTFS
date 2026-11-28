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

**Official check, 28 Nov 2026.** 148 fares covering every sold stop pair of `22225`/`22226` (88) and `22223`/`22224` (60) were read manually by the project owner from the Indian Railways fare enquiry (https://www.indianrail.gov.in/enquiry/FARE/FareEnquiry.html?locale=en; journey date 29 Nov 2026, GN quota; captcha solved by the owner; not scraped). They are in `official_observed.csv` and are reproduced exactly by `scripts/compute_fares.py` (`fare_check.md`) from the Railway Board table. They show that:

- the enquiry's "base fare" line is a balancing item: total − catering − reservation − superfast − GST, which is the table base plus the ₹0–4 needed to round the **total up to a multiple of ₹5**; it is not a different tariff (an earlier version of this repository mis-modelled this as per-train base overrides and an empirical GST threshold);
- GST is `ceil(5% × (base + reservation + superfast))`;
- charged distance is per origin–destination whole km and can exceed the rounded timetable difference by 1 km (`tariff_chainage.csv`);
- no ticket is sold between Mumbai suburban stations (`CSMT`, `DR`, `TNA`, `KYN`; `suburban_areas.csv`);
- catering depends on direction and segment (official values in `official_observed.csv`).

The Railway Board and zonal sites could not be reached from the build host on 28 Nov 2026 (headless Chrome via Playwright: `ERR_CONNECTION_CLOSED`; curl: no response; fetch proxy: 504). The Wayback Machine has no snapshot of the 2025–26 fare PDFs.

The revised Passenger Fare Table w.e.f. 26.12.2025 was therefore read from the CommercialPedia-hosted scan of Commercial Circular 24 of 2025 (61 pages, https://pdfs.commercialpedia.in/downloads/railway-letters/2025-commercial-circular-24-passenger-basic-fare-rationalization.pdf):

- page 4: "Other charges applicable on passenger fares" (AC Chair Car reservation ₹40 / superfast ₹45; Executive Class ₹60 / ₹75);
- pages 31–32: "Basic fare of Shatabdi, Tejas, Vande Bharat, Gatimaan Express Trains w.e.f. 26.12.2025", Vande Bharat columns (slabs 1–800 km transcribed to `vb_basic_fare_table_2025-12-26.csv`; pages 33–34 cover longer distances and have not been transcribed). That file is a faithful transcription of the scan and is used unchanged.

The table agrees with the Indian Express basic-fare samples of 27 Dec 2025 (50 km ₹243/₹504, 100 km ₹305/₹638, 200 km ₹477, 300 km ₹636) and with all 148 enquiry rows once the ₹5 rounding is applied (see above).

Fares are in `computed_fares.csv` by `scripts/compute_fares.py` (`fare_status` = `verified_official` or `estimated`). Amounts **with** catering exist only for pairs whose catering was observed: official for `22225`/`22226`/`22223`/`22224` (`official_observed.csv`, every sold pair), provisional third-party for `22301` `HWH→NJP` and `22436` `NDLS→BSB` (`observed_fares.csv`, 11 Nov 2026).
