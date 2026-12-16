# Development Roadmap — Plumbing Design Pro

## Completed & Tested in Current Release (v1.0.0)
- [x] Repository & License Audit (`docs/REPOSITORY_AUDIT.md`, `THIRD_PARTY_NOTICES.md`) — Zero GPL/AGPL contamination.
- [x] Software Architecture (`docs/ARCHITECTURE.md`) with strict UI / Engineering / Database separation.
- [x] SQLite Database Schema (27 tables, Foreign Keys, WAL mode, Migrations, Backup).
- [x] Licensed IPC Table CSV/JSON Importer (`app/database/code_importer.py`) with `DEMO_UNVERIFIED` vs `USER_IMPORTED` / `VERIFIED_OFFICIAL` provenance tracking.
- [x] Pint SI-enforced Unit Registry (`app/units/registry.py`) & Bilingual EN/AR RTL Localization (`app/localization/translator.py`).
- [x] Modules 01–20 Core Engineering Calculators & Central Compliance Engine.
- [x] 2D Network Canvas (`QGraphicsView`) + `NetworkX` Sanitary DFU Accumulation & Cycle Detection + `ezdxf` DXF Export/Import.
- [x] Report Exporters: PDF (`ReportLab`), Excel (`OpenPyXL`), CSV, JSON.
- [x] PySide6 Desktop UI (Dark/Light themes, Arabic RTL / English LTR, High-DPI, Matplotlib & PyQtGraph charts).
- [x] Automated Pytest Unit & Integration Test Suite.

## Remaining Tasks (Future Phases)
- [ ] **Phase 5 – Full Simulation Engine Integration:**
  - Integrate `WNTR` + `EPANET 2.2` DLL for Extended Period Simulation (EPS), PRVs, and looped pressurized network solving inside `app/simulation/epanet/`.
  - Integrate `PySWMM` + `EPA SWMM` DLL for dynamic sewer/stormwater routing, surcharge, and flooding inside `app/simulation/swmm/`.
- [ ] **Phase 6 – Advanced BIM & Packaging Verification:**
  - Add `IfcOpenShell` IFC BIM import/export adapter in `app/cad/`.
  - Add Riser Diagram & Longitudinal Profile automatic DXF/PDF generators.
  - Build and test `PlumbingDesignPro.exe` via PyInstaller (`packaging/PlumbingDesignPro.spec`) and `PlumbingDesignPro_Setup.exe` via Inno Setup (`packaging/installer.iss`) on a clean Windows 10/11 VM without Python pre-installed.
  - Expand `data/sample_projects/` with full multi-floor serialized project files for all 9 building scenarios.
