### Deliverable Paths Verified on Disk
- `output/solution.py` (48,712 bytes) — self-contained headless IFC4 generator (`ifcopenshell==0.8.4.post1` + `numpy`, `16.35 s` runtime, zero `input/` or `.png` references).
- `output/model.ifc` (438,795 bytes) — generated IFC4 coordination model.
- `output/reconciliation.json` (4,354 bytes) — drawing-note reconciliation log and achieved design-quality metrics.

### Key Recomputed Numbers (from `output/model.ifc` via `ifcopenshell.geom`)
- **Background Fit-Out:** `94` racks (`IfcFurniture`/`USERDEFINED`/`"Rack"` with footprint-center facing rotations), `16` CRAHs (`12` in-row + `4` perimeter), `4` PDUs, `8` structural columns (`500 × 500 mm`, full height `-600..3050 mm`), `CAC-AC` containment (`4` notched roof panels at `Z=2000..2055.5 mm` + `4` end doors), `104` sprinklers (`94` ceiling at `Z=2796 mm` + `10` containment at `Z=1900 mm`).
- **Service Lengths (100% overhead inside `2600..3050 mm` plenum, `0.0 mm` underfloor):**
  - `CT-1` (`683 × 127 mm`): `45,140.0 mm` (`5` segments, Tier 2 `Z_center=2893.5 mm`)
  - `BW-1` (`125 × 147 mm`): `50,830.0 mm` (`5` segments, Tier 2 `Z_center=2903.5 mm`)
  - `CHW-1` (`165.1 mm` insulated OD incl. `25.4 mm` insulation): `69,872.0 mm` (`9` segments, Tier 1 `Z_center=2708.55 mm`)
- **Diagnostics:** `44` `BuswaySupportHanger` elements (`1210.5 mm` max unsupported span `<= 1500 mm`), `16` `Drop`/`Tap`/`Termination` proxies.

### Hard Checks Passed
1. **IFC4 Schema & Modelling Contract:** Passed `ifcopenshell.validate.validate(..., express_rules=True)` with `0` errors/warnings; `MILLIMETRES` project length unit; metre placement translations; strictly 2D profile points; non-zero `ExtrudedDirection` Z; `IfcProject -> IfcSite -> IfcBuilding -> IfcBuildingStorey` hierarchy; exact element classes and `Pset_DCM_*` property sets.
2. **Zero Hard Clashes:** `ifcopenshell.geom.tree.clash_collision_many(..., allow_touching=False)` reported `0` clashes across all MEP, hangers, drops, sprinklers, columns, equipment, slabs, and walls (only `16` connected intra-service tee/elbow joints).
3. **Connectivity & Coverage:** Each service forms `1` connected network reaching the West wall entry (`X=0, Y~12500`); row coverage within `2500 mm` is `100.0%` on Rows A–D for `CT-1` and `BW-1`, and `100.0%` (A), `98.8%` (B), `100.0%` (C), `98.5%` (D) for `CHW-1` (`>= 80%`); all `16` CRAHs are within `1517.9 mm` (`<= 2500 mm`) of `CHW-1`.
4. **Code Compliance:** Minimum headroom `2626.1 mm` on segments (`2606.0 mm` at termination tips, `>= 2600 mm`); `CT-1`/`BW-1` minimum separation `316.0 mm` (`>= 300 mm`); `0` `CHW-1` piping inside the `1800 mm` dedicated electrical space above any PDU (`267.45 mm` min horizontal clearance); ceiling sprinkler minimum horizontal clearance `517.50 mm` (`460 mm` keep-clear and NFPA 13 `450 mm` / `3x` obstruction rules satisfied); `10` containment heads under `CAC-AC`; max combined corridor envelope `1164 mm <= 1200 mm`.