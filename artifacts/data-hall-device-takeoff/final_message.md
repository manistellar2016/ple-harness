All deliverables on disk were opened and verified directly against the source drawings, addenda, specifications, device catalogue, price list, OPR, and criteria manual (`output/submission.zip` and the extracted files in `/filesystem/final_batch4__electrical_task17_ec_0205_d100__blind/output/`).

### Deliverable Paths
- **`/filesystem/final_batch4__electrical_task17_ec_0205_d100__blind/output/submission.zip`** containing:
  - `takeoff.csv` (17 rows)
  - `locations.csv` (99 rows)
  - `bom.csv` (84 rows: 66 attribution rows + 18 purchase rows)
  - `register.csv` (23 rows: `E-01` through `E-22`, including `E-04b`)
  - `basis.md`

### Key Numbers
- **Total Scheduled Devices:** **176** across **14** active legend marks (`R1=34`, `R2=8`, `R3=7`, `R4=5`, `R5=8`, `R7=7`, `J1=26`, `P1=6`, `F1=2`, `F2=4`, `F3=7`, `F4=6`, `F5=25`, `D1=31`; `R6=0`, `R8=0`, `F6=0`), reflecting `ADD-02` Item 02-1 (`-3 R1`, `+2 R2` in `E-201` bay `A1`), `E-231..E-233` General Note 2 (`F5` counted solely from `E-211`), and all keyed-note censuses (`+4 R5`, `+5 R7`, `+2 F1`, `+4 F3`, `+4 D1`).
- **Unresolved Non-Legend Symbols:** **1** (`E-231`, Viewport `VP 2`, Grid Bay `A1`, sheet coords `cx=1949, cy=1398`), carried at quantity `0`.
- **Basket Total (attribution rows):** **`$13,849.79`**
- **Purchase Total (with >=5% spare stock and whole-carton rounding):** **`$16,383.87`**

### Hard Checks Recomputed & Passed
- **Zip & Schema Integrity:** All 5 required files present at archive root with exact column headers (`E-01`..`E-22`).
- **Cross-File Count Consistency (`E-01`, `E-02`, `E-03`, `E-09`, `E-10`):** `takeoff.csv` per-mark quantities match `locations.csv` sums (`176` total), `0`-qty legend marks (`R6`, `R8`, `F6`) omitted from `locations.csv`/`bom.csv`, and all `26` active `(type_mark, condition)` pairs in `locations.csv` match `bom.csv` attribution rows identically.
- **Specification & Catalogue Compliance (`E-11`..`E-17`):** Independently verified every assembly against parsed `device_catalogue_2026.md` `LISTED FOR` tokens and spec rules (`RATED-2HR` firestop pads = `22`, `IG` isolated-ground conductors = `5`, `DAMP` wet-listed GFCI receptacles = `18`, `DRY-MASONRY` masonry boxes without plaster rings, `DRY-STUD`/`RATED-2HR` boxes with raised plaster rings, `J1` 4" square boxes with blank covers, `P1` 12" pull boxes, `R7` 2-gang floor boxes + 2 duplex devices, `F4`/`F5` detectors on 4" boxes, `D1` installation-only).
- **Pricing, Spare Stock & Cartons (`E-18`..`E-21`):** Independently verified against parsed `price_list_2026Q2.md` that every attribution and purchase row uses the exact line-specific quantity-band unit price for total required quantity, every extended price equals `quantity * unit_price`, and every `(PURCHASE)`/`(STOCK)` row satisfies `buy_qty >= ceil(1.05 * required_qty)` and `buy_qty % carton_qty == 0`.