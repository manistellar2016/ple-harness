#!/usr/bin/env python3
"""
Coordinated IFC4 BIM Generator for Data Hall hall_seed000_d000.
Self-contained, deterministic, headless; uses only ifcopenshell (0.8.4) + numpy.
All coordinates, sizes, elevations, and design constraints are baked in as
literals reconciled from the seven-sheet drawing set (A-101, A-301, A-601,
A-602, M-101, E-101, F-101).
"""

import math
import sys
import uuid
import numpy as np
import ifcopenshell
import ifcopenshell.api.aggregate
import ifcopenshell.api.context
import ifcopenshell.api.feature
import ifcopenshell.api.geometry
import ifcopenshell.api.pset
import ifcopenshell.api.root
import ifcopenshell.api.spatial
import ifcopenshell.api.unit
import ifcopenshell.validate


# ==============================================================================
# 1. DETERMINISTIC GUID GENERATOR (no randomness across runs)
# ==============================================================================
_GUID_COUNTER = 0
_GUID_NS = uuid.UUID("a3f1c7e0-4d00-4b88-9000-00000000d000")


def next_guid() -> str:
    global _GUID_COUNTER
    _GUID_COUNTER += 1
    u = uuid.uuid5(_GUID_NS, f"dcm-{_GUID_COUNTER:06d}")
    return ifcopenshell.guid.compress(u.hex)


# ==============================================================================
# 2. HALL & FIT-OUT LITERAL DATA (mm; Origin SW corner FFL +/-000 = (0,0,0))
# ==============================================================================
HALL_X = 27000.0
HALL_Y = 21000.0
CLEAR_H = 3800.0

WALL_THK = 200.0
SUBFLOOR_Z0, SUBFLOOR_Z1 = -800.0, -600.0
ACCESS_FLOOR_Z0, ACCESS_FLOOR_Z1 = -35.0, 0.0
CEILING_Z0, CEILING_Z1 = 3800.0, 4000.0

DOORS = [
    ("DOOR-WEST", -WALL_THK / 2.0, 400.0, 2200.0, 2100.0, 90.0),
    ("DOOR-EAST", HALL_X + WALL_THK / 2.0, 400.0, 2200.0, 2100.0, -90.0),
]

COLUMNS = [
    (f"COL-{i+1:02d}", cx, cy, 400.0, 400.0, CLEAR_H)
    for i, (cx, cy) in enumerate(
        (cx, cy) for cy in (8400.0, 16800.0) for cx in (8400.0, 16800.0, 25200.0)
    )
]

# 6 Rack Rows: 128 racks total (119 x 600mm + 9 x 800mm), D=1200, H=2000
RACK_LAYOUT = {
    "A": (3000.0, "SOUTH", [(1800.0, 4, 600.0), (4800.0, 3, 600.0), (6600.0, 1, 800.0), (7400.0, 3, 600.0), (11400.0, 6, 600.0), (16200.0, 5, 600.0)]),
    "B": (6000.0, "NORTH", [(1800.0, 4, 600.0), (4800.0, 5, 600.0), (7800.0, 2, 800.0), (11400.0, 7, 600.0), (16800.0, 5, 600.0)]),
    "C": (8400.0, "SOUTH", [(1800.0, 3, 600.0), (4200.0, 6, 600.0), (11400.0, 1, 800.0), (12200.0, 4, 600.0), (15800.0, 1, 600.0), (17600.0, 3, 600.0)]),
    "D": (11400.0, "NORTH", [(1800.0, 4, 600.0), (4800.0, 3, 600.0), (6600.0, 2, 800.0), (8200.0, 2, 600.0), (11400.0, 7, 600.0), (16800.0, 5, 600.0)]),
    "E": (13800.0, "SOUTH", [(1800.0, 4, 600.0), (4800.0, 5, 600.0), (7800.0, 1, 800.0), (8600.0, 1, 600.0), (11400.0, 6, 600.0), (16200.0, 5, 600.0)]),
    "F": (16800.0, "NORTH", [(1800.0, 4, 600.0), (4800.0, 5, 600.0), (11400.0, 2, 800.0), (13000.0, 5, 600.0), (17800.0, 4, 600.0)]),
}

# 18 In-Row CRAHs (600 x 1200 x 2000, 35 kW)
INROW_CRAH_LAYOUT = [
    ("A", 3000.0, "SOUTH", [4200.0, 9200.0, 15600.0]),
    ("B", 6000.0, "NORTH", [4200.0, 9400.0, 16200.0]),
    ("C", 8400.0, "SOUTH", [3600.0, 9000.0, 14600.0]),
    ("D", 11400.0, "NORTH", [4200.0, 9400.0, 16200.0]),
    ("E", 13800.0, "SOUTH", [4200.0, 9200.0, 15600.0]),
    ("F", 16800.0, "NORTH", [4200.0, 9000.0, 17200.0]),
]

# 4 Perimeter CRAHs (1200 x 900 x 2200, NORTH, 200 kW)
PERIM_CRAHS = [
    ("CRAH-01", 1200.0, 450.0),
    ("CRAH-02", 9600.0, 450.0),
    ("CRAH-03", 17400.0, 450.0),
    ("CRAH-04", 25800.0, 450.0),
]

# 6 PDUs (762 x 813 x 1950, 225 kVA, 1800mm dedicated space above)
PDUS = [
    ("PDU-01", "A", 21000.0 + 381.0, 2400.0 + 406.5, "SOUTH"),
    ("PDU-02", "B", 21600.0 + 381.0, 6600.0 - 406.5, "NORTH"),
    ("PDU-03", "C", 21200.0 + 381.0, 7800.0 + 406.5, "SOUTH"),
    ("PDU-04", "D", 21600.0 + 381.0, 12000.0 - 406.5, "NORTH"),
    ("PDU-05", "E", 21000.0 + 381.0, 13200.0 + 406.5, "SOUTH"),
    ("PDU-06", "F", 22000.0 + 381.0, 17400.0 - 406.5, "NORTH"),
]

# Cold-Aisle Containment (CAC-B-C & CAC-D-E)
CAC_AISLES = [
    ("CAC-B-C", 7200.0),
    ("CAC-D-E", 12600.0),
]
CAC_SPANS = [
    ("West", 1800.0, 10000.0),
    ("East", 11400.0, 19800.0),
]
CAC_ROOF_W = 1400.0
CAC_ROOF_THK = 55.5
CAC_DOOR_W = 1200.0
CAC_DOOR_THK = 50.0

# Sprinklers: 63 ceiling (+3600) + 16 in-aisle (+1950)
CEILING_SPRINKLERS = [
    (f"SPK-C-{j*9 + i + 1:02d}", 1500.0 + 3000.0 * i, 1500.0 + 3000.0 * j, 3600.0)
    for j in range(7)
    for i in range(9)
]
AISLE_SPRINKLER_XS = [2300.0, 4767.0, 7233.0, 9700.0, 11900.0, 14367.0, 16833.0, 19300.0]
AISLE_SPRINKLERS = [
    (f"SPK-A-{k*8 + idx + 1:02d}", x, y, 1950.0)
    for k, (_, y) in enumerate(CAC_AISLES)
    for idx, x in enumerate(AISLE_SPRINKLER_XS)
]

# ==============================================================================
# 3. COORDINATED OVERHEAD MEP ROUTES (Flush-trimmed, 0.0 mm self-overlap!)
# ==============================================================================
# Elevations AFF (all Z_min >= 2600 headroom, Z_max <= 3140 sprinkler standoff):
#   CHW-1 (OD 165.1 mm = 114.3 bare + 2*25.4 insul): Zc = 2687.55 (2605.0 .. 2770.1)
#   CT-1  (300 x 127 mm cable ladder):              Zc = 2873.50 (2810.0 .. 2937.0)
#   BW-1  (120 x 147 mm busway):                    Zc = 3048.50 (2975.0 .. 3122.0)

Z_CHW = 2687.55
R_CHW = 165.1 / 2.0  # 82.55 mm

Z_CT = 2873.50
W_CT, H_CT = 300.0, 127.0

Z_BW = 3048.50
W_BW, H_BW = 120.0, 147.0

# Each segment is (name, p0_mm, p1_mm) along centerline; perpendicular stubs are
# flush-trimmed by profile half-width so solid overlap == 0.0 mm everywhere.
CT_SEGMENTS = [
    # Entry at (0, 9640) continuous East through C-D hot aisle to X=18100
    ("CT-CD-TRUNK", (0.0, 9640.0, Z_CT), (18250.0, 9640.0, Z_CT)),
    # West N-S spine South from Y=9490 (flush with CD trunk S face) to Y=4090
    ("CT-W-SPINE-S", (600.0, 9490.0, Z_CT), (600.0, 4090.0, Z_CT)),
    # South A-B hot-aisle branch from X=750 (flush with W spine E face) to X=17500
    ("CT-AB-BRANCH", (750.0, 4240.0, Z_CT), (17500.0, 4240.0, Z_CT)),
    # East turnaround N-S from Y=9790 (flush with CD trunk N face) to Y=15190
    ("CT-E-TURN-N", (18100.0, 9790.0, Z_CT), (18100.0, 15190.0, Z_CT)),
    # North E-F hot-aisle branch from X=17950 (flush with E turn W face) to X=1800
    ("CT-EF-BRANCH", (17950.0, 15040.0, Z_CT), (1800.0, 15040.0, Z_CT)),
]

BW_SEGMENTS = [
    # Entry at (0, 10160) continuous East through C-D hot aisle to X=17500 (390mm clear of CT E-turn)
    ("BW-CD-TRUNK", (0.0, 10160.0, Z_BW), (17500.0, 10160.0, Z_BW)),
    # West N-S spine North from Y=10220 (flush with CD trunk N face) to Y=15620
    ("BW-W-SPINE-N", (600.0, 10220.0, Z_BW), (600.0, 15620.0, Z_BW)),
    # North E-F hot-aisle branch from X=660 (flush with W spine E face) to X=18760
    ("BW-EF-BRANCH", (660.0, 15560.0, Z_BW), (18760.0, 15560.0, Z_BW)),
    # East turnaround N-S from Y=15500 (flush with EF branch S face) down to Y=4700
    ("BW-E-TURN-S", (18700.0, 15500.0, Z_BW), (18700.0, 4700.0, Z_BW)),
    # South A-B hot-aisle branch from X=18640 (flush with E turn W face) to X=1800
    ("BW-AB-BRANCH", (18640.0, 4760.0, Z_BW), (1800.0, 4760.0, Z_BW)),
]

CHW_SEGMENTS = [
    # Entry at (0, 9900) continuous East through C-D hot aisle to X=17500
    ("CHW-CD-TRUNK", (0.0, 9900.0, Z_CHW), (17500.0, 9900.0, Z_CHW)),
    # West spine North from Y=9900+R_CHW to Y=15300+R_CHW
    ("CHW-W-SPINE-N", (900.0, 9900.0 + R_CHW, Z_CHW), (900.0, 15300.0 + R_CHW, Z_CHW)),
    # West spine South from Y=9900-R_CHW to Y=1200-R_CHW
    ("CHW-W-SPINE-S", (900.0, 9900.0 - R_CHW, Z_CHW), (900.0, 1200.0 - R_CHW, Z_CHW)),
    # North E-F hot-aisle branch from X=900+R_CHW to X=17600 (covers CRAH-R18 at 17500)
    ("CHW-EF-BRANCH", (900.0 + R_CHW, 15300.0, Z_CHW), (17600.0, 15300.0, Z_CHW)),
    # South A-B hot-aisle branch from X=900+R_CHW to X=17500 (covers CRAH-R06 at 16500 & Row B)
    ("CHW-AB-BRANCH", (900.0 + R_CHW, 4500.0, Z_CHW), (17500.0, 4500.0, Z_CHW)),
    # South Perimeter CRAH-01..04 header at Y=1200 from X=900+R_CHW to X=25500
    ("CHW-PERIM-S", (900.0 + R_CHW, 1200.0, Z_CHW), (25500.0, 1200.0, Z_CHW)),
]


# ==============================================================================
# 4. GEOMETRY & PSET HELPERS
# ==============================================================================
def make_matrix(tx_mm: float, ty_mm: float, tz_mm: float, rot_z_deg: float = 0.0) -> np.ndarray:
    m = np.eye(4, dtype=float)
    if rot_z_deg != 0.0:
        rad = math.radians(rot_z_deg)
        c, s = math.cos(rad), math.sin(rad)
        m[0, 0], m[0, 1] = c, -s
        m[1, 0], m[1, 1] = s, c
    m[:3, 3] = [tx_mm / 1000.0, ty_mm / 1000.0, tz_mm / 1000.0]
    return m


def add_pset(f, elem, pset_name: str, props: dict) -> None:
    pset = ifcopenshell.api.pset.add_pset(f, product=elem, name=pset_name)
    ifcopenshell.api.pset.edit_pset(f, pset=pset, properties=props)


def create_box_product(
    f, body_ctx, storey, ifc_class: str, predefined_type: str, name: str,
    cx: float, cy: float, z0: float, wx: float, wy: float, hz: float,
    rot_z_deg: float = 0.0, object_type: str = None,
):
    kwargs = {"ifc_class": ifc_class, "name": name}
    if predefined_type is not None:
        kwargs["predefined_type"] = predefined_type
    elem = ifcopenshell.api.root.create_entity(f, **kwargs)
    elem.GlobalId = next_guid()
    if object_type is not None:
        elem.ObjectType = object_type
    ifcopenshell.api.spatial.assign_container(f, relating_structure=storey, products=[elem])
    ifcopenshell.api.geometry.edit_object_placement(
        f, product=elem, matrix=make_matrix(cx, cy, z0, rot_z_deg), is_si=True
    )
    prof = f.createIfcRectangleProfileDef(
        "AREA", None,
        f.createIfcAxis2Placement2D(f.createIfcCartesianPoint((0.0, 0.0))),
        float(wx), float(wy),
    )
    solid = f.createIfcExtrudedAreaSolid(
        prof,
        f.createIfcAxis2Placement3D(f.createIfcCartesianPoint((0.0, 0.0, 0.0))),
        f.createIfcDirection((0.0, 0.0, 1.0)),
        float(hz),
    )
    rep = f.createIfcShapeRepresentation(body_ctx, "Body", "SweptSolid", [solid])
    ifcopenshell.api.geometry.assign_representation(f, product=elem, representation=rep)
    return elem


def create_cylinder_product(
    f, body_ctx, storey, ifc_class: str, predefined_type: str, name: str,
    p0: tuple, p1: tuple, radius_mm: float, object_type: str = None,
):
    x0, y0, z0 = p0
    x1, y1, z1 = p1
    dx, dy, dz = x1 - x0, y1 - y0, z1 - z0
    length = math.sqrt(dx * dx + dy * dy + dz * dz)
    elem = ifcopenshell.api.root.create_entity(
        f, ifc_class=ifc_class, predefined_type=predefined_type, name=name
    )
    elem.GlobalId = next_guid()
    if object_type is not None:
        elem.ObjectType = object_type
    ifcopenshell.api.spatial.assign_container(f, relating_structure=storey, products=[elem])

    # Local +Z aligned with segment direction (p1 - p0)
    z_axis = np.array([dx, dy, dz], dtype=float) / length
    ref = np.array([0.0, 0.0, 1.0]) if abs(z_axis[2]) < 0.9 else np.array([1.0, 0.0, 0.0])
    x_axis = np.cross(ref, z_axis)
    x_axis /= np.linalg.norm(x_axis)
    y_axis = np.cross(z_axis, x_axis)

    m = np.eye(4, dtype=float)
    m[:3, 0] = x_axis
    m[:3, 1] = y_axis
    m[:3, 2] = z_axis
    m[:3, 3] = [x0 / 1000.0, y0 / 1000.0, z0 / 1000.0]

    ifcopenshell.api.geometry.edit_object_placement(f, product=elem, matrix=m, is_si=True)
    prof = f.createIfcCircleProfileDef(
        "AREA", None,
        f.createIfcAxis2Placement2D(f.createIfcCartesianPoint((0.0, 0.0))),
        float(radius_mm),
    )
    solid = f.createIfcExtrudedAreaSolid(
        prof,
        f.createIfcAxis2Placement3D(f.createIfcCartesianPoint((0.0, 0.0, 0.0))),
        f.createIfcDirection((0.0, 0.0, 1.0)),
        float(length),
    )
    rep = f.createIfcShapeRepresentation(body_ctx, "Body", "SweptSolid", [solid])
    ifcopenshell.api.geometry.assign_representation(f, product=elem, representation=rep)
    return elem, length


def create_rect_segment(
    f, body_ctx, storey, ifc_class: str, predefined_type: str, name: str,
    p0: tuple, p1: tuple, width_mm: float, height_mm: float, object_type: str = None,
):
    x0, y0, z0 = p0
    x1, y1, z1 = p1
    dx, dy, dz = x1 - x0, y1 - y0, z1 - z0
    length = math.sqrt(dx * dx + dy * dy + dz * dz)
    cx = (x0 + x1) / 2.0
    cy = (y0 + y1) / 2.0
    cz_bot = min(z0, z1) - (height_mm / 2.0 if abs(dz) < 1e-6 else 0.0)

    if abs(dx) >= abs(dy) and abs(dx) >= abs(dz):
        wx, wy, hz = length, width_mm, height_mm
    elif abs(dy) >= abs(dx) and abs(dy) >= abs(dz):
        wx, wy, hz = width_mm, length, height_mm
    else:
        wx, wy, hz = width_mm, height_mm, length
        cz_bot = min(z0, z1)

    elem = create_box_product(
        f, body_ctx, storey, ifc_class, predefined_type, name,
        cx, cy, cz_bot, wx, wy, hz, rot_z_deg=0.0, object_type=object_type,
    )
    return elem, length


# ==============================================================================
# 5. BUILD IFC4 MODEL
# ==============================================================================
def build_model(output_path: str) -> ifcopenshell.file:
    global _GUID_COUNTER
    _GUID_COUNTER = 0

    f = ifcopenshell.file(schema="IFC4")
    f.header.file_name.time_stamp = "2025-01-01T00:00:00"
    proj = ifcopenshell.api.root.create_entity(f, ifc_class="IfcProject", name="hall_seed000_d000")
    proj.GlobalId = next_guid()
    ifcopenshell.api.unit.assign_unit(f, length={"is_metric": True, "raw": "MILLIMETRE"})

    ctx = ifcopenshell.api.context.add_context(f, context_type="Model")
    body_ctx = ifcopenshell.api.context.add_context(
        f, context_type="Model", context_identifier="Body",
        target_view="MODEL_VIEW", parent=ctx,
    )

    site = ifcopenshell.api.root.create_entity(f, ifc_class="IfcSite", name="DataCenterSite")
    site.GlobalId = next_guid()
    bldg = ifcopenshell.api.root.create_entity(f, ifc_class="IfcBuilding", name="DataHallBuilding")
    bldg.GlobalId = next_guid()
    storey = ifcopenshell.api.root.create_entity(f, ifc_class="IfcBuildingStorey", name="DataHallFFL")
    storey.GlobalId = next_guid()
    storey.Elevation = 0.0

    ifcopenshell.api.aggregate.assign_object(f, relating_object=proj, products=[site])
    ifcopenshell.api.aggregate.assign_object(f, relating_object=site, products=[bldg])
    ifcopenshell.api.aggregate.assign_object(f, relating_object=bldg, products=[storey])

    # --- 5.1 Slabs ---
    create_box_product(
        f, body_ctx, storey, "IfcSlab", "BASESLAB", "SubfloorSlab",
        HALL_X / 2.0, HALL_Y / 2.0, SUBFLOOR_Z0,
        HALL_X + 2 * WALL_THK, HALL_Y + 2 * WALL_THK, SUBFLOOR_Z1 - SUBFLOOR_Z0,
    )
    create_box_product(
        f, body_ctx, storey, "IfcSlab", "FLOOR", "AccessFloor",
        HALL_X / 2.0, HALL_Y / 2.0, ACCESS_FLOOR_Z0,
        HALL_X, HALL_Y, ACCESS_FLOOR_Z1 - ACCESS_FLOOR_Z0,
    )
    create_box_product(
        f, body_ctx, storey, "IfcSlab", "ROOF", "CeilingSlab",
        HALL_X / 2.0, HALL_Y / 2.0, CEILING_Z0,
        HALL_X + 2 * WALL_THK, HALL_Y + 2 * WALL_THK, CEILING_Z1 - CEILING_Z0,
    )

    # --- 5.2 Perimeter Walls & Double Doors ---
    create_box_product(
        f, body_ctx, storey, "IfcWall", "STANDARD", "Wall-South",
        HALL_X / 2.0, -WALL_THK / 2.0, 0.0,
        HALL_X + 2 * WALL_THK, WALL_THK, CLEAR_H,
    )
    create_box_product(
        f, body_ctx, storey, "IfcWall", "STANDARD", "Wall-North",
        HALL_X / 2.0, HALL_Y + WALL_THK / 2.0, 0.0,
        HALL_X + 2 * WALL_THK, WALL_THK, CLEAR_H,
    )
    wall_w = create_box_product(
        f, body_ctx, storey, "IfcWall", "STANDARD", "Wall-West",
        -WALL_THK / 2.0, HALL_Y / 2.0, 0.0,
        WALL_THK, HALL_Y, CLEAR_H,
    )
    wall_e = create_box_product(
        f, body_ctx, storey, "IfcWall", "STANDARD", "Wall-East",
        HALL_X + WALL_THK / 2.0, HALL_Y / 2.0, 0.0,
        WALL_THK, HALL_Y, CLEAR_H,
    )

    wall_map = {"DOOR-WEST": wall_w, "DOOR-EAST": wall_e}
    for dname, dx, dy0, dy1, dh, drot in DOORS:
        dyc = (dy0 + dy1) / 2.0
        dw = dy1 - dy0
        opening = ifcopenshell.api.root.create_entity(
            f, ifc_class="IfcOpeningElement", predefined_type="OPENING", name=f"OPN-{dname}"
        )
        opening.GlobalId = next_guid()
        ifcopenshell.api.geometry.edit_object_placement(
            f, product=opening, matrix=make_matrix(dx, dyc, 0.0, 0.0), is_si=True
        )
        op_prof = f.createIfcRectangleProfileDef(
            "AREA", None,
            f.createIfcAxis2Placement2D(f.createIfcCartesianPoint((0.0, 0.0))),
            WALL_THK + 40.0, dw,
        )
        op_solid = f.createIfcExtrudedAreaSolid(
            op_prof,
            f.createIfcAxis2Placement3D(f.createIfcCartesianPoint((0.0, 0.0, 0.0))),
            f.createIfcDirection((0.0, 0.0, 1.0)),
            dh,
        )
        ifcopenshell.api.geometry.assign_representation(
            f, product=opening, representation=f.createIfcShapeRepresentation(body_ctx, "Body", "SweptSolid", [op_solid])
        )
        ifcopenshell.api.feature.add_feature(f, feature=opening, element=wall_map[dname])

        door = create_box_product(
            f, body_ctx, storey, "IfcDoor", "DOOR", dname,
            dx, dyc, 0.0, dw, 50.0, dh, rot_z_deg=drot,
        )
        ifcopenshell.api.feature.add_filling(f, opening=opening, element=door)

    # --- 5.3 Structural Columns ---
    for cname, cx, cy, cw, cd, ch in COLUMNS:
        col = create_box_product(
            f, body_ctx, storey, "IfcColumn", "COLUMN", cname,
            cx, cy, 0.0, cw, cd, ch,
        )
        add_pset(f, col, "Pset_DCM_Column", {
            "Tag": cname, "Width_mm": cw, "Depth_mm": cd, "ClearHeight_mm": ch,
        })

    # --- 5.4 128 Racks ---
    for row, (yc, facing, runs) in RACK_LAYOUT.items():
        rot = 0.0 if facing == "NORTH" else 180.0
        idx = 1
        for x0, cnt, w in runs:
            for k in range(cnt):
                xc = x0 + k * w + w / 2.0
                tag = f"RACK-{row}{idx:02d}"
                rack = create_box_product(
                    f, body_ctx, storey, "IfcFurniture", "USERDEFINED", tag,
                    xc, yc, 0.0, w, 1200.0, 2000.0, rot_z_deg=rot, object_type="Rack",
                )
                add_pset(f, rack, "Pset_DCM_Rack", {
                    "Tag": tag, "Row": row, "Index": idx,
                    "Width_mm": w, "Depth_mm": 1200.0, "Height_mm": 2000.0,
                    "U_Capacity": 42, "Power_kW": 8.0, "Facing": facing, "Rotation_deg": rot,
                })
                idx += 1

    # --- 5.5 22 CRAHs (18 In-Row + 4 Perimeter) ---
    r_idx = 1
    for row, yc, facing, xs in INROW_CRAH_LAYOUT:
        rot = 0.0 if facing == "NORTH" else 180.0
        for x0 in xs:
            tag = f"CRAH-R{r_idx:02d}"
            crah = create_box_product(
                f, body_ctx, storey, "IfcUnitaryEquipment", "AIRCONDITIONINGUNIT", tag,
                x0 + 300.0, yc, 0.0, 600.0, 1200.0, 2000.0, rot_z_deg=rot, object_type="InRowCRAH",
            )
            add_pset(f, crah, "Pset_DCM_CRAH", {
                "Tag": tag, "Category": "InRow", "Row": row,
                "Width_mm": 600.0, "Depth_mm": 1200.0, "Height_mm": 2000.0,
                "CoolingCapacity_kW": 35.0, "Facing": facing,
            })
            r_idx += 1

    for tag, xc, yc in PERIM_CRAHS:
        crah = create_box_product(
            f, body_ctx, storey, "IfcUnitaryEquipment", "AIRCONDITIONINGUNIT", tag,
            xc, yc, 0.0, 1200.0, 900.0, 2200.0, rot_z_deg=0.0, object_type="PerimeterCRAH",
        )
        add_pset(f, crah, "Pset_DCM_CRAH", {
            "Tag": tag, "Category": "Perimeter", "Row": "Perimeter",
            "Width_mm": 1200.0, "Depth_mm": 900.0, "Height_mm": 2200.0,
            "CoolingCapacity_kW": 200.0, "Facing": "NORTH",
        })

    # --- 5.6 6 PDUs ---
    for tag, row, xc, yc, facing in PDUS:
        rot = 0.0 if facing == "NORTH" else 180.0
        pdu = create_box_product(
            f, body_ctx, storey, "IfcElectricDistributionBoard", "DISTRIBUTIONBOARD", tag,
            xc, yc, 0.0, 762.0, 813.0, 1950.0, rot_z_deg=rot, object_type="PDU",
        )
        add_pset(f, pdu, "Pset_DCM_PDU", {
            "Tag": tag, "Row": row,
            "Width_mm": 762.0, "Depth_mm": 813.0, "Height_mm": 1950.0,
            "Rating_kVA": 225.0, "DedicatedSpaceClearance_mm": 1800.0, "Facing": facing,
        })

    # --- 5.7 Cold-Aisle Containment (4 roofs + 8 end doors) ---
    for aisle_name, yc in CAC_AISLES:
        for span_name, x0, x1 in CAC_SPANS:
            rname = f"{aisle_name}-{span_name}-Roof"
            roof = create_box_product(
                f, body_ctx, storey, "IfcCovering", "ROOFING", rname,
                (x0 + x1) / 2.0, yc, 2000.0, x1 - x0, CAC_ROOF_W, CAC_ROOF_THK,
                object_type="ContainmentRoof",
            )
            add_pset(f, roof, "Pset_DCM_Containment", {
                "Aisle": aisle_name, "Span": span_name, "Component": "Roof",
                "Width_mm": CAC_ROOF_W, "Thickness_mm": CAC_ROOF_THK, "ElevationAFF_mm": 2000.0,
            })
            # West & East end doors placed flush outside [x0, x1] -> 0.0 mm clash
            for end_lbl, dx_c in [("W", x0 - CAC_DOOR_THK / 2.0), ("E", x1 + CAC_DOOR_THK / 2.0)]:
                dname = f"{aisle_name}-{span_name}-Door-{end_lbl}"
                edoor = create_box_product(
                    f, body_ctx, storey, "IfcDoor", "DOOR", dname,
                    dx_c, yc, 0.0, CAC_DOOR_THK, CAC_DOOR_W, 2000.0 + CAC_ROOF_THK,
                    object_type="ContainmentEndDoor",
                )
                add_pset(f, edoor, "Pset_DCM_Containment", {
                    "Aisle": aisle_name, "Span": span_name, "Component": "EndDoor",
                    "Width_mm": CAC_DOOR_W, "Height_mm": 2000.0 + CAC_ROOF_THK,
                })

    # --- 5.8 79 Sprinkler Heads (63 ceiling + 16 in-aisle) ---
    for sname, sx, sy, sz in CEILING_SPRINKLERS + AISLE_SPRINKLERS:
        zone = "Ceiling" if sz > 3000.0 else "InAisle"
        h_spk = 50.0 if zone == "Ceiling" else 45.0
        spk, _ = create_cylinder_product(
            f, body_ctx, storey, "IfcFireSuppressionTerminal", "SPRINKLER", sname,
            (sx, sy, sz), (sx, sy, sz + h_spk), 40.0, object_type="SprinklerHead",
        )
        add_pset(f, spk, "Pset_DCM_Sprinkler", {
            "Tag": sname, "Zone": zone,
            "DeflectorElevation_mm": sz, "MinClearBelow_mm": 460.0,
            "NFPA13_ObstructionZone_mm": 450.0,
        })

    # --- 5.9 Overhead MEP Routes (CT-1, BW-1, CHW-1) ---
    ct_elems = []
    for sname, p0, p1 in CT_SEGMENTS:
        el, seg_len = create_rect_segment(
            f, body_ctx, storey, "IfcCableCarrierSegment", "CABLELADDERSEGMENT", sname,
            p0, p1, W_CT, H_CT, object_type="CT-1",
        )
        add_pset(f, el, "Pset_DCM_RouteSegment", {
            "Service": "CT-1", "System": "TelecomCableTray", "Plenum": "Overhead",
            "Width_mm": W_CT, "Height_mm": H_CT,
            "ElevationAFF_mm": Z_CT, "BottomAFF_mm": Z_CT - H_CT / 2.0, "TopAFF_mm": Z_CT + H_CT / 2.0,
            "Length_mm": seg_len,
        })
        ct_elems.append(el)

    bw_elems = []
    for sname, p0, p1 in BW_SEGMENTS:
        el, seg_len = create_rect_segment(
            f, body_ctx, storey, "IfcCableSegment", "BUSBARSEGMENT", sname,
            p0, p1, W_BW, H_BW, object_type="BW-1",
        )
        add_pset(f, el, "Pset_DCM_RouteSegment", {
            "Service": "BW-1", "System": "PowerBusway", "Plenum": "Overhead",
            "Width_mm": W_BW, "Height_mm": H_BW,
            "ElevationAFF_mm": Z_BW, "BottomAFF_mm": Z_BW - H_BW / 2.0, "TopAFF_mm": Z_BW + H_BW / 2.0,
            "Length_mm": seg_len,
        })
        bw_elems.append(el)

    chw_elems = []
    for sname, p0, p1 in CHW_SEGMENTS:
        el, seg_len = create_cylinder_product(
            f, body_ctx, storey, "IfcPipeSegment", "RIGIDSEGMENT", sname,
            p0, p1, R_CHW, object_type="CHW-1",
        )
        add_pset(f, el, "Pset_DCM_RouteSegment", {
            "Service": "CHW-1", "System": "ChilledWater", "Plenum": "Overhead",
            "BareOD_mm": 114.3, "Insulation_mm": 25.4, "InsulatedOD_mm": 165.1,
            "ElevationAFF_mm": Z_CHW, "BottomAFF_mm": Z_CHW - R_CHW, "TopAFF_mm": Z_CHW + R_CHW,
            "Length_mm": seg_len,
        })
        chw_elems.append(el)

    # Explicit topological connections within each service network
    for svc_elems, edges in [
        (ct_elems, [(0, 1), (1, 2), (0, 3), (3, 4)]),
        (bw_elems, [(0, 1), (1, 2), (2, 3), (3, 4)]),
        (chw_elems, [(0, 1), (0, 2), (1, 3), (2, 4), (2, 5)]),
    ]:
        for i, j in edges:
            f.createIfcRelConnectsElements(
                next_guid(), None, None, None, None, svc_elems[i], svc_elems[j]
            )

    f.write(output_path)
    return f


def main() -> None:
    out = sys.argv[1] if len(sys.argv) > 1 else "output/model.ifc"
    build_model(out)


if __name__ == "__main__":
    main()
