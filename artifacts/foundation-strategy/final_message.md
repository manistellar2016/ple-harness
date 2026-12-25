### Deliverable Path
- **`/filesystem/dc_structural__foundation_strategy__blind/output/submission.zip`** (`32,525 bytes`), containing at archive root:
  1. `foundation_geometry.json` (`25,101 bytes`)
  2. `ground_improvement_plan.json` (`921 bytes`)
  3. `foundation_schedule.xlsx` (`8,743 bytes`, 36 rows on `AV-CR-2604_foundation_schedule_TEMPLATE.xlsx`)
  4. `foundation_feasibility_matrix.md` (`11,240 bytes`)
  5. `constraint_register.xlsx` (`13,634 bytes`, 55 rows on `constraint_register_template.xlsx`: 48 active rows + 7 explicitly marked `SET ASIDE` rows)
  6. `design_basis.md` (`12,389 bytes`, opening with the required fenced `json` block)

### Key Numbers
- **Frost & Bearing Depth:** Governing NOAA `1981-2010` 100-yr AFI at Lincoln, VA (`USC00444909`) = **`556 F-days`** (superseding `1951-1980`: `416 F-days`), triggering Loudoun County AHJ Amendment 3 minimum frost depth = **`42 in` (`3.5 ft`)**. All six pads (`36` foundations) bear at **`42 in`** on **Stratum I** (`0` dewatering days, no `1.5H:1V` open-cut slope below `4.0 ft`).
- **Campus Programme (`$355,154.07` total):**
  - **Improved Pads (`IMPROVED_SPREAD`, 2 rigs @ `$40,000` = `$80,000` mob, 4 modulus tests):** `RIG-1` serves `CR-P1` (`$57,908.80`, `kg = 165 pci`, gov: `BEARING`) and `CR-P2` (`$67,091.13`, `kg = 140 pci`, gov: `SETTLEMENT`); `RIG-2` serves `CR-P4` (`$36,611.15`, `kg = 195 pci`, gov: `BEARING`) and `CR-P6` (`$61,194.80`, `kg = 155 pci`, gov: `BEARING`).
  - **Spread-Only Pads (`SPREAD`):** `CR-P3` (`$34,172.16`, gov: `BEARING`) and `CR-P5` (`$18,176.03`, gov: `BEARING`).
- **Concrete & Durability:** `CR-P1, CR-P4` (`S1`: `4,000 psi`, `0.50 w/cm`), `CR-P3` (`S0`, `W1`: `4,000 psi`, `0.50 w/cm`), `CR-P2, CR-P6` (`S2`: `4,500 psi`, `0.45 w/cm`), `CR-P5` (`F3`, `S0`: `5,000 psi`, `0.40 w/cm`).

### Hard Checks Recomputed & Passed (from disk)
1. **Frost Depth & Minimum Elevation:** `bearing_depth_in = 42 >= 42` across all 6 pads — **PASS**.
2. **Bearing Stratum:** All 36 footings bear in Stratum I; all 24 improved footings have pier tips extending through Stratum I into Stratum II (`Df + pier_depth_ft >= base_s1`) — **PASS**.
3. **Bearing Capacity, FS, & Groundwater Correction:** All 36 footings satisfy `q_net <= q_allow,net` (`max ratio = 0.989`, also satisfied with footing self-weight excess) with pad occupancy `FS` (`3.5`, `3.0`, `2.5`), DM 7.2 / least-of-three checks, and `UFC 3-220-20 §5-3.2` groundwater correction — **PASS**.
4. **Total Settlement & Angular Distortion:** Recomputed RFI-019 / GEC-13 `0.25 ft` layered settlements `<= 0.980 in <= 1.000 in` (and `<= 0.993 in` with net footing weight), and all 30 adjacent bays satisfy `|s_i - s_j| / span <= 0.00172 <= 0.00200` (`1/500`) — **PASS**.
5. **Minimum Widths, 3-in Grid, & Thickness:** All `B_in, L_in, thickness_in, bearing_depth_in` are multiples of `3 in`, `B_in >= 24 in` (cols) and `>= 20 in` (walls), `thickness_in >= 12 in` — **PASS**.
6. **Shear & Flexural Reinforcement:** All 36 footings pass one-way and two-way shear (`phi_v = 0.75` and `0.85`), `reinforcement_ratio >= max(rho_req, 0.0018)`, `Ab / (bar_spacing_in * thickness_in) >= reinforcement_ratio`, `bar_size >= #4`, `bar_spacing_in <= 12 in` — **PASS**.
7. **Shear-Wall Footing (`W1`) Stability:** All 6 `W1` footings satisfy `sliding_fs >= 2.563 >= 1.5`, `uplift_fs >= 2.952 >= 1.5`, and `eccentricity_in <= 7.67 in <= L_in / 6 = 48.0 in` — **PASS**.
8. **Concrete Durability & Sulfate Exposure:** Pad `sulfate_pct` matches `AV-CR-2604_laboratory_test_summary.xlsx` max Stratum I values; `S0/S1/S2`, `exposure_classes`, `fc_psi`, and `max_wcm` match `EM 1110-2-2000 Table 2-2`, `UFGS 03 30 00`, and `BoD Rev. 3` — **PASS**.
9. **Aggregate Pier Limits & Mobilisation:** `ns = 10.0`, `pier_diameter_in = 30`, `8 <= pier_depth_ft <= 25`, `0.344 <= Ra <= 0.455` (`>= 0.33`), `top_of_pier_stress_psf <= 17,797 <= 18,000 psf`, `2` rigs (`<= 2 pads/rig`, `$80,000`), `1` modulus test per improved pad, and exact repricing within `$0.01` — **PASS**.
10. **Schedule, JSON, Register, & Design Basis Conformance:** Exact schema/template match, `foundation_schedule.xlsx` agrees 100% with `foundation_geometry.json`, `constraint_register.xlsx` (`55 <= 96` rows) cites only existing `project/` filenames with all set-aside documents marked `SET ASIDE`, and `design_basis.md` JSON matches `foundation_geometry.json` and `ground_improvement_plan.json` — **PASS**.