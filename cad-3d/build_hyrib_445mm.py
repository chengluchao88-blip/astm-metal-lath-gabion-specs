"""
Parametric 3D CAD Generator: 445 mm Hy-Rib Permanent Formwork Mesh Sheet (ASTM C847 / BS EN 13658)
Author: AlliedMesh / HUASEN Factory Engineering Team (Est. 1985)
Outputs:
  - ASTM-C847-Hy-Rib-445mm-Formwork.step  (AP214 B-Rep Solid)
  - ASTM-C847-Hy-Rib-445mm-Formwork.stl   (Watertight 3D Mesh)
  - ASTM-C847-Hy-Rib-445mm-Formwork-preview.png (Isometric Engineering Render)
"""
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
import trimesh

from build123d import (
    BuildPart,
    BuildSketch,
    BuildLine,
    Polyline,
    Plane,
    Mode,
    extrude,
    Rectangle,
    Locations,
    export_step,
    export_stl,
)

# === Parametric Engineering Variables (mm) ===
SHEET_WIDTH_MM = 445.0     # Exact 445 mm export Hy-Rib standard sheet width
SHEET_LENGTH_MM = 2000.0   # Standard 2000 mm sheet length
NUM_RIBS = 7               # 7 longitudinal V-ribs across 445 mm width
EDGE_FLANGE_MM = 12.5      # Flat edge flange on each outer side
RIB_PITCH_MM = (SHEET_WIDTH_MM - 2.0 * EDGE_FLANGE_MM) / (NUM_RIBS - 1)  # 70.0 mm
RIB_HEIGHT_MM = 21.0       # Standard 21 mm Hy-Rib V-rib depth
RIB_BASE_W_MM = 14.0       # Rib base width
RIB_TOP_W_MM = 3.0         # Rib crest width
SHEET_THICK_MM = 0.45      # 0.45 mm galvanized steel sheet thickness

# Expanded grout-keying louver slots between the 7 solid V-ribs
SLOT_LEN_Y_MM = 18.0       # Slot length along sheet axis
SLOT_WIDTH_X_MM = 16.0     # Slot width across flat web (two staggered rows per 70mm bay)
SLOT_PITCH_Y_MM = 40.0     # Longitudinal slot pitch
SLOT_MARGIN_Y_MM = 30.0    # Solid end margin at sheet ends

OUT_DIR = Path(r"D:\Codex\seo-geo-audit\cad-models")
OUT_DIR.mkdir(parents=True, exist_ok=True)


def build_hyrib_profile_points():
    """
    Build closed 2D cross-section polygon (X across 445 mm width, Z thickness/rib height)
    for a 7-rib 445 mm Hy-Rib sheet with uniform wall thickness SHEET_THICK_MM.
    """
    t = SHEET_THICK_MM
    h = RIB_HEIGHT_MM
    rb = RIB_BASE_W_MM / 2.0
    rt = RIB_TOP_W_MM / 2.0

    # Top surface profile from X=0 to X=SHEET_WIDTH_MM
    top_pts = [(0.0, 0.0)]
    for i in range(NUM_RIBS):
        cx = EDGE_FLANGE_MM + i * RIB_PITCH_MM
        top_pts.extend([
            (cx - rb, 0.0),
            (cx - rt, h),
            (cx + rt, h),
            (cx + rb, 0.0),
        ])
    top_pts.append((SHEET_WIDTH_MM, 0.0))

    # Bottom surface profile offset by -t in Z (slight horizontal inset on sloped walls for clean thickness)
    bot_pts = [(SHEET_WIDTH_MM, -t)]
    for i in range(NUM_RIBS - 1, -1, -1):
        cx = EDGE_FLANGE_MM + i * RIB_PITCH_MM
        bot_pts.extend([
            (cx + rb - t * 0.4, -t),
            (cx + rt - t * 0.4, h - t),
            (cx - rt + t * 0.4, h - t),
            (cx - rb + t * 0.4, -t),
        ])
    bot_pts.append((0.0, -t))

    return top_pts + bot_pts + [top_pts[0]]


def build_hyrib():
    profile_pts = build_hyrib_profile_points()

    # Build one 200 mm modular tile with clean grout-keying slots, or full 2000 mm sheet
    # Cutting slots in flat webs (between ribs) on full 2000 mm sheet
    bay_centers = []
    for i in range(NUM_RIBS - 1):
        cx_left = EDGE_FLANGE_MM + i * RIB_PITCH_MM
        cx_right = EDGE_FLANGE_MM + (i + 1) * RIB_PITCH_MM
        bay_mid = (cx_left + cx_right) / 2.0
        # Two longitudinal slot columns per bay (clear of rib bases)
        bay_centers.append(bay_mid - 12.0)
        bay_centers.append(bay_mid + 12.0)

    y_positions = []
    y = SLOT_MARGIN_Y_MM
    while y <= SHEET_LENGTH_MM - SLOT_MARGIN_Y_MM:
        y_positions.append(y)
        y += SLOT_PITCH_Y_MM

    slot_locs = []
    for col_idx, x_c in enumerate(bay_centers):
        y_shift = (SLOT_PITCH_Y_MM / 2.0) if (col_idx % 2 == 1) else 0.0
        for y_c in y_positions:
            yc = y_c + y_shift
            if SLOT_MARGIN_Y_MM <= yc <= SHEET_LENGTH_MM - SLOT_MARGIN_Y_MM:
                slot_locs.append((x_c, yc))

    print(f"Building 445x2000 mm Hy-Rib sheet with {NUM_RIBS} V-ribs (h={RIB_HEIGHT_MM} mm, pitch={RIB_PITCH_MM:.1f} mm) and {len(slot_locs)} grout-keying slots...")

    with BuildPart() as hyrib_part:
        # Extrude corrugated 7-rib profile along +Y (Plane.XZ extrudes along -Y, so both=False & amount=-SHEET_LENGTH_MM or use Plane.XZ.rotated)
        with BuildSketch(Plane.XZ) as prof_sk:
            with BuildLine():
                Polyline(*profile_pts)
            from build123d import make_face
            make_face()
        extrude(amount=-SHEET_LENGTH_MM)

        # Cut staggered expanded grout-keying slots through the flat web bays
        with BuildSketch(Plane.XY.offset(2.0)) as slot_sk:
            with Locations(*slot_locs):
                Rectangle(SLOT_WIDTH_X_MM, SLOT_LEN_Y_MM)
        extrude(amount=-5.0, mode=Mode.SUBTRACT)

    sheet = hyrib_part.part
    sheet.label = "ASTM_C847_HyRib_445x2000mm"
    bb = sheet.bounding_box()
    print(f"Hy-Rib BBox (mm): X=[{bb.min.X:.2f}, {bb.max.X:.2f}], Y=[{bb.min.Y:.2f}, {bb.max.Y:.2f}], Z=[{bb.min.Z:.2f}, {bb.max.Z:.2f}]")
    print(f"Hy-Rib Volume: {sheet.volume / 1e3:.2f} cm^3 | Est. Steel Mass (7.85 g/cm^3): {sheet.volume / 1e3 * 7.85 / 1000.0:.2f} kg")

    step_path = OUT_DIR / "ASTM-C847-Hy-Rib-445mm-Formwork.step"
    stl_path = OUT_DIR / "ASTM-C847-Hy-Rib-445mm-Formwork.stl"
    png_path = OUT_DIR / "ASTM-C847-Hy-Rib-445mm-Formwork-preview.png"

    export_step(sheet, str(step_path))
    print(f"Exported STEP: {step_path} ({step_path.stat().st_size / 1e6:.2f} MB)")

    export_stl(sheet, str(stl_path), tolerance=0.2, angular_tolerance=0.2)
    print(f"Exported STL:  {stl_path} ({stl_path.stat().st_size / 1e6:.2f} MB)")

    # Render crisp preview PNG from the exported STL using trimesh + matplotlib
    mesh = trimesh.load(str(stl_path))
    print(f"STL Mesh check: vertices={len(mesh.vertices)}, faces={len(mesh.faces)}, watertight={mesh.is_watertight}")

    fig = plt.figure(figsize=(12, 8), dpi=150, facecolor="#f8fafc")
    ax = fig.add_subplot(111, projection="3d", facecolor="#f8fafc")
    # Downsample faces slightly if huge for fast clean matplotlib render
    tris = mesh.triangles
    if len(tris) > 15000:
        step = max(1, len(tris) // 15000)
        tris = tris[::step]
    poly = Poly3DCollection(tris, facecolor="#94a3b8", edgecolor="#334155", linewidths=0.12, alpha=0.95)
    ax.add_collection3d(poly)
    ax.set_xlim(-30, SHEET_WIDTH_MM + 30)
    ax.set_ylim(-50, SHEET_LENGTH_MM + 50)
    ax.set_zlim(-20, RIB_HEIGHT_MM + 40)
    ax.set_box_aspect((SHEET_WIDTH_MM, SHEET_LENGTH_MM * 0.45, RIB_HEIGHT_MM * 3.0))
    ax.view_init(elev=26, azim=-52)
    ax.set_xlabel("Width: 445 mm (7 V-Ribs)", fontsize=10, labelpad=8)
    ax.set_ylabel("Length: 2000 mm", fontsize=10, labelpad=10)
    ax.set_zlabel("Rib Height: 21 mm", fontsize=10, labelpad=6)
    ax.set_title(
        "445 mm Hy-Rib Permanent Concrete Formwork Mesh (ASTM C847 / BS EN 13658)\n"
        "7 Solid V-Ribs (21 mm Depth, 70 mm Pitch) | 0.45 mm Galvanized Steel | Grout-Keying Mesh Slots",
        fontsize=11, fontweight="bold", color="#0f172a", pad=12,
    )
    fig.text(
        0.5, 0.02,
        "AlliedMesh / HUASEN Factory | Free Metal Lath & Hy-Rib Calculator: alliedmesh.com/metal-lath-calculator/",
        ha="center", fontsize=9, color="#334155",
    )
    plt.tight_layout(rect=[0, 0.04, 1, 1])
    plt.savefig(str(png_path), dpi=150)
    plt.close(fig)
    print(f"Exported PNG:  {png_path} ({png_path.stat().st_size / 1e3:.1f} KB)")


if __name__ == "__main__":
    build_hyrib()
