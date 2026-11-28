# Computed vs official fares

Official = Indian Railways fare enquiry, observed manually by the project owner on 28 Nov 2026 (journey date 29 Nov 2026, GN quota; `data/fares/official_observed.csv`).
Computed = `scripts/compute_fares.py` (see its docstring for the model).

## 1. Official rows reproduced by the computed fares (base, GST, total incl. official catering)

| Train | OD | Class | Official km | Chainage-derived km | Base official | Base from scan table | Scan Δ | Base source used | GST official/computed | Total official | Total computed (no catering + catering) | Match |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `22225` | `KYN→PUNE` | EC | 139 | 139 | 775 | 774 | +1 | official_observed | 46/46 | ₹1080 | ₹1080 | yes |
| `22225` | `KYN→PUNE` | CC | 139 | 139 | 377 | 374 | +3 | official_observed | 23/23 | ₹570 | ₹570 | yes |
| `22225` | `CSMT→PUNE` | CC | 192 | 192 | 467 | 466 | +1 | official_observed | 28/28 | ₹665 | ₹665 | yes |
| `22225` | `CSMT→PUNE` | EC | 192 | 192 | 966 | 962 | +4 | official_observed | 55/55 | ₹1280 | ₹1280 | yes |
| `22225` | `CSMT→DD` | CC | 267 | 267 | 594 | 591 | +3 | official_observed | 34/34 | ₹1020 | ₹1020 | yes |
| `22225` | `CSMT→DD` | EC | 267 | 267 | 1209 | 1206 | +3 | official_observed | 68/68 | ₹1780 | ₹1780 | yes |
| `22225` | `CSMT→KWV` | EC | 376 | 376 | 1538 | 1538 | +0 | official_observed | 84/84 | ₹2125 | ₹2125 | yes |
| `22225` | `CSMT→KWV` | CC | 376 | 376 | 756 | 755 | +1 | official_observed | 42/42 | ₹1190 | ₹1190 | yes |
| `22225` | `CSMT→SUR` | EC | 455 | 455 | 1781 | 1781 | +0 | official_observed | 96/96 | ₹2380 | ₹2380 | yes |
| `22225` | `CSMT→SUR` | CC | 455 | 455 | 875 | 875 | +0 | official_observed | 48/48 | ₹1315 | ₹1315 | yes |
| `22225` | `PUNE→DD` | EC | 76 | 76 | 628 | 626 | +2 | official_observed | 39/39 | ₹1065 | ₹1065 | yes |
| `22225` | `PUNE→DD` | CC | 76 | 76 | 304 | 300 | +4 | official_observed | 20/20 | ₹650 | ₹650 | yes |
| `22225` | `PUNE→KWV` | EC | 185 | 185 | 924 | 923 | +1 | official_observed | 53/53 | ₹1375 | ₹1375 | yes |
| `22225` | `PUNE→KWV` | CC | 185 | 185 | 452 | 449 | +3 | official_observed | 27/27 | ₹805 | ₹805 | yes |
| `22225` | `PUNE→SUR` | EC | 263 | 263 | 1190 | 1190 | +0 | official_observed | 67/67 | ₹1655 | ₹1655 | yes |
| `22225` | `PUNE→SUR` | CC | 263 | 263 | 580 | 580 | +0 | official_observed | 34/34 | ₹940 | ₹940 | yes |
| `22225` | `DD→SUR` | EC | 188 | 188 | 943 | 941 | +2 | official_observed | 54/54 | ₹1395 | ₹1395 | yes |
| `22225` | `DD→SUR` | CC | 188 | 188 | 461 | 457 | +4 | official_observed | 28/28 | ₹815 | ₹815 | yes |
| `22225` | `KWV→SUR` | EC | 79 | 79 | 628 | 626 | +2 | official_observed | 39/39 | ₹1065 | ₹1065 | yes |
| `22225` | `KWV→SUR` | CC | 79 | 79 | 304 | 300 | +4 | official_observed | 20/20 | ₹650 | ₹650 | yes |
| `22226` | `SUR→CSMT` | EC | 455 | 455 | 1785 | 1781 | +4 | official_observed | 96/96 | ₹2205 | ₹2205 | yes |
| `22226` | `SUR→CSMT` | CC | 455 | 455 | 876 | 875 | +1 | official_observed | 48/48 | ₹1165 | ₹1165 | yes |
| `22226` | `SUR→PUNE` | EC | 263 | 263 | 1194 | 1190 | +4 | official_observed | 67/67 | ₹1585 | ₹1585 | yes |
| `22226` | `SUR→PUNE` | CC | 263 | 263 | 580 | 580 | +0 | official_observed | 34/34 | ₹855 | ₹855 | yes |

Rows not reproduced: **0**

## 2. Official base fare vs the Railway Board scan table, by slab

The CC 24 of 2025 scan table was re-read at 400 dpi: the transcription is faithful to the scan (e.g. 136-140 km VB shows CC 374 / EC 774). The official enquiry returns different bases in these slabs, so the enquiry value is used (`official_observed`).

| Train | Slab km | Class | Scan table | Official | Δ |
|---|---|---|---|---|---|
| `22225` | 76-80 | CC | 300 | 304 | +4 |
| `22225` | 76-80 | EC | 626 | 628 | +2 |
| `22225` | 136-140 | CC | 374 | 377 | +3 |
| `22225` | 136-140 | EC | 774 | 775 | +1 |
| `22225` | 181-185 | CC | 449 | 452 | +3 |
| `22225` | 181-185 | EC | 923 | 924 | +1 |
| `22225` | 186-190 | CC | 457 | 461 | +4 |
| `22225` | 186-190 | EC | 941 | 943 | +2 |
| `22225` | 191-195 | CC | 466 | 467 | +1 |
| `22225` | 191-195 | EC | 962 | 966 | +4 |
| `22225` | 261-265 | CC | 580 | 580 | +0 |
| `22225` | 261-265 | EC | 1190 | 1190 | +0 |
| `22225` | 266-270 | CC | 591 | 594 | +3 |
| `22225` | 266-270 | EC | 1206 | 1209 | +3 |
| `22225` | 371-380 | CC | 755 | 756 | +1 |
| `22225` | 371-380 | EC | 1538 | 1538 | +0 |
| `22225` | 451-460 | CC | 875 | 875 | +0 |
| `22225` | 451-460 | EC | 1781 | 1781 | +0 |
| `22226` | 261-265 | CC | 580 | 580 | +0 |
| `22226` | 261-265 | EC | 1190 | 1194 | +4 |
| `22226` | 451-460 | CC | 875 | 876 | +1 |
| `22226` | 451-460 | EC | 1781 | 1785 | +4 |

16 of 22 observed (train, class, slab) cells differ from the scan table.

## 3. Third-party pilot rows (not official; services not yet verified)

These totals come from vandebharatexpress.info (11 Nov 2026), whose no-catering figure is its with-catering total minus the catering line. Computed here with the same model (GST rule above).

| Train | OD | Class | Slab km | Computed | Third-party | Diff |
|---|---|---|---|---|---|---|
| `22301` | `HWH→NJP` | CC | 561-570 | ₹1207 | ₹1207 | +0 |
| `22301` | `HWH→NJP` | EC | 561-570 | ₹2412 | ₹2412 | +0 |
| `22436` | `NDLS→BSB` | CC | 771-780 | ₹1471 | ₹1472 | -1 |
| `22436` | `NDLS→BSB` | EC | 771-780 | ₹2966 | ₹2967 | -1 |
