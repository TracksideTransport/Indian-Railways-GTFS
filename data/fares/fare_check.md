# Computed vs official fares

Official = Indian Railways fare enquiry, observed manually by the project owner on 28 Nov 2026 (journey date 29 Nov 2026, GN quota; `data/fares/official_observed.csv`).
Computed = `scripts/compute_fares.py` (model in its docstring): `S` = table base + reservation + superfast; GST = ceil(5% of S); total = next multiple of Rs5 at or above S + GST + catering; the enquiry "base" line is the balancing item.

## 1. Official rows reproduced (base line, GST, total)

| Train | OD | Class | km | Table base | Enquiry base line | Rounding adj. | GST | Catering | Total official | Total computed | Match |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `22225` | `KYN→PUNE` | EC | 139 | 774 | 775 | +1 | 46 | 124 | ₹1080 | ₹1080 | yes |
| `22225` | `KYN→PUNE` | CC | 139 | 374 | 377 | +3 | 23 | 85 | ₹570 | ₹570 | yes |
| `22225` | `CSMT→PUNE` | CC | 192 | 466 | 467 | +1 | 28 | 85 | ₹665 | ₹665 | yes |
| `22225` | `CSMT→PUNE` | EC | 192 | 962 | 966 | +4 | 55 | 124 | ₹1280 | ₹1280 | yes |
| `22225` | `CSMT→DD` | CC | 267 | 591 | 594 | +3 | 34 | 307 | ₹1020 | ₹1020 | yes |
| `22225` | `CSMT→DD` | EC | 267 | 1206 | 1209 | +3 | 68 | 368 | ₹1780 | ₹1780 | yes |
| `22225` | `CSMT→KWV` | EC | 376 | 1538 | 1538 | +0 | 84 | 368 | ₹2125 | ₹2125 | yes |
| `22225` | `CSMT→KWV` | CC | 376 | 755 | 756 | +1 | 42 | 307 | ₹1190 | ₹1190 | yes |
| `22225` | `CSMT→SUR` | EC | 455 | 1781 | 1781 | +0 | 96 | 368 | ₹2380 | ₹2380 | yes |
| `22225` | `CSMT→SUR` | CC | 455 | 875 | 875 | +0 | 48 | 307 | ₹1315 | ₹1315 | yes |
| `22225` | `PUNE→DD` | EC | 76 | 626 | 628 | +2 | 39 | 263 | ₹1065 | ₹1065 | yes |
| `22225` | `PUNE→DD` | CC | 76 | 300 | 304 | +4 | 20 | 241 | ₹650 | ₹650 | yes |
| `22225` | `PUNE→KWV` | EC | 185 | 923 | 924 | +1 | 53 | 263 | ₹1375 | ₹1375 | yes |
| `22225` | `PUNE→KWV` | CC | 185 | 449 | 452 | +3 | 27 | 241 | ₹805 | ₹805 | yes |
| `22225` | `PUNE→SUR` | EC | 263 | 1190 | 1190 | +0 | 67 | 263 | ₹1655 | ₹1655 | yes |
| `22225` | `PUNE→SUR` | CC | 263 | 580 | 580 | +0 | 34 | 241 | ₹940 | ₹940 | yes |
| `22225` | `DD→SUR` | EC | 188 | 941 | 943 | +2 | 54 | 263 | ₹1395 | ₹1395 | yes |
| `22225` | `DD→SUR` | CC | 188 | 457 | 461 | +4 | 28 | 241 | ₹815 | ₹815 | yes |
| `22225` | `KWV→SUR` | EC | 79 | 626 | 628 | +2 | 39 | 263 | ₹1065 | ₹1065 | yes |
| `22225` | `KWV→SUR` | CC | 79 | 300 | 304 | +4 | 20 | 241 | ₹650 | ₹650 | yes |
| `22226` | `SUR→CSMT` | EC | 455 | 1781 | 1785 | +4 | 96 | 189 | ₹2205 | ₹2205 | yes |
| `22226` | `SUR→CSMT` | CC | 455 | 875 | 876 | +1 | 48 | 156 | ₹1165 | ₹1165 | yes |
| `22226` | `SUR→PUNE` | EC | 263 | 1190 | 1194 | +4 | 67 | 189 | ₹1585 | ₹1585 | yes |
| `22226` | `SUR→PUNE` | CC | 263 | 580 | 580 | +0 | 34 | 156 | ₹855 | ₹855 | yes |
| `22223` | `CSMT→NK` | CC | 188 | 457 | 461 | +4 | 28 | 156 | ₹730 | ₹730 | yes |
| `22223` | `CSMT→NK` | EC | 188 | 941 | 942 | +1 | 54 | 189 | ₹1320 | ₹1320 | yes |
| `22223` | `CSMT→MMR` | CC | 261 | 580 | 580 | +0 | 34 | 156 | ₹855 | ₹855 | yes |
| `22223` | `CSMT→MMR` | EC | 261 | 1190 | 1194 | +4 | 67 | 189 | ₹1585 | ₹1585 | yes |
| `22223` | `CSMT→SNSI` | CC | 343 | 708 | 709 | +1 | 40 | 156 | ₹990 | ₹990 | yes |
| `22223` | `CSMT→SNSI` | EC | 343 | 1448 | 1451 | +3 | 80 | 189 | ₹1855 | ₹1855 | yes |
| `22223` | `NK→MMR` | CC | 74 | 300 | 301 | +1 | 20 | 34 | ₹440 | ₹440 | yes |
| `22223` | `NK→MMR` | EC | 74 | 623 | 623 | +0 | 38 | 34 | ₹830 | ₹830 | yes |
| `22223` | `MMR→SNSI` | CC | 83 | 301 | 304 | +3 | 20 | 141 | ₹550 | ₹550 | yes |
| `22223` | `MMR→SNSI` | EC | 83 | 627 | 627 | +0 | 39 | 174 | ₹975 | ₹975 | yes |
| `22224` | `SNSI→MMR` | CC | 83 | 301 | 305 | +4 | 20 | 85 | ₹495 | ₹495 | yes |
| `22224` | `SNSI→MMR` | EC | 83 | 627 | 627 | +0 | 39 | 124 | ₹925 | ₹925 | yes |
| `22224` | `SNSI→NK` | CC | 156 | 406 | 410 | +4 | 25 | 85 | ₹605 | ₹605 | yes |
| `22224` | `SNSI→NK` | EC | 156 | 838 | 842 | +4 | 49 | 124 | ₹1150 | ₹1150 | yes |
| `22224` | `SNSI→CSMT` | CC | 343 | 708 | 708 | +0 | 40 | 307 | ₹1140 | ₹1140 | yes |
| `22224` | `SNSI→CSMT` | EC | 343 | 1448 | 1452 | +4 | 80 | 368 | ₹2035 | ₹2035 | yes |

Rows not reproduced: **0** of 40

Rounding adjustment (enquiry base line minus table base) histogram: +0: 11, +1: 8, +2: 3, +3: 6, +4: 12. It is always between 0 and 4, as expected for rounding a total up to a multiple of Rs5.

## 2. Third-party pilot rows (not official; services not yet verified)

vandebharatexpress.info (11 Nov 2026) records IRCTC with-catering totals and a catering line; its no-catering figure is the with-catering total minus that line (it is the pre-rounding amount: base line + reservation + superfast + GST on a ticket that includes catering). The computed opted-out total below also rounds up to a multiple of Rs5 (an assumption, never observed), so it is up to Rs4 above the third-party figure; the third-party figure equals S + GST (before rounding) in 3 of the 4 rows.

| Train | OD | Class | Slab km | Computed no-catering | Third-party no-catering (derived) | Diff |
|---|---|---|---|---|---|---|
| `22301` | `HWH→NJP` | CC | 561-570 | ₹1210 | ₹1207 | +3 |
| `22301` | `HWH→NJP` | EC | 561-570 | ₹2415 | ₹2412 | +3 |
| `22436` | `NDLS→BSB` | CC | 771-780 | ₹1475 | ₹1472 | +3 |
| `22436` | `NDLS→BSB` | EC | 771-780 | ₹2970 | ₹2967 | +3 |
