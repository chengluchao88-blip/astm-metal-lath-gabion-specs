"""
Open-source engineering formulas for ASTM C847 Metal Lath, Steel Wire,
and ASTM A975 / EN 10223-3 Gabion Retaining Walls.
License: MIT
"""
import math

def steel_wire_kg_per_m(diameter_mm: float, density_g_cm3: float = 7.85) -> float:
    return round((math.pi / 4.0) * (diameter_mm ** 2) * density_g_cm3 / 1000.0, 5)

def metal_lath_takeoff(area_sqft: float, grade_lb_per_yd2: float = 3.4, waste_pct: float = 10.0, sheet_sqft: float = 18.0) -> dict:
    gross_sqft = area_sqft * (1.0 + waste_pct / 100.0)
    sheets = math.ceil(gross_sqft / sheet_sqft)
    bundles = math.ceil(sheets / 10.0)
    weight_lb = (sheets * sheet_sqft / 9.0) * grade_lb_per_yd2
    return {"gross_area_sqft": round(gross_sqft, 1), "sheets": sheets, "bundles": bundles, "total_weight_lb": round(weight_lb, 1), "total_weight_kg": round(weight_lb * 0.453592, 1)}

def gabion_wall_estimate(length_m: float = 2.0, width_m: float = 1.0, height_m: float = 1.0, qty: int = 25, solid_rock_t_m3: float = 2.65, void_ratio_pct: float = 32.0, mesh_kg_m2: float = 1.65) -> dict:
    vol_tot = length_m * width_m * height_m * qty
    bulk_density = solid_rock_t_m3 * (1.0 - void_ratio_pct / 100.0)
    stone_mt = vol_tot * bulk_density
    diaphragms = max(0, int(math.floor(length_m - 0.01)))
    mesh_per_box = 2.0 * (length_m * width_m + length_m * height_m + width_m * height_m) + diaphragms * (width_m * height_m)
    mesh_total_m2 = mesh_per_box * qty
    wire_total_kg = mesh_total_m2 * mesh_kg_m2 * 1.08
    return {"total_volume_m3": round(vol_tot, 2), "bulk_rock_density_t_m3": round(bulk_density, 2), "stone_fill_metric_tons": round(stone_mt, 2), "mesh_area_per_box_m2": round(mesh_per_box, 2), "total_mesh_area_m2": round(mesh_total_m2, 2), "total_mesh_and_lacing_kg": round(wire_total_kg, 1)}
