### Deliverable Path

- **`output/DSR_Ph3_Memo_to_Callaway_10312026.docx`** — Single memorandum to Garrett Nokes (VP Land Development, Callaway Land Partners, LLC), prepared for Max Braddock's signature and dated **October 31, 2026** (`10/31/2026`).

---

### Key Numbers (Verified Directly from Files on Disk)

- **Commitment Decision:** **Cannot commit** to returning the landscape revision and Phase 3 resubmittal package to Dale Yeoman, PE (Clark County Public Works) by **11/30/2026**.
- **Street Tree Revision (`Comment L-4` vs. `Sheet L-4`):**
  - Garrett Nokes' `10/22/2026` email conflates **CC-PW Comment L-4** with **Sheet L-4** (*Entry Monument Treatment*, which contains only **6** `PIE` accent trees and zero street frontage trees); street trees reside on **Sheet L-2** and **Sheet L-1**.
  - **Title 30 sec. `30.64.030(k)` & Comment L-4 Requirement:** `4,160 lf ÷ 20 lf/tree = 208` street trees required vs. `58` currently shown (**+150 street trees**, a 3.6× increase: Windmill Ln. `2,560 lf` = `128` vs. `34` [`+94`]; Interior Collector `1,180 lf` = `59` vs. `16` [`+43`]; Rainbow Blvd. `420 lf` = `21` vs. `8` [`+13`]), plus a **CP-PW-GM-2025-04** **30% 15-year Shade Coverage Exhibit** (or formal **sec. `30.64.050` Alternative Standards** approval where utilities/sight triangles prevent full tree placement).
- **Irrigation Demand & Engineer's Estimate Impact:**
  - Baseline (`74` total trees = `58` street + `6` `PIE` + `10` `ULP`; `18,400 sf` turf; `22,200 sf` drip): **`3.28 ac-ft/yr`** (`2.32` turf + `0.51` drip + `0.45` trees).
  - Adding `150` street trees (`224` total trees = `448,000 gal/yr` = `1.37 ac-ft/yr`, `+0.92 ac-ft/yr`) raises total demand to **`4.20 ac-ft/yr`** if `18,400 sf` passive turf is retained (which still fails Comment L-2), or lowers net demand below baseline to **`2.74 ac-ft/yr`** (`4,200 sf` playground-qualified turf + `36,400 sf` drip) or **`2.30 ac-ft/yr`** (`0 sf` turf + `40,600 sf` drip) when Parcel A turf is resolved.
  - `DSR_Ph3_Engineers_Estimate.xlsx` (`10/10/2026`, **`$5,357,000`** bond basis; `$389,340` Section 6 Landscape & Irrigation) currently carries **`64` 24" box trees** (`Item 7.09` @ `$485/ea = $31,040`) and **`750` drip emitters** (`Item 7.42` @ `$12.50/ea = $9,375`). Adding `150` street trees adds **`$72,750`** in tree supply/install alone before Detail 6 root barriers, emitters, laterals, and valve resizing.
- **Resubmittal Tracker (`10/31/2026`) & Schedule Math:**
  - **Budget:** `B-02`–`B-09` subtotal = **`$116,950`** (including Ocotillo `B-04` = **`$14,300`** and County fees `B-08` = **`$12,000`**) + `B-10` 10% rounded contingency (**`$11,700`**) = **`$128,650`** total resubmittal-phase budget.
  - **Review & Statutory Clock:** `11/30/2026` + CC-PW's **20 business days** = **`12/28/2026`** (**`12/29/2026`** with Christmas Day) — after Callaway's **`12/18/2026`** recordation target and after the **`12/23/2026`** statutory **NRS 278.360** two-year successive-map presentation deadline (running from the **`12/23/2024`** recordation of `NFM-24-0118`, Book 175, Page 60).

---

### Hard Checks Passed on Disk

- **Deliverable Integrity Check:** Verified `output/` contains solely `output/DSR_Ph3_Memo_to_Callaway_10312026.docx`, readable by `python-docx` and LibreOffice (5 pages, all tables and signature block intact).
- **Frontage & Tree Count Check:** Recomputed `2,560 + 1,180 + 420 = 4,160 lf`, `4,160 / 20 = 208` required trees, and `208 - 58 = +150` added trees (`+94 / +43 / +13`) against `CC-PW_1stReview_Comments_10092026.pdf` and `DSR_Ph3_Turf_Planting_Tabulation.xlsx` — **passed**.
- **Water Budget & Irrigation Check:** Recomputed `3.28`, `4.20`, `2.74`, and `2.30 ac-ft/yr` scenarios against `DSR_Irrigation_Demand_Worksheet.xlsx` and `DSR_Ph3_Water_Budget.xlsx` — **passed**.
- **Tracker Budget & Bond Basis Check:** Recomputed `B-02`–`B-09` (`$116,950`), `B-10` (`$11,700`), total (`$128,650`), Ocotillo (`$14,300`), bond basis (`$5,357,000`), and `150 × $485 = $72,750` directly from `DSR_Ph3_Resubmittal_Tracker.xlsx` and `DSR_Ph3_Engineers_Estimate.xlsx` — **passed**.
- **Regulatory & Schedule Gate Check:** Verified `11/30/2026 + 20 business days = 12/28/2026` (`12/29/2026` w/ holiday), `12/23/2024 + 2 yr = 12/23/2026` (`NRS 278.360`, extension only post-expiration), `SNWA WRC-2024-07` lot-based exemption & playground rule (`18,400 sf` nonfunctional turf vs. `12/31/2026` deadline), Enterprise TAB cutoffs (`11/18` passed `10/28`; `12/16` cutoff `11/25`), CCWRD expiration (`09/30/2026`), Title Report `SBT-2026-04188` (`01/01/2027` 6-month limit / 30-day Amended Map limit), 20-ft north Dry Utility Easement (`Bk 175 Pg 60`), CCFD `FPB-2023-0417` (`F-1`/`F-2`), and active Phase 3 NDEP coverage (`NDEP-NVR-2022-1188` post-`NDEP-NOT-2025-0442`) — **passed**.