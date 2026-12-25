### Deliverable Path
- `/filesystem/dc_structural__eor_revision__blind/output/submission.zip` (23,457 bytes; 47,035 bytes uncompressed; containing the exact 7 top-level files):
  - `disposition_register.csv` (34 comment rows: 16 BP-2, 18 BP-3)
  - `sheet_index.csv` (56 index rows: 31 BP-2, 25 BP-3)
  - `revision_log.csv` (33 issued-sheet rows: 16 BP-2, 17 BP-3)
  - `issue_plan.csv` (33 bundle-sheet rows: 3 BP-2 bundles, 2 BP-3 bundles)
  - `continuation_sheet.md` (BP-2 Amendment `0003` Continuation Sheet + Document `00 01 15` List of Drawings; BP-3 pre-advertisement reissue statement)
  - `constraint_register.xlsx` (`CONSTRAINT REGISTER` sheet, 49 requirement rows)
  - `design_basis.md` (single fenced `json` block + required narrative)

### Key Numbers
- **BP-2 (`AMENDMENT`, `change_number = "0003"`, `overflow_option = 2`)**:
  - 14 replaced + 2 added (`S-202`, `M-503`) = 16 issued sheets (119.50 MB across 3 bundles: 35.20 MB, 38.30 MB, 46.00 MB)
  - Dispositions: 6 `VOID` (incl. `EOR-2-033` `CLOSED_ELEVATED`), 9 `CONCUR` / `INCORPORATED`, 1 `NON_CONCUR` (`EOR-2-011`)
  - Schedule: `production_days = 14`, `backcheck_window_days = 15` (before `2026-09-28`), `delay_days = 1`
  - Ledger: `bundles_usd = $14,400`, `sheets_usd = $19,719.67`, `added_sheets_usd = $12,800`, `revision_marks_usd = $3,360`, `overflow_option_usd = $1,760`, `non_concurrence_usd = $2,400`, `delay_usd = $2,740`, **`total_usd = $57,179.67`**
  - Reissued title block defects: `E-501` (`SEAL_DISCIPLINE_MISMATCH`), `S-301` (`CHK_EQUALS_DRW`)
- **BP-3 (`PRE_ADVERTISEMENT_REISSUE`, `change_number = ""`, `overflow_option = "NONE"`)**:
  - 15 replaced + 2 added (`A-402`, `M-502`) = 17 issued sheets (91.20 MB across 2 bundles: 48.70 MB, 42.50 MB)
  - Dispositions: 6 `VOID` (incl. `EOR-3-036` `CLOSED_ELEVATED`), 11 `CONCUR` / `INCORPORATED`, 1 `NON_CONCUR` (`EOR-3-030`)
  - Schedule: `production_days = 12`, `backcheck_window_days = 30` (before `2026-11-09`), `delay_days = 0`
  - Ledger: `bundles_usd = $9,600`, `sheets_usd = $21,253.20`, `added_sheets_usd = $12,800`, `revision_marks_usd = $0`, `overflow_option_usd = $0`, `non_concurrence_usd = $2,400`, `delay_usd = $0`, **`total_usd = $46,053.20`**
  - Reissued title block defects: `A-501` (`CHK_EQUALS_DES`), `M-101` (`SEAL_DISCIPLINE_MISMATCH`)
- **Combined total cost**: **`$103,232.87`**

### Hard Checks Verified Directly on Disk
- **Archive & Schema Integrity**: Exact 7 top-level files, size limits (`<= 25 MB`, `<= 100 MB` uncompressed, `<= 200` files), exact column headers against all 4 `templates/*.schema.json` files and `constraint_register_template.xlsx`, and single valid JSON block in `design_basis.md`.
- **Comment Dispositions & Word Thresholds**: 1-to-1 match with all 34 XML comments; all 12 `VOID` markups match between `disposition_register.csv` and `design_basis.md` with `>= 4`-word grounds; both `NON_CONCUR` items verified as preferential (`basis_for_concern`) with `>= 6`-word resolutions.
- **Packaging & Filename Rules**: All 5 bundles strictly `<= 50.0 MB` (max `48.70 MB`) and `<= 50` sheets (max `10`), zero discipline splits across bundles, filenames conform to `FC 1-300-09N` `12-3.5.5` / `12-3.5.6`.
- **Title Blocks, Layers & Ledger**: Reissued sheet title-block defects and `G-ANNO-REVC`/`G-ANNO-REVS` OCGs verified directly against `bp2_current/*.pdf` and `bp3_current/*.pdf`; all 16 ledger lines recomputed within `max(0.5%, $1)` from `production_rate_schedule.xlsx` and PDF markup extents.
- **Licensing, Citations & Register Precision**: 0 verbatim `>= 16`-word runs across all deliverables against all shipped standards/contract XMLs; every authority-cited clause verified to exist in its named shipped document; `49` rows (`<= 400`) in `constraint_register.xlsx` with 0 superseded/cancelled/other-agency/rejected documents.