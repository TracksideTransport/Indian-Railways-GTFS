# Fare charts: Mumbai CSMT – Solapur and CSMT – Sainagar Shirdi Vande Bharat

> **UNOFFICIAL.** Always confirm fares on IRCTC / the official fare enquiry before buying a ticket. Fares are for adults, General quota, as shown by the Indian Railways fare enquiry for a journey on 29 Nov 2026 (observed 28 Nov 2026 by the project owner). Rates can change.

**How to read these tables.** Rows are the boarding station and columns the destination, in the train's stop order. Each cell is `A / B` in rupees: **A** = indicative ticket **without catering** (opted out; not in the GTFS), **B** = ticket **with catering** (the total the enquiry showed). `n/s` = **not sold**: no ticket is sold between `CSMT`, `DR`, `TNA` and `KYN` (same Mumbai suburban area). `–` = the train does not run that way.

- **B is an official observed total** for every pair in these tables.
- **A is INDICATIVE ONLY and is NOT in the GTFS feed** (the feed carries only the official with-catering fares, B). A is computed, not observed; no opted-out price is published. The model reproduces all 148 observed fares exactly: table base + reservation + superfast, GST = ceil(5%), and the total rounded up to the next ₹5 (catering included in the rounding for B). A applies the same rounding without catering, which is an **assumption**: no opted-out fare has been observed. Catering opt-out exists at booking, so the real opted-out price may differ.
- Catering differs by direction and segment, so the difference B − A is not constant.
- Machine-readable copies are in `data/fares/charts/` (one CSV per train, class and kind). Method and data: [`data/fares/fare_check.md`](../data/fares/fare_check.md), [`data/fares/official_observed.csv`](../data/fares/official_observed.csv).

## 22225: Mumbai CSMT → Solapur

Stations: `CSMT` Mumbai CSMT; `DR` Dadar Central; `TNA` Thane; `KYN` Kalyan Junction; `PUNE` Pune Junction; `DD` Daund Junction; `KWV` Kurduvadi Junction; `SUR` Solapur

### 22225 Chair Car (`CC`): indicative without catering (not in GTFS) / official with catering, ₹

| from \ to | `CSMT` | `DR` | `TNA` | `KYN` | `PUNE` | `DD` | `KWV` | `SUR` |
|---|---|---|---|---|---|---|---|---|
| `CSMT` | – | n/s | n/s | n/s | 580 / 665 | 710 / 1020 | 885 / 1190 | 1010 / 1315 |
| `DR` | – | – | n/s | n/s | 565 / 650 | 695 / 1000 | 870 / 1175 | 995 / 1300 |
| `TNA` | – | – | – | n/s | 520 / 605 | 650 / 960 | 835 / 1140 | 960 / 1270 |
| `KYN` | – | – | – | – | 485 / 570 | 615 / 920 | 810 / 1115 | 935 / 1245 |
| `PUNE` | – | – | – | – | – | 405 / 650 | 565 / 805 | 700 / 940 |
| `DD` | – | – | – | – | – | – | 440 / 680 | 570 / 815 |
| `KWV` | – | – | – | – | – | – | – | 405 / 650 |
| `SUR` | – | – | – | – | – | – | – | – |

### 22225 Executive Chair Car (`EC`): indicative without catering (not in GTFS) / official with catering, ₹

| from \ to | `CSMT` | `DR` | `TNA` | `KYN` | `PUNE` | `DD` | `KWV` | `SUR` |
|---|---|---|---|---|---|---|---|---|
| `CSMT` | – | n/s | n/s | n/s | 1155 / 1280 | 1410 / 1780 | 1760 / 2125 | 2015 / 2380 |
| `DR` | – | – | n/s | n/s | 1115 / 1235 | 1380 / 1745 | 1725 / 2090 | 1975 / 2345 |
| `TNA` | – | – | – | n/s | 1025 / 1150 | 1295 / 1665 | 1665 / 2035 | 1920 / 2290 |
| `KYN` | – | – | – | – | 955 / 1080 | 1220 / 1590 | 1600 / 1970 | 1855 / 2220 |
| `PUNE` | – | – | – | – | – | 800 / 1065 | 1115 / 1375 | 1395 / 1655 |
| `DD` | – | – | – | – | – | – | 870 / 1135 | 1130 / 1395 |
| `KWV` | – | – | – | – | – | – | – | 800 / 1065 |
| `SUR` | – | – | – | – | – | – | – | – |

### 22225 charged distance (km)

| from \ to | `CSMT` | `DR` | `TNA` | `KYN` | `PUNE` | `DD` | `KWV` | `SUR` |
|---|---|---|---|---|---|---|---|---|
| `CSMT` | – | n/s | n/s | n/s | 192 | 267 | 376 | 455 |
| `DR` | – | – | n/s | n/s | 183 | 258 | 368 | 446 |
| `TNA` | – | – | – | n/s | 159 | 234 | 343 | 422 |
| `KYN` | – | – | – | – | 139 | 214 | 323 | 402 |
| `PUNE` | – | – | – | – | – | 76 | 185 | 263 |
| `DD` | – | – | – | – | – | – | 110 | 188 |
| `KWV` | – | – | – | – | – | – | – | 79 |
| `SUR` | – | – | – | – | – | – | – | – |

## 22226: Solapur → Mumbai CSMT

Stations: `SUR` Solapur; `KWV` Kurduvadi Junction; `DD` Daund Junction; `PUNE` Pune Junction; `KYN` Kalyan Junction; `TNA` Thane; `DR` Dadar Central; `CSMT` Mumbai CSMT

### 22226 Chair Car (`CC`): indicative without catering (not in GTFS) / official with catering, ₹

| from \ to | `SUR` | `KWV` | `DD` | `PUNE` | `KYN` | `TNA` | `DR` | `CSMT` |
|---|---|---|---|---|---|---|---|---|
| `SUR` | – | 405 / 440 | 570 / 730 | 700 / 855 | 935 / 1090 | 960 / 1120 | 995 / 1150 | 1010 / 1165 |
| `KWV` | – | – | 440 / 580 | 565 / 705 | 810 / 950 | 835 / 975 | 870 / 1010 | 885 / 1025 |
| `DD` | – | – | – | 405 / 550 | 615 / 755 | 650 / 795 | 695 / 835 | 710 / 855 |
| `PUNE` | – | – | – | – | 485 / 625 | 520 / 660 | 565 / 705 | 580 / 720 |
| `KYN` | – | – | – | – | – | n/s | n/s | n/s |
| `TNA` | – | – | – | – | – | – | n/s | n/s |
| `DR` | – | – | – | – | – | – | – | n/s |
| `CSMT` | – | – | – | – | – | – | – | – |

### 22226 Executive Chair Car (`EC`): indicative without catering (not in GTFS) / official with catering, ₹

| from \ to | `SUR` | `KWV` | `DD` | `PUNE` | `KYN` | `TNA` | `DR` | `CSMT` |
|---|---|---|---|---|---|---|---|---|
| `SUR` | – | 800 / 835 | 1130 / 1320 | 1395 / 1585 | 1855 / 2045 | 1920 / 2110 | 1975 / 2165 | 2015 / 2205 |
| `KWV` | – | – | 870 / 1045 | 1115 / 1285 | 1600 / 1775 | 1665 / 1840 | 1725 / 1895 | 1760 / 1935 |
| `DD` | – | – | – | 800 / 975 | 1220 / 1395 | 1295 / 1470 | 1380 / 1550 | 1410 / 1585 |
| `PUNE` | – | – | – | – | 955 / 1130 | 1025 / 1200 | 1115 / 1285 | 1155 / 1330 |
| `KYN` | – | – | – | – | – | n/s | n/s | n/s |
| `TNA` | – | – | – | – | – | – | n/s | n/s |
| `DR` | – | – | – | – | – | – | – | n/s |
| `CSMT` | – | – | – | – | – | – | – | – |

### 22226 charged distance (km)

| from \ to | `SUR` | `KWV` | `DD` | `PUNE` | `KYN` | `TNA` | `DR` | `CSMT` |
|---|---|---|---|---|---|---|---|---|
| `SUR` | – | 79 | 188 | 263 | 402 | 422 | 446 | 455 |
| `KWV` | – | – | 110 | 185 | 323 | 343 | 368 | 376 |
| `DD` | – | – | – | 76 | 214 | 234 | 258 | 267 |
| `PUNE` | – | – | – | – | 139 | 159 | 183 | 192 |
| `KYN` | – | – | – | – | – | n/s | n/s | n/s |
| `TNA` | – | – | – | – | – | – | n/s | n/s |
| `DR` | – | – | – | – | – | – | – | n/s |
| `CSMT` | – | – | – | – | – | – | – | – |

## 22223: Mumbai CSMT → Sainagar Shirdi

Stations: `CSMT` Mumbai CSMT; `DR` Dadar Central; `TNA` Thane; `KYN` Kalyan Junction; `NK` Nashik Road; `MMR` Manmad Junction; `SNSI` Sainagar Shirdi

### 22223 Chair Car (`CC`): indicative without catering (not in GTFS) / official with catering, ₹

| from \ to | `CSMT` | `DR` | `TNA` | `KYN` | `NK` | `MMR` | `SNSI` |
|---|---|---|---|---|---|---|---|
| `CSMT` | – | n/s | n/s | n/s | 570 / 730 | 700 / 855 | 835 / 990 |
| `DR` | – | – | n/s | n/s | 555 / 710 | 690 / 845 | 825 / 980 |
| `TNA` | – | – | – | n/s | 510 / 665 | 645 / 800 | 770 / 925 |
| `KYN` | – | – | – | – | 475 / 615 | 605 / 750 | 745 / 890 |
| `NK` | – | – | – | – | – | 405 / 440 | 520 / 660 |
| `MMR` | – | – | – | – | – | – | 410 / 550 |
| `SNSI` | – | – | – | – | – | – | – |

### 22223 Executive Chair Car (`EC`): indicative without catering (not in GTFS) / official with catering, ₹

| from \ to | `CSMT` | `DR` | `TNA` | `KYN` | `NK` | `MMR` | `SNSI` |
|---|---|---|---|---|---|---|---|
| `CSMT` | – | n/s | n/s | n/s | 1130 / 1320 | 1395 / 1585 | 1665 / 1855 |
| `DR` | – | – | n/s | n/s | 1100 / 1290 | 1360 / 1550 | 1630 / 1820 |
| `TNA` | – | – | – | n/s | 1005 / 1195 | 1275 / 1465 | 1535 / 1725 |
| `KYN` | – | – | – | – | 940 / 1115 | 1205 / 1380 | 1475 / 1650 |
| `NK` | – | – | – | – | – | 800 / 830 | 1025 / 1200 |
| `MMR` | – | – | – | – | – | – | 805 / 975 |
| `SNSI` | – | – | – | – | – | – | – |

### 22223 charged distance (km)

| from \ to | `CSMT` | `DR` | `TNA` | `KYN` | `NK` | `MMR` | `SNSI` |
|---|---|---|---|---|---|---|---|
| `CSMT` | – | n/s | n/s | n/s | 188 | 261 | 343 |
| `DR` | – | – | n/s | n/s | 179 | 252 | 334 |
| `TNA` | – | – | – | n/s | 155 | 228 | 310 |
| `KYN` | – | – | – | – | 134 | 207 | 290 |
| `NK` | – | – | – | – | – | 74 | 156 |
| `MMR` | – | – | – | – | – | – | 83 |
| `SNSI` | – | – | – | – | – | – | – |

## 22224: Sainagar Shirdi → Mumbai CSMT

Stations: `SNSI` Sainagar Shirdi; `MMR` Manmad Junction; `NK` Nashik Road; `KYN` Kalyan Junction; `TNA` Thane; `DR` Dadar Central; `CSMT` Mumbai CSMT

### 22224 Chair Car (`CC`): indicative without catering (not in GTFS) / official with catering, ₹

| from \ to | `SNSI` | `MMR` | `NK` | `KYN` | `TNA` | `DR` | `CSMT` |
|---|---|---|---|---|---|---|---|
| `SNSI` | – | 410 / 495 | 520 / 605 | 745 / 1055 | 770 / 1075 | 825 / 1135 | 835 / 1140 |
| `MMR` | – | – | 405 / 440 | 605 / 850 | 645 / 885 | 690 / 930 | 700 / 940 |
| `NK` | – | – | – | 475 / 715 | 510 / 750 | 555 / 795 | 570 / 815 |
| `KYN` | – | – | – | – | n/s | n/s | n/s |
| `TNA` | – | – | – | – | – | n/s | n/s |
| `DR` | – | – | – | – | – | – | n/s |
| `CSMT` | – | – | – | – | – | – | – |

### 22224 Executive Chair Car (`EC`): indicative without catering (not in GTFS) / official with catering, ₹

| from \ to | `SNSI` | `MMR` | `NK` | `KYN` | `TNA` | `DR` | `CSMT` |
|---|---|---|---|---|---|---|---|
| `SNSI` | – | 805 / 925 | 1025 / 1150 | 1475 / 1845 | 1535 / 1900 | 1630 / 2000 | 1665 / 2035 |
| `MMR` | – | – | 800 / 830 | 1205 / 1465 | 1275 / 1535 | 1360 / 1625 | 1395 / 1655 |
| `NK` | – | – | – | 940 / 1200 | 1005 / 1270 | 1100 / 1360 | 1130 / 1395 |
| `KYN` | – | – | – | – | n/s | n/s | n/s |
| `TNA` | – | – | – | – | – | n/s | n/s |
| `DR` | – | – | – | – | – | – | n/s |
| `CSMT` | – | – | – | – | – | – | – |

### 22224 charged distance (km)

| from \ to | `SNSI` | `MMR` | `NK` | `KYN` | `TNA` | `DR` | `CSMT` |
|---|---|---|---|---|---|---|---|
| `SNSI` | – | 83 | 156 | 290 | 310 | 334 | 343 |
| `MMR` | – | – | 74 | 207 | 228 | 252 | 261 |
| `NK` | – | – | – | 134 | 155 | 179 | 188 |
| `KYN` | – | – | – | – | n/s | n/s | n/s |
| `TNA` | – | – | – | – | – | n/s | n/s |
| `DR` | – | – | – | – | – | – | n/s |
| `CSMT` | – | – | – | – | – | – | – |

## Station key

| Code | Station |
|---|---|
| `CSMT` | Mumbai CSMT |
| `DD` | Daund Junction |
| `DR` | Dadar Central |
| `KWV` | Kurduvadi Junction |
| `KYN` | Kalyan Junction |
| `MMR` | Manmad Junction |
| `NK` | Nashik Road |
| `PUNE` | Pune Junction |
| `SNSI` | Sainagar Shirdi |
| `SUR` | Solapur |
| `TNA` | Thane |
