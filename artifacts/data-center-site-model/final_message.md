- **Deliverable**: `submission/model.ifc` (ISO-10303-21 STEP file, `IFC4`, `10,566` bytes, `172` entities, `METRE` / `SQUARE_METRE` / `CUBIC_METRE` SI units).

- **Key Numbers (recomputed directly from `submission/model.ifc` on disk)**:
  - **Program Buildings & Solids**:
    - `DH_P1` (`data_hall`, Phase 1): `4,644.0 m²` footprint (aspect `1.59 <= 2.5`), `2` storeys (`0 m`, `4.5 m`), `9.0 m` height, `9,288.0 m²` GFA (`>= 7,200 m²`).
    - `DH_P2` (`data_hall`, Phase 2, northern area): `4,664.0 m²` footprint (aspect `1.66 <= 2.5`), `2` storeys (`0 m`, `4.5 m`), `9.0 m` height, `9,328.0 m²` GFA (`>= 7,200 m²`).
    - `SUB` (`substation`, Phase 1): `1,120.0 m²` footprint (`>= 1,000 m²`), `8.0 m` height.
    - `GEN` (`generator_yard`, Phase 1): `624.0 m²` footprint (`>= 500 m²`), `2.5 m` height.
    - `CTP` (`cooling_plant`, Phase 1): `858.0 m²` footprint (`>= 800 m²`), `4.0 m` height.
    - `BRM` (`berm`, Phase 1): `947.0 m²` footprint (`>= 300 m²`), `7.0 m` height.
    - `RET` (`stormwater_retention`, Phase 1): `2,090.0 m²` footprint (`>= 100 m²`), extruded `[-0.3, 0.0] m` (`HeightM = 0.0`).
  - **Lot Coverage**: `7,246.0 m²` (Phase 1) and `11,910.0 m²` (full build-out) vs `13,529.6 m²` (`15.1%`) cap.
  - **Stormwater Retention**: `2,090.0 m²` vs `1,061.9 m²` required (Phase 1) and `1,628.5 m²` required (full build-out) at `11.8%` of impervious area.
  - **Networks & Design-to-Cost**:
    - Phase 1: `MV = 204.04 m`, `Road = 292.17 m` (`width_m = 6.0`), weighted cost `291.69` (`<= 314.0` cap).
    - Full build-out: `MV = 305.15 m`, `Road = 315.17 m`, weighted cost `399.70` (`<= 473.0` cap).
  - **Noise**: Phase 1 `36.91 dB(A)` at `R1`, `38.41 dB(A)` at `R2`; full build-out `37.33 dB(A)` at `R1`, `38.43 dB(A)` at `R2` (all `<= 42.35 dB(A)`).

- **Hard Checks Verified Passed on Disk**:
  1. STEP/IFC4 parse, single `IfcProject`, single `IfcSite`, SI length/area/volume units, valid `Body`/`SweptSolid` simple closed-polygon extrusions, non-duplicate `IfcBuildingStorey` elevations inside solid z-ranges starting at `0.`, complete `DCD_Layout` (matching `GrossFloorAreaM2` within 1%) and `DCD_Networks` property sets.
  2. Program minimum areas, data-hall aspect ratios (`<= 2.5`), GFA minimums (`>= 7,200 m²`), and floor-to-floor heights (`4.5 m` in `[3.2, 5.5] m`).
  3. Parcel bounds, non-overlapping footprints, `>= 18 m` lot-line setbacks (buildings), `<= 15.1%` lot coverage, and `<= 13.8 m` height cap (`RET` max Z = `0.0 m`).
  4. `>= 8 m` wetland buffers on `WET1` and `WET2` for all structures and roads (including road half-width).
  5. `>= 28 m` Class H-1 hazard separation between `GEN` and all occupied structures (`DH_P1`, `DH_P2`, `SUB`, `CTP`).
  6. Single south frontage entrance at `[180, 0]`, continuous drivable road network within `18 m` of all occupied/hazardous structures, and no segments `< 0.5 m`.
  7. Stormwater sizing (`>= 11.8%` of building + road impervious area) in both Phase 1 and Phase 2.
  8. Cumulative sound level (`<= 42.35 dB(A)`) and complete 3D visual screening of `GEN` (`1.7 m` eye height) from `R1` and `R2` in both Phase 1 and Phase 2.
  9. Continuous MV connectivity (`POI -> SUB -> DH_P1` and `SUB -> DH_P2`) within `5 m` of structures, matching `DCD_Networks.graph`, total length `>=` greatest straight-line distance served, zero crossing beneath different-phase buildings, and both Phase 1 (`<= 314`) and full build-out (`<= 473`) cost caps.