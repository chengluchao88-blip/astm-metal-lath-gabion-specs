"""
Parametric 3D CAD Generator: ASTM A975 / EN 10223-3 Standard 2x1x1m Gabion Box
Author: Golden Continent Engineering Team / AlliedMesh (Est. 1985)
Outputs:
  - ASTM-A975-Gabion-Box-2x1x1m.step  (AP214 B-Rep Assembly)
  - ASTM-A975-Gabion-Box-2x1x1m.stl   (Watertight 3D Mesh)
  - ASTM-A975-Gabion-Box-2x1x1m-preview.png (Isometric Engineering Render)
"""
import math
import os
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Line3DCollection

from build123d import (
    Compound,
    Solid,
    Plane,
    Vector,
    export_step,
    export_stl,
)

# === Parametric Engineering Variables (mm) ===
LENGTH_MM = 2000.0        # Standard 2.0 m gabion length
WIDTH_MM = 1000.0         # Standard 1.0 m gabion width
HEIGHT_MM = 1000.0        # Standard 1.0 m gabion height (2.0 m^3 total)
DIAPHRAGM_X_MM = 1000.0   # Center partition diaphragm at X = 1.0 m

SELVEDGE_DIA_MM = 3.4     # Heavy selvedge perimeter wire diameter (ASTM A975)
MESH_WIRE_DIA_MM = 2.7    # Standard galvanized double-twist mesh wire diameter

HEX_PITCH_U_MM = 80.0     # Nominal 80 mm opening width
HEX_PITCH_V_MM = 100.0    # Nominal 100 mm opening height
TWIST_LEN_MM = 30.0       # Double-twist vertical joint length

OUT_DIR = Path(r"D:\Codex\seo-geo-audit\cad-models")
OUT_DIR.mkdir(parents=True, exist_ok=True)


def make_wire_solid(p1, p2, diameter):
    """Create an exact OpenCASCADE B-Rep cylinder between 3D points p1 and p2."""
    dx = p2[0] - p1[0]
    dy = p2[1] - p1[1]
    dz = p2[2] - p1[2]
    length = math.sqrt(dx * dx + dy * dy + dz * dz)
    if length < 1e-4:
        return None
    plane = Plane(origin=Vector(p1[0], p1[1], p1[2]), z_dir=Vector(dx / length, dy / length, dz / length))
    return Solid.make_cylinder(radius=diameter / 2.0, height=length, plane=plane)


def generate_hex_panel_segments(u_len, v_len, pitch_u=HEX_PITCH_U_MM, pitch_v=HEX_PITCH_V_MM, twist_len=TWIST_LEN_MM):
    """
    Generate 2D (u, v) line segments for a realistic double-twist hexagonal mesh panel
    bounded cleanly inside [0, u_len] x [0, v_len].
    """
    segs = []
    half_u = pitch_u / 2.0
    diag_v = (pitch_v - twist_len) / 2.0

    def clamp_pt(u, v):
        return (max(0.0, min(u_len, u)), max(0.0, min(v_len, v)))

    def add_seg(a, b):
        a = clamp_pt(*a)
        b = clamp_pt(*b)
        if math.hypot(b[0] - a[0], b[1] - a[1]) > 1.0:
            segs.append((a, b))

    n_rows = int(math.ceil(v_len / pitch_v)) + 1
    n_cols = int(math.ceil(u_len / pitch_u)) + 1

    for row in range(n_rows):
        v0 = row * pitch_v
        v_twist_end = v0 + twist_len
        v_next = v0 + pitch_v
        u_offset = half_u if (row % 2 == 1) else 0.0

        for col in range(-1, n_cols + 1):
            u = col * pitch_u + u_offset
            # Vertical double-twist joint
            if 0.0 <= u <= u_len and v0 < v_len:
                add_seg((u, v0), (u, v_twist_end))
            # Upper-left and upper-right diagonal legs meeting next row's twist
            if v_twist_end < v_len:
                u_left = u - half_u
                u_right = u + half_u
                v_mid = v_twist_end + diag_v
                if (0.0 <= u <= u_len) or (0.0 <= u_left <= u_len):
                    add_seg((u, v_twist_end), (u_left, v_mid))
                if (0.0 <= u <= u_len) or (0.0 <= u_right <= u_len):
                    add_seg((u, v_twist_end), (u_right, v_mid))
                # Connect from mid-row twist down to v_next if needed
                if v_mid < v_len and 0.0 <= u_left <= u_len:
                    add_seg((u_left, v_mid), (u_left, min(v_mid + twist_len, v_next)))
                if v_mid < v_len and 0.0 <= u_right <= u_len:
                    add_seg((u_right, v_mid), (u_right, min(v_mid + twist_len, v_next)))

    # Deduplicate overlapping segments rounded to 0.1 mm
    unique = {}
    for a, b in segs:
        k1 = (round(a[0], 1), round(a[1], 1))
        k2 = (round(b[0], 1), round(b[1], 1))
        if k1 == k2:
            continue
        key = (k1, k2) if k1 < k2 else (k2, k1)
        unique[key] = (a, b)
    return list(unique.values())


def map_panel_to_3d(segs_2d, origin, u_vec, v_vec):
    """Map 2D panel segments into 3D world coordinates."""
    out = []
    ox, oy, oz = origin
    ux, uy, uz = u_vec
    vx, vy, vz = v_vec
    for (u1, v1), (u2, v2) in segs_2d:
        p1 = (ox + u1 * ux + v1 * vx, oy + u1 * uy + v1 * vy, oz + u1 * uz + v1 * vz)
        p2 = (ox + u2 * ux + v2 * vx, oy + u2 * uy + v2 * vy, oz + u2 * uz + v2 * vz)
        out.append((p1, p2))
    return out


def build_gabion():
    L, W, H = LENGTH_MM, WIDTH_MM, HEIGHT_MM
    DX = DIAPHRAGM_X_MM

    # 1. Heavy Selvedge Wire Perimeter Frame (12 outer box edges + 4 center diaphragm edges)
    selvedge_edges = [
        # Bottom rectangle (Z=0)
        ((0, 0, 0), (L, 0, 0)),
        ((L, 0, 0), (L, W, 0)),
        ((L, W, 0), (0, W, 0)),
        ((0, W, 0), (0, 0, 0)),
        # Top rectangle (Z=H)
        ((0, 0, H), (L, 0, H)),
        ((L, 0, H), (L, W, H)),
        ((L, W, H), (0, W, H)),
        ((0, W, H), (0, 0, H)),
        # 4 Vertical corners
        ((0, 0, 0), (0, 0, H)),
        ((L, 0, 0), (L, 0, H)),
        ((L, W, 0), (L, W, H)),
        ((0, W, 0), (0, W, H)),
        # Center diaphragm perimeter frame (X=DX)
        ((DX, 0, 0), (DX, W, 0)),
        ((DX, 0, H), (DX, W, H)),
        ((DX, 0, 0), (DX, 0, H)),
        ((DX, W, 0), (DX, W, H)),
    ]

    # 2. Hexagonal Double-Twist Mesh Panels
    hex_2x1 = generate_hex_panel_segments(L, H)
    hex_1x1 = generate_hex_panel_segments(W, H)

    panel_specs = [
        ("Base_Panel",       hex_2x1, (0, 0, 0),  (1, 0, 0), (0, 1, 0)),
        ("Top_Lid_Panel",    hex_2x1, (0, 0, H),  (1, 0, 0), (0, 1, 0)),
        ("Front_Panel",      hex_2x1, (0, 0, 0),  (1, 0, 0), (0, 0, 1)),
        ("Back_Panel",       hex_2x1, (0, W, 0),  (1, 0, 0), (0, 0, 1)),
        ("Left_End_Panel",   hex_1x1, (0, 0, 0),  (0, 1, 0), (0, 0, 1)),
        ("Right_End_Panel",  hex_1x1, (L, 0, 0),  (0, 1, 0), (0, 0, 1)),
        ("Center_Diaphragm", hex_1x1, (DX, 0, 0), (0, 1, 0), (0, 0, 1)),
    ]

    selvedge_solids = [make_wire_solid(a, b, SELVEDGE_DIA_MM) for a, b in selvedge_edges]
    selvedge_solids = [s for s in selvedge_solids if s is not None]
    selvedge_comp = Compound(children=selvedge_solids, label="Selvedge_Frame_3.4mm")

    mesh_3d_all = []
    panel_compounds = [selvedge_comp]
    total_wire_segs = len(selvedge_edges)

    for name, segs_2d, origin, u_vec, v_vec in panel_specs:
        segs_3d = map_panel_to_3d(segs_2d, origin, u_vec, v_vec)
        mesh_3d_all.extend(segs_3d)
        solids = [make_wire_solid(a, b, MESH_WIRE_DIA_MM) for a, b in segs_3d]
        solids = [s for s in solids if s is not None]
        total_wire_segs += len(solids)
        panel_compounds.append(Compound(children=solids, label=name))

    gabion_assembly = Compound(children=panel_compounds, label="ASTM_A975_Gabion_Box_2x1x1m")
    bb = gabion_assembly.bounding_box()
    print(f"Gabion BBox (mm): X=[{bb.min.X:.1f}, {bb.max.X:.1f}], Y=[{bb.min.Y:.1f}, {bb.max.Y:.1f}], Z=[{bb.min.Z:.1f}, {bb.max.Z:.1f}]")
    print(f"Total B-Rep wire solids: {total_wire_segs}")

    step_path = OUT_DIR / "ASTM-A975-Gabion-Box-2x1x1m.step"
    stl_path = OUT_DIR / "ASTM-A975-Gabion-Box-2x1x1m.stl"
    png_path = OUT_DIR / "ASTM-A975-Gabion-Box-2x1x1m-preview.png"

    export_step(gabion_assembly, str(step_path))
    print(f"Exported STEP: {step_path} ({step_path.stat().st_size / 1e6:.2f} MB)")

    export_stl(gabion_assembly, str(stl_path), tolerance=1.2, angular_tolerance=0.6)
    print(f"Exported STL:  {stl_path} ({stl_path.stat().st_size / 1e6:.2f} MB)")

    # Render crisp isometric preview PNG for GrabCAD / Thingiverse / Printables cover image
    fig = plt.figure(figsize=(12, 8), dpi=150, facecolor="#f8fafc")
    ax = fig.add_subplot(111, projection="3d", facecolor="#f8fafc")
    mesh_lc = Line3DCollection(mesh_3d_all, colors="#475569", linewidths=0.55, alpha=0.82)
    selv_lc = Line3DCollection(selvedge_edges, colors="#0f172a", linewidths=2.2, alpha=1.0)
    ax.add_collection3d(mesh_lc)
    ax.add_collection3d(selv_lc)
    ax.set_xlim(-100, L + 100)
    ax.set_ylim(-100, W + 100)
    ax.set_zlim(-100, H + 100)
    ax.set_box_aspect((L + 200, W + 200, H + 200))
    ax.view_init(elev=22, azim=-48)
    ax.set_xlabel("Length (mm)", fontsize=10, labelpad=10)
    ax.set_ylabel("Width (mm)", fontsize=10, labelpad=8)
    ax.set_zlabel("Height (mm)", fontsize=10, labelpad=8)
    ax.set_title(
        "ASTM A975 / EN 10223-3 Standard Gabion Box — 2000 × 1000 × 1000 mm\n"
        "80×100 mm Double-Twist Hexagonal Mesh (Ø2.7 mm) | Ø3.4 mm Selvedge | Center Diaphragm",
        fontsize=11, fontweight="bold", color="#0f172a", pad=12,
    )
    fig.text(
        0.5, 0.02,
        "Golden Continent Engineering Team | Free Gabion Calculator: hexmeshmachine.com/en/gabion-box-calculator/",
        ha="center", fontsize=9, color="#334155",
    )
    plt.tight_layout(rect=[0, 0.04, 1, 1])
    plt.savefig(str(png_path), dpi=150)
    plt.close(fig)
    print(f"Exported PNG:  {png_path} ({png_path.stat().st_size / 1e3:.1f} KB)")


if __name__ == "__main__":
    build_gabion()
