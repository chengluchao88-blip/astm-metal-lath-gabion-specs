# Open Construction Metal Lath, Hy-Rib & Gabion Engineering Specifications (ASTM / BS EN)

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Standards](https://img.shields.io/badge/Standards-ASTM%20C847%20%7C%20BS%20EN%2013658%20%7C%20ASTM%20A975-green.svg)](#included-datasets)
[![Zenodo DOI](https://img.shields.io/badge/Zenodo%20DOI-10.5281%2Fzenodo.25185481-blue.svg)](https://zenodo.org/records/25185481)
[![Figshare DOI](https://img.shields.io/badge/Figshare%20DOI-10.6084%2Fm9.figshare.35439013-purple.svg)](https://doi.org/10.6084/m9.figshare.35439013)

An open-access, machine-readable dataset (JSON & CSV) and lightweight Python engineering formula library covering:
1. **Expanded Metal Lath & Plastering Beads** (`ASTM C847`, `ASTM C1063`, `BS EN 13658-1/-2`)
2. **445 mm High Rib Mesh (Hy-Rib) Permanent Formwork** (`CSI 03 11 00`, `BS 8110` / `EN 13670` construction joint support spacing)
3. **Double-Twist Hexagonal Gabion Boxes & Reno Mattresses** (`ASTM A975`, `EN 10223-3`)
4. **Steel Wire Linear Weight & Welded Wire Mesh Output Formulas**

Maintained as an open public engineering resource for structural engineers, civil/geotechnical estimators, BIM/CAD tool builders, and construction specifiers.

---

## Interactive Web Calculators (Free, No Login, Embeddable)

If you prefer a browser UI or want to embed a live widget on your engineering blog or estimator page:

- **ASTM C847 Metal Lath, Hy-Rib & 40HQ Container Calculator**: https://alliedmesh.com/metal-lath-calculator/
- **ASTM C847 vs. BS EN 13658 & 445 mm Hy-Rib Spec Guide**: https://alliedmesh.com/astm-c847-bs-en-13658-metal-lath-hy-rib-spec-guide/
- **ASTM C847 40HQ Container Loading Benchmark & 1-Page CAD Submittals**: https://metallathchina.com/astm-c847-metal-lath-40hq-container-loading-benchmark/
- **Gabion Box Volume, Stone Fill Tonnage & Reno Mattress Calculator**:
  - English: https://hexmeshmachine.com/en/gabion-box-calculator/
  - Español: https://hexmeshmachine.com/es/calculadora-gaviones/
  - Português: https://hexmeshmachine.com/pt/calculadora-gabiao/
- **Steel Wire Weight, Welded Mesh & Gabion Machine Output Calculator**:
  - English: https://jinjuemachinery.com/en/wire-mesh-machine-calculator/
  - Español: https://jinjuemachinery.com/es/calculadora-maquina-malla/
  - Português: https://jinjuemachinery.com/pt/calculadora-maquina-tela/

---

## Included Datasets & Parametric 3D CAD Models

| File | Format | Contents |
|---|---|---|
| `data/astm_c847_metal_lath.json` | JSON | ASTM C847 & BS EN 13658 metal lath grades (2.5 / 3.4 / 4.0 lb/yd²), sheet dimensions, bundle weights, and 445 mm Hy-Rib support spacing by pour height |
| `data/astm_a975_gabion_boxes.json` | JSON | Standard ASTM A975 / EN 10223-3 gabion box & Reno mattress dimensions, diaphragm counts, mesh surface area, wire gauges, and typical stone tonnage |
| `data/metal_lath_and_gabion_specs.csv` | CSV | Flat spreadsheet-ready table combining metal lath, Hy-Rib, and gabion box specifications |
| `src/mesh_specs.py` | Python 3 | Zero-dependency calculation helpers for steel wire weight, metal lath takeoff, and gabion stone fill tonnage |
| `cad-3d/ASTM-A975-Gabion-Box-2x1x1m.step.zip` / `.stl` | STEP AP214 (ZIP) / STL | Parametric 1:1 scale 2000 × 1000 × 1000 mm double-twist hexagonal mesh gabion box (80×100 mm opening, Ø2.7 mm mesh wire, Ø3.4 mm selvedge, center diaphragm) |
| `cad-3d/ASTM-C847-Hy-Rib-445mm-Formwork.step` / `.stl` | STEP AP214 / STL | Parametric 1:1 scale 445 × 2000 mm Hy-Rib permanent formwork sheet (7 solid 21 mm V-ribs at 70 mm pitch, 0.45 mm galvanized steel, 588 grout-keying slots) |
| `cad-3d/build_gabion_2x1x1m.py` & `build_hyrib_445mm.py` | Python (build123d) | Reproducible open-source parametric CAD generator scripts |

### 3D CAD Engineering Previews

| ASTM A975 2×1×1m Gabion Box | 445 mm Hy-Rib Formwork Sheet |
|---|---|
| ![ASTM A975 2x1x1m Gabion Box](cad-3d/ASTM-A975-Gabion-Box-2x1x1m-preview.png) | ![445 mm Hy-Rib Formwork](cad-3d/ASTM-C847-Hy-Rib-445mm-Formwork-preview.png) |

---

## Quick Start (Python)

```python
from src.mesh_specs import (
    steel_wire_kg_per_m,
    metal_lath_takeoff,
    gabion_wall_estimate,
)

# 1. Steel wire linear weight (4.0 mm carbon steel)
print(steel_wire_kg_per_m(4.0))  # 0.0986 kg/m

# 2. ASTM C847 3.4 lb/yd² Diamond Mesh Lath takeoff for 1,200 sq ft (10% lap/waste)
print(metal_lath_takeoff(area_sqft=1200, grade_lb_per_yd2=3.4, waste_pct=10))

# 3. Gabion retaining wall (25 boxes of 2x1x1 m, granite 2.65 t/m³, 32% void ratio)
print(gabion_wall_estimate(length_m=2.0, width_m=1.0, height_m=1.0, qty=25))
```

---

## Citation & Open Archive

- **CERN Zenodo Technical Note**: `DOI: 10.5281/zenodo.25185481` ([https://zenodo.org/records/25185481](https://zenodo.org/records/25185481))
- **Figshare Open Dataset & 1-Page PDF Charts**: `DOI: 10.6084/m9.figshare.35439013` ([https://doi.org/10.6084/m9.figshare.35439013](https://doi.org/10.6084/m9.figshare.35439013))
- **Kaggle Public Dataset**: [astm-c847-metal-lath-and-astm-a975-gabion-specs](https://www.kaggle.com/datasets/alliedmeshgc/astm-c847-metal-lath-and-astm-a975-gabion-specs)
- **License**: MIT License — free to use, fork, cite, or integrate into commercial and academic engineering software.
