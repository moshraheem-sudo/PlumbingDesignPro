# Repository Audit Report — Plumbing Design Pro

**Date:** 2026-12-02  
**Target Standard:** IPC 2024 (with future extensibility for other IPC editions and Iraqi local codes)  
**Target Platform:** Windows 10/11 64-bit (Offline-First Desktop Application)

---

## 1. Audit Policy & License Compatibility

Plumbing Design Pro is designed as an independent, offline-first engineering desktop application. To avoid copyleft contamination (GPL/AGPL) and copyright ambiguity from unlicensed repositories:
- **Permissive libraries (MIT, BSD-2/3-Clause, PSF, Apache-2.0)** and **weak copyleft dynamic libraries (LGPL-3.0)** are approved for direct integration.
- **GPL / AGPL repositories** are **NOT** linked or copied into the codebase. Where relevant, standard textbook/code engineering equations (e.g., Manning's equation, Darcy-Weisbach, Hazen-Williams) are implemented independently from first principles.
- **Unlicensed repositories** are **NOT** copied.
- **ICC / IPC Copyright:** Official IPC 2024 tables are copyrighted by the International Code Council (ICC). No unverified third-party GitHub JSON/CSV tables are treated as official IPC data. Instead, the application ships with a **schema-validated CSV/JSON Code Table Importer** so engineers can load their licensed IPC 2024 data, alongside clearly labeled **reference/demo sample tables** marked `VERIFICATION_STATUS = DEMO_UNVERIFIED` until verified against an official licensed copy.

---

## 2. Repository-by-Repository Audit

### A. Plumbing Engineering Calculators

| # | Repository | URL | License | Status / Decision | Notes & Architectural Role |
|---|---|---|---|---|---|
| 1 | **Plumb** | `https://github.com/LegacyAI-FloydsLabs/plumb` | No explicit OSI license found in metadata | **Reference Study Only (Not Imported)** | Studied for DFU/WSFU calculator UX and offline workflow patterns. Implemented independently in `app/engineering/drainage/` and `app/engineering/water_supply/`. |
| 2 | **OpenMEP Suite** | `https://github.com/kakarot-oncloud/openmep-suite` | **MIT** | **Design Reference Only** | Contains MEP calculation concepts (drainage, pumps, tanks, hot water, reports). Uses European/Indian standards in several modules — **not** used as IPC 2024 tables per project rules. |
| 3 | **RevitMEPTransparent** | `https://github.com/DaltonGOO/RevitMEPTransparent` | No explicit license file | **Reference Study Only (Not Imported)** | Studied conceptually for Hunter curve, Darcy-Weisbach, Colebrook-White, Reynolds number, and unit-test structure. Equations implemented independently via `fluids` + `scipy` + `pint`. |

### B. Hydraulic Engineering Libraries

| # | Repository | URL | License | Status / Decision | Notes & Architectural Role |
|---|---|---|---|---|---|
| 4 | **Fluids** | `https://github.com/CalebBell/fluids` | **MIT** | **APPROVED — Core Dependency** | Used for Darcy-Weisbach friction factor (`Colebrook` / `Clamond`), Reynolds number, minor/fitting losses (`K_from_f`, `bend_rounded`, etc.), pipe roughness, and hydraulic geometry. |
| 5 | **EngCalcs** | `https://github.com/hawstom/engcalcs` | **GPLv3+** | **REJECTED (GPL License Conflict)** | **Not imported.** Manning's equation for circular partially full pipes and Hazen-Williams are implemented independently from standard open-channel & pipe hydraulics equations in `app/engineering/hydraulics/`. |

### C. Water Network Simulation

| # | Repository | URL | License | Status / Decision | Notes & Architectural Role |
|---|---|---|---|---|---|
| 6 | **EPANET 2.2** | `https://github.com/OpenWaterAnalytics/EPANET` | **MIT** (OWA) / Public Domain (EPA) | **APPROVED (Phase 5 Engine)** | Industry-standard pressurized water distribution solver (pipe flow, node pressure, head loss, pump curves, PRVs, tanks, EPS). |
| 7 | **WNTR** | `https://github.com/USEPA/WNTR` | **Revised BSD (3-Clause)** | **APPROVED (Phase 5 Wrapper)** | Python interface to EPANET engine for water network simulation and resilience analysis. |

### D. Sewer and Stormwater Simulation

| # | Repository | URL | License | Status / Decision | Notes & Architectural Role |
|---|---|---|---|---|---|
| 8 | **EPA SWMM** | `https://github.com/USEPA/Stormwater-Management-Model` | **Public Domain (US Gov)** | **APPROVED (Phase 5 Engine)** | Gravity sewer, stormwater, hydraulic profiles, manholes, surcharge, flooding, lift stations. |
| 9 | **PySWMM** | `https://github.com/pyswmm/pyswmm` | **BSD-2-Clause** | **APPROVED (Phase 5 Wrapper)** | Python wrapper for EPA SWMM. |
| 10 | **PySewer** | `https://github.com/ddspot/pysewer` | **GPLv3-modified-UFZ** | **REJECTED (GPL License Conflict)** | **Not imported.** Network routing and elevation analysis are implemented independently using `networkx` (BSD-3-Clause). |
| 11 | **SWMM Sewer Builder** | `https://github.com/marcoBudso/Sewer_Builder_SWMM` | Unspecified (QGIS plugin context, typically GPL) | **REJECTED (License Uncertainty)** | **Not imported.** Manhole invert & longitudinal profile logic implemented independently in `app/engineering/drainage/manholes.py`. |

### E. Pumps and Hot Water

| # | Repository | URL | License | Status / Decision | Notes & Architectural Role |
|---|---|---|---|---|---|
| 12 | **PumpSizer** | `https://github.com/aks498-cmyk/pumpsizer` | No explicit license file | **Reference Study Only (Not Imported)** | Pump curve, system curve, operating point, TDH, NPSHa/NPSHr, series/parallel, VFD affinity laws implemented independently using `numpy`/`scipy`. |
| 13 | **EcosizerEngine** | `https://github.com/EcotopeResearch/EcosizerEngine` | No explicit license file | **Reference Study Only (Not Imported)** | DHW demand, storage, recovery rate, and recirculation thermal loss implemented independently from ASHRAE/IPC fundamentals. |

### F. CAD, BIM and Network Graphs

| # | Repository | URL | License | Status / Decision | Notes & Architectural Role |
|---|---|---|---|---|---|
| 14 | **NetworkX** | `https://github.com/networkx/networkx` | **BSD-3-Clause** | **APPROVED — Core Dependency** | Directed graph modeling for sanitary DFU accumulation, cycle/orphan detection, and undirected/directed topology for water networks. |
| 15 | **ezdxf** | `https://github.com/mozman/ezdxf` | **MIT** | **APPROVED — Core Dependency** | DXF import/export (layers, blocks, text, coordinates, engineering labels). |
| 16 | **IfcOpenShell** | `https://github.com/IfcOpenShell/IfcOpenShell` | **LGPL-3.0-or-later** | **APPROVED (Optional Phase 6 BIM)** | Optional dynamic dependency for IFC BIM import/export. |
| 17 | **Giswater** | `https://github.com/Giswater` | **GPL-3.0** | **REJECTED (GPL License Conflict)** | **Not imported.** Studied conceptually for asset/node-edge data modeling; our SQLite schema is independently designed. |

### G. User Interface, Units, and Reporting

| # | Repository | URL | License | Status / Decision | Notes & Architectural Role |
|---|---|---|---|---|---|
| 18 | **Qt for Python (PySide6)** | `https://github.com/pyside/pyside-setup` | **LGPL-3.0** | **APPROVED — Core UI** | Desktop GUI framework with full High-DPI, 4K, Light/Dark themes, and native RTL (`Qt.RightToLeft`) support. |
| 19 | **PyQtGraph** | `https://github.com/pyqtgraph/pyqtgraph` | **MIT** | **APPROVED — Interactive Plots** | High-performance interactive engineering charts (pump curves, system curves, hydraulic profiles). |
| 20 | **PyInstaller** | `https://github.com/pyinstaller/pyinstaller` | **GPLv2 with Bootloader Exception** | **APPROVED — Build Tool** | Standard Windows `.exe` bundler; the bootloader exception permits bundling non-GPL applications. |
| 21 | **Matplotlib** | `https://github.com/matplotlib/matplotlib` | **PSF-based (BSD-compatible)** | **APPROVED — Exportable Charts** | Publication-quality PNG/PDF engineering figures (pipe cross-sections, longitudinal profiles, pump curves). |
| 22 | **Pint** | `https://github.com/hgrecco/pint` | **BSD-3-Clause** | **APPROVED — Core Units** | Dimensional analysis and Metric/Imperial conversions with internal SI enforcement. |

---

## 3. Summary of License Hygiene

- **Zero GPL/AGPL code** is copied or linked into Plumbing Design Pro.
- All core scientific, hydraulic, UI, CAD, and reporting dependencies use **MIT, BSD, PSF, or LGPL-3.0** licenses.
- All engineering equations not covered by `fluids` are implemented cleanly from standard engineering textbooks and IPC 2024 specifications with full unit tests and validation documentation.
