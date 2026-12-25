### Deliverable Paths
All five deliverables are packaged at the archive root (no enclosing folder) in:
- `/filesystem/final_batch4__structural_task6_seismic_diaphragm_shear__blind/output/submission.zip`
  - `design_record.json`
  - `diaphragm_plan.dxf`
  - `seismic_calculations.xlsx`
  - `constraint_register.xlsx`
  - `design_basis.md`

### Key Design Numbers
- **Seismic Basis (LRFD)**: Risk Category III (`I_e = 1.25`), Site Class D (`GEO-2026-071` B-204, `V_s,100 = 905 ft/s`), 2024 IBC / ASCE/SEI 7-22 (`S_DS = 0.44`, `S_D1 = 0.24`, `T_L = 6 s`, **SDC D**).
- **SFRS & Base Shear**: Bearing-wall **intermediate precast shear walls** (`R = 4`, `C_d = 4`, collector `Omega_0 = 2.0` per ASCE/SEI 7-22 Table 12.2-1 Footnote b / UFC 3-301-01 Table 3-1), `T_a = 0.2434 s`, `C_s = 0.1375`, `W = 2,270.50 kips` (Phase 1 base; `2,286.50 kips` Phase 2 future), `V = 312.19 kips` (`314.39 kips` future).
- **Diaphragm Forces**: `w_px(X) = 1,446.79 kips`, `F_px(X) = 198.93 kips`, `w_px(X) = 1,105.18 plf`; `w_px(Y) = 1,652.71 kips`, `F_px(Y) = 227.25 kips`, `w_px(Y) = 946.87 plf`; `k_a = 2.0`.
- **Deck Zones (`BDS-2026-DT` 1.5B 20 ga bare, `phi = 0.60`)**: `Z1:P5, Z2:P3, Z3:P3, Z4:P4, Z5:P4, Z6:P3, Z7:P2, Z8:P4, Z9:P4, Z10:P3, Z11:P3, Z12:P4` (`$68,724.16` over `39,200 sf` exact net roof area).
- **Chords, Collectors & Drag Struts**: `DR-S2 = C2` (`L6x4x1/2`, `63.29 k <= 106.77 k`), all other 19 lines `= C1` (`L4x4x3/8`, max `55.71 k <= 59.10 k` at `L_b = 6 ft`; `$24,612.00`).
- **Wall Lines, Parapet Cantilever & Anchorage**: Isolated panel piers (`JC0`, `$0`); base tie-downs `BA1` on `N` (`28.26 k <= 33.00 k`) and `BA2` on `S/W/E` (`<= 44.08 k <= 66.00 k`; `$61,360.00`); `wall_trib_height_ft = 17.1607 ft` (`parapet_transfer_plf = 316.07 plf`), `F_p = 755.07 plf`, `WA1` (`7.05 k`) at `8 ft` on `S/N` (`6.04 k`) and `6 ft` on `W/E` (`4.53 k`; `$11,520.00`) with `30 ft x 30 ft` subdiaphragms.
- **Peak Envelope Wall Forces (`S01`–`S12`)**: `S = 161.84 kips`, `N = 173.75 kips`, `W = 163.83 kips`, `E = 167.90 kips`.
- **Installed Cost**: **`$312,366.16`** vs. `$395,000.00` capital budget cap (`$82,633.84` under budget).

### Hard Checks Recomputed and Passed from Disk
1. **Template, Schema & DXF Checks**: Exact JSON keys/no nulls, exact Excel sheet names and headers, all 7 required DXF layers populated, 56 clean rows in `constraint_register.xlsx` with zero superseded/out-of-scope document citations.
2. **Seismic & Weight Basis**: `S_DS`, `S_D1`, `I_e`, `T_a`, `C_s`, `W`, `V`, `h_trib`, `F_px` bounds `[0.11, 0.22]` verified against `USGS_ASCE7-22_RiskCatIII_SiteClassD`, `M-601 Rev 3`, and `A-101 Rev 3`.
3. **Deck Zone Shear (`HC1`)**: All 12 zones pass `phi * S_n >= v_zone` (max UR `0.932` across `S01`–`S12` envelope).
4. **Amplified Lateral Deflection (`HC2`)**: Semi-rigid `C_d * delta / I_e` passes `<= 4.000 in` (`3.259 in` permanent, `3.916 in` erection `S12`).
5. **Wall Forces (`HC3`)**: All 12 cases x 4 walls verified against Stage A + Stage B envelope.
6. **Chords, Collectors & Drag Struts (`HC4`)**: All 20 lines pass AISC 360-22 Chapters D & E (`L_b = 6 ft`, `Omega_0 = 2.0` on collectors/drag struts/opening chords; max UR `0.943`).
7. **Base Tie-Down Uplift (`HC5`)**: All 79 erected panels pass `phi * T_n >= T_u` (`phi = 0.75`; max URs `S=0.598`, `N=0.856`, `W=0.668`, `E=0.598`).
8. **Out-of-Plane Wall Anchorage & Subdiaphragm (`HC6`)**: `F_p = 755.07 plf` passes `WA1` capacity at `8 ft`/`6 ft`, `L/d = 1.0 <= 2.5`, and `v_sub = 377.54 plf <= 663 plf`.
9. **In-Plane Concrete Shear (`HC7`)**: All piers and spandrels pass ACI 318-19 `phi * V_n >= V_u` (max UR `0.173`).
10. **P-Delta Stability (`HC8`)**: `theta = 0.00441 <= 0.10`.
11. **Foundation Bearing & Sliding (`HC9`)**: Passes `GEO-2026-071` (`B = 3.5 ft`, `q <= 6,000 psf`, sliding check).
12. **Erection Bracing (`HC10`)**: `20 ft` spacing, `12.0 kip` capacity (`ERC-07` / `29 CFR 1926.704` / `WM-2026-09`).
13. **Installed Cost vs. Budget (`HC11`)**: Exact `PROC-114 Rev 2` unit-rate takeoff equals `$312,366.16 <= $395,000.00`.