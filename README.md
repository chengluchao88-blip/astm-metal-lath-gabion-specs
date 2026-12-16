# Open Construction Metal Lath, Hy-Rib & Gabion Engineering Specifications (ASTM / BS EN)

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Standards](https://img.shields.io/badge/Standards-ASTM%20C847%20%7C%20BS%20EN%2013658%20%7C%20ASTM%20A975-green.svg)](#included-datasets)
[![DOI](https://img.shields.io/badge/Zenodo%20DOI-10.5281%2Fzenodo.25185481-blue.svg)](https://zenodo.org/records/25185481)

An open-access, machine-readable dataset (JSON & CSV) and lightweight Python engineering formula library covering:
1. **Expanded Metal Lath & Plastering Beads** (`ASTM C847`, `ASTM C1063`, `BS EN 13658-1/-2`)
2. **445 mm High Rib Mesh (Hy-Rib) Permanent Formwork** (`CSI 03 11 00`, `BS 8110` / `EN 13670` construction joint support spacing)
3. **Double-Twist Hexagonal Gabion Boxes & Reno Mattresses** (`ASTM A975`, `EN 10223-3`)
4. **Steel Wire Linear Weight & Welded Wire Mesh Output Formulas**

---

## Interactive Web Calculators (Free, No Login, Embeddable)

- **ASTM C847 Metal Lath, Hy-Rib & 40HQ Container Calculator**: https://alliedmesh.com/metal-lath-calculator/
- **ASTM C847 vs. BS EN 13658 & 445 mm Hy-Rib Spec Guide**: https://alliedmesh.com/astm-c847-bs-en-13658-metal-lath-hy-rib-spec-guide/
- **ASTM C847 40HQ Container Loading Benchmark & 1-Page CAD Submittals**: https://metallathchina.com/astm-c847-metal-lath-40hq-container-loading-benchmark/
- **1-Page Vector PDF Charts (No Watermark)**:
  - [ASTM C847 / BS EN 13658 & 445 mm Hy-Rib Support Spacing Chart (PDF)](https://alliedmesh.com/wp-content/uploads/datasheets/ASTM-C847-Hy-Rib-Support-Spacing-Chart.pdf)
  - [ASTM A975 & EN 10223-3 Gabion Box & Reno Mattress Quick Reference (PDF)](https://hexmeshmachine.com/wp-content/uploads/2026/12/ASTM-A975-Gabion-Reno-Quick-Reference.pdf)
- **Gabion Box Volume, Stone Fill Tonnage & Reno Mattress Calculator**:
  - English: https://hexmeshmachine.com/en/gabion-box-calculator/
  - Español: https://hexmeshmachine.com/es/calculadora-gaviones/
  - Português: https://hexmeshmachine.com/pt/calculadora-gabiao/
- **Steel Wire Weight, Welded Mesh & Gabion Machine Output Calculator**:
  - English: https://jinjuemachinery.com/en/wire-mesh-machine-calculator/
  - Español: https://jinjuemachinery.com/es/calculadora-maquina-malla/
  - Português: https://jinjuemachinery.com/pt/calculadora-maquina-tela/

---

## Included Datasets

| File | Format | Contents |
|---|---|---|
| `data/astm_c847_metal_lath.json` | JSON | ASTM C847 & BS EN 13658 metal lath grades (2.5 / 3.4 / 4.0 lb/yd²), sheet dimensions, bundle weights, and 445 mm Hy-Rib support spacing by pour height |
| `data/astm_a975_gabion_boxes.json` | JSON | Standard ASTM A975 / EN 10223-3 gabion box & Reno mattress dimensions, diaphragm counts, mesh surface area, wire gauges, and typical stone tonnage |
| `data/metal_lath_and_gabion_specs.csv` | CSV | Flat spreadsheet-ready table combining metal lath, Hy-Rib, and gabion box specifications |
| `src/mesh_specs.py` | Python 3 | Zero-dependency calculation helpers for steel wire weight, metal lath takeoff, and gabion stone fill tonnage |

---

## Citation & Open Archive

- **CERN Zenodo Technical Note**: `DOI: 10.5281/zenodo.25185481` (https://zenodo.org/records/25185481)
- **License**: MIT License — free to use, fork, cite, or integrate into commercial and academic engineering software.
