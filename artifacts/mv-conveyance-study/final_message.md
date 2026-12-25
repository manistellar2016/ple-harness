The final deliverables on disk were reopened and independently verified against all hard constraints.

### Deliverable Paths
- `/filesystem/final_batch4__electrical_task12_conveyance_study__blind/output/submission.zip` (archive root contains):
  - `conveyance_study.xlsx`
  - `conveyance_study_report.md`
- Standalone copies in `/filesystem/final_batch4__electrical_task12_conveyance_study__blind/output/conveyance_study.xlsx` and `/filesystem/final_batch4__electrical_task12_conveyance_study__blind/output/conveyance_study_report.md`.

### Key Numbers
- **Total Recommended Direct Cost (7 Items):** `$1,108,882.11` (`3,651.20` labor MH)
- **Total Recommended Project Cost (7 Items, incl. JOOH, HOOH, Profit, Bond, Escalation, Contingency, SIOH):** `$1,569,013.27`
- **Recommended Designs by Item:**
  - `C01`: `CEDB`, `2` sets `500 kcmil`, `640 A` design / `360.4 A` per set (`720.8 A` total), `829.74 ft`, `$261,737.33` (`$315.45/LF`)
  - `C02`: `CEDB`, `2` sets `500 kcmil`, `560 A` design / `302.7 A` per set (`605.4 A` total), `1,102.94 ft`, `$323,616.39` (`$293.41/LF`)
  - `C03`: `CEDB`, `1` set `350 kcmil`, `400 A` design / `410.1 A` per set, `429.35 ft`, `$64,175.72` (`$149.47/LF`)
  - `C04`: `CEDB`, `1` set `250 kcmil`, `60 A` design / `291.6 A` per set, `1,249.41 ft`, `$249,140.14` (`$199.41/LF`)
  - `C05`: `RMC`, `2` sets `250 kcmil`, `200 A` design / `160.0 A` per set (`320.0 A` total), `400.00 ft`, `$218,604.63` (`$546.51/LF`)
  - `C06`: `CEDB`, `1` set `250 kcmil`, `40 A` design / `272.2 A` per set, `1,703.95 ft`, `$314,390.85` (`$184.51/LF`)
  - `C07`: `CEDB`, `1` set `250 kcmil`, `120 A` design / `291.6 A` per set, `783.82 ft`, `$137,348.21` (`$175.23/LF`)
- **Markups Applied:** `JOOH = 9.5%`, `HOOH = 4.5%`, `Profit = 7.949418%`, `Bond = 1.293307%`, `Escalation = 1.0193875`, `Contingency = 5.0%`, `SIOH = 5.7%`, `ACF = 1`, `CA20260022 Mod 5`.

### Hard Checks Passed (Recomputed Directly from `submission.zip`)
1. **Archive & Schema Integrity:** `submission.zip` contains `conveyance_study.xlsx` and `conveyance_study_report.md` at the root; all 11 sheets and Row 1 headers match `templates/conveyance_study_TEMPLATE.xlsx` (`7` items, `33` segments, `14` structure entries, `21` pulls, `34` alternatives, `1,349` takeoff lines, `9` labor rates, `10` equipment rates, `9` markups, `22` register rows, `8` findings).
2. **Live Formulas & Roll-Up Arithmetic:** Live formulas verified on `LaborRates` (`loaded_rate_usd`), `Alternatives` (`labor_mh` through `cost_per_lf_usd` referencing `Takeoff` and `Markups`), and `Items` (`total_project_cost_usd`, `cost_per_lf_usd`); independent bottom-up recalculation from `Takeoff` and `Markups` reconciles to `$1,569,013.28` (`$0.01` rounding across 7 items).
3. **Admissibility & Ampacity:** Exactly one admissible recommended alternative per item (`CEDB` for `C01`–`C04`, `C06`, `C07`; `RMC` for `C05`), and `sets * ampacity_per_set_a >= design_current_a` at the governing thermal/depth/conduit condition for every item.
4. **Site Geometry & Clearances:** Consecutive segment continuity and route lengths match `Items` (`< 0.1 ft`); zero retained tree `TPZ` encroachments (`TS-24-0117`, including `T-208`); all SUE utilities (`W-12` at `56 in`, `SS-8`, `G-4`, `SD-30`, `T-2`) maintain `>= 5 ft` horizontal and `>= 12 in` vertical clearance; all manholes maintain `>= 50 ft` from pavement, `>= 200 ft` from fueling point `FP-1`, and clear of `TPZ`; `C04`/`C07` clear `RR-SPUR-2` by `>= 12 ft` from outer rail; SS-1 Bus A (`C01`, `C03`) and Bus B (`C02`, `C06`) maintain `>= 20 ft` separation (`120.0 ft` actual).
5. **Pulling & Conduit Limits:** All 21 cable pulls satisfy `length_ft <= 600.0 ft`, `max_sidewall_lb_per_ft <= 600.0 lb/ft` (`SUB-33 71 02-07`), jam ratio outside `[2.8, 3.2]`, and conduit fill `<= 40%` (`<= 30%` for HDD).