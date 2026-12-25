### Deliverable Path
- `/filesystem/final_batch4__mechanical_task5_pcw_flush_mop__blind/output/submission.zip` (`17,910 bytes`), containing:
  1. `flush_plan.csv` (`52` rows, `12,355` bytes)
  2. `chemistry_plan.csv` (`40` rows, `4,826` bytes)
  3. `acceptance_matrix.csv` (`248` rows, `22,632` bytes)
  4. `schedule.csv` (`54` rows, `3,530` bytes)
  5. `resources.json` (`14,467` bytes)
  6. `constraint_register.csv` (`58` rows, `9,351` bytes)
  7. `MOP.md` (`11,593` bytes)

### Key Numbers
- **Total Programme Cost (`resources.json` & independently recomputed):** **`$55,307.46`**
  - Skids: `$10,980.00` (`FS-600-A` 5 days, `FS-600-B` 4 days, `FS-1200-A` 9 days)
  - Crews: `$21,320.00` (`CREW-1` 19 shifts, `CREW-2` 7 shifts)
  - Water: `$5,249.73` (`690,255.7 gal` total drawn: `618,921.6 gal` metered, `71,334.1 gal` trucked)
  - Effluent Haul: `$11,063.73` (`65,855.6 gal` hauled; `539,891.2 gal` sewered vs `540,000 gal` cap)
  - Chemicals: `$6,694.00` (`CL-100`, `CL-210`, `PD-45`, `PS-330`, `TA-90` rounded up per dosing row)
- **Milestones (`CX-01`):** `TM-1 = 104.00 h <= 144 h`, `TM-2 = 342.61 h <= 528 h`, `TM-3 = 582.61 h <= 1,056 h`, `TM-4 = 605.06 h <= 1,128 h`.
- **Governing Constraint & Margin (`23 25 16` cl.1.6):** Authorised programme discharge volume (`margin = 0.000201` for `C1`–`C8`).

### Hard Checks Recomputed and Passed on Disk
- **Schema, Stage Tokens & Numeric Cells:** Exact 7 files in zip; valid stage tokens only; zero `TBD`/`TBA`/`NaN`/`Inf`/`XXX`/`<fill in>` placeholders across all numeric columns; closed `skid_id` vocabulary (`FS-600-A`, `FS-600-B`, `FS-1200-A`) on all pumped rows.
- **Hydrostatic Testing (`23 21 16` cl.3.3, `01 91 13` cl.1.3, `CX-02`):** `HYDRO` (`127.5 psig`, `2.0 h`) performed on `C3, C5, C6, C7`; `C1, C2, C4, C8` accepted on file (`TR-0412/0413/0415/0419`) and not retested.
- **Hydraulics, Equipment $\Delta P$ & Pump Curves (`23 25 16` cl.3.2–3.3, `M-601`, `M-602`, `VD-01..05`):** Independently recomputed $V_f$, $V_s$, every-leg velocity (`>= 4.0 ft/s` on `C2–C6`, `>= 3.28 ft/s` on `C1, C7, C8`), Colebrook-White friction losses at `68 degF` (`nu = 1.08e-5 ft2/s`), equipment $\Delta P \le \Delta P_{\max}$, and $H_{\text{req}} \le H_{\text{avail}}$ on every pumped stage including `FINAL_FILL`.
- **Temporary Power & Laydown (`SW-04`, `E-701`, `C-101`):** `30 kW` (`FS-600`) / `75 kW` (`FS-1200`) within tie-in limits on all 8 circuits (`ROOF` `45 kW` served by `FS-600-B`).
- **Chemistry, Rinse Endpoint & Cascades (`23 25 16` cl.3.4–3.6, `UFC 3-230-13`, `VD-06`):** `CL-210` on `C6` (6061-T6 Al) and `C8` (galvanized), `CL-100` on `C1–C5, C7`, `PD-45` (`4 ppm`), `PS-330` (`40 -> 80 ppm SiO2`, `10-day` hold) + `TA-90` (`10 ppm TTA` on `C4–C7`), per-row `ceil` packaging matching `resources.json`, rinse $C_n \le 451\ \mu\text{S/cm}$ (`n_r = 7` or `9`), and 5 valid 1-to-1 cascades (`V_f,donor >= V_f,recv`, donor finishes before receiver starts).
- **Water, Effluent & Mass Balance (`23 25 16` cl.3.7 & cl.3.9, `SW-01`, `SW-03 RevB`, `SI-04`, `RFI-031`):** Daily water draw within metered + `30k` trucked limits (including Days 2–3 `31k` and Day 6 `0` metered outage); `C4–C8` `CHEM_CLEAN` hauled; sewer `DRAIN_RINSE` copper/zinc composite concentrations within `SW-03 RevB` (`Cu <= 1.0 mg/L`, `Zn <= 2.0 mg/L`); daily sewer `<= 95,000 gal/day`; total sewer `539,891.2 <= 540,000 gal`; global balance `water_drawn (690,255.7) == effluent (605,746.8) + sum(Vs) (84,508.8)`.
- **Schedule, Cost, Register & MOP (`SI-05`, `01 91 13` cl.1.7, `23 25 16` cl.1.5–1.6, cl.3.10, `29 CFR 1910.1200`):** Zero predecessor violations or resource overlaps; `FS-1200-A` unused before `h=48`; `TM-1..TM-4` satisfied; `acceptance_matrix.csv` carries all mandatory gates; `constraint_register.csv` has zero superseded/cancelled/non-adopted citations; `MOP.md` contains all 8 `GOVERNING CONSTRAINT` lines and the `29 CFR 1910.1200` HazCom plan.