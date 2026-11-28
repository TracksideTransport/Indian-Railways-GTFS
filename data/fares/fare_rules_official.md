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

The current (w.e.f. 26 Dec 2025) Vande Bharat basic fare table is part of the Railway Board's revised Passenger Fare Table. It was **not retrievable** while building this pilot (rb.indianrailways.gov.in refused connections from the build host and timed out via a fetch proxy on 28 Nov 2026). The 2019 table enclosed with CC 08 of 2019 cannot be brought forward exactly with the published per-km increments (checked against IRCTC samples), so it is **not** used to compute fares.

Pilot fare amounts in `observed_fares.csv` are IRCTC fare-enquiry totals as recorded by a third-party site on 11 Nov 2026. They are **provisional** and must be re-verified against IRCTC fare enquiry (manually, not by scraping) or replaced once the official table is obtained.
