# Plumbing Design Pro (v1.0.0)

**Professional Sanitary & Water Supply Engineering Software — Windows 10/11 (64-bit) — Offline-First (IPC 2024)**

## Features Implemented & Verified
- **Offline-First SQLite Architecture:** Local database with Foreign Keys (`PRAGMA foreign_keys=ON`), WAL mode, schema migrations, and one-click local backups.
- **Bilingual UI (English LTR & Arabic RTL):** Full runtime language switching (`Ctrl+L`), Dark/Light engineering themes (`Ctrl+T`), collapsible navigation sidebar (`Ctrl+B`), High-DPI/4K support.
- **Pure Decoupled Engineering Engines:**
  - **Module 01:** Project Management (SQLite persistence & backups).
  - **Module 02:** Plumbing Fixture Database (22+ fixture types, bilingual EN/AR, searchable).
  - **Module 03:** DFU Calculator (individual, room, floor, building, bathroom group double-counting check).
  - **Modules 04–06:** Sanitary Drainage Pipe Sizing (1¼"–15"), Slope & Invert Calculator, Vertical Stack Design (independent branch intervals, downstream reduction prevention).
  - **Module 07:** Vent System Design (Individual, Common, Wet, Circuit, Stack, Vent Stack, Relief, Horizontal, AAV, Trap Arm limits).
  - **Module 08:** Manning Hydraulic Calculator (full & partially full circular pipes + live Matplotlib cross-section plot).
  - **Module 09:** Manholes & Invert Levels (depth, cover, drop height, adverse slope & conflict warnings).
  - **Modules 10–11:** WSFU Calculator (independent Cold/Hot/Total) & Hunter Curve (piecewise interpolation within bounds, GPM / L/s / L/min / m³/h).
  - **Modules 12–13:** Water Pipe Sizing & Pressure Drop (`fluids` Darcy-Weisbach, Hazen-Williams, Reynolds, minor losses using **actual internal diameter**).
  - **Modules 14–15:** Booster Pump & Sewage Lift Station (TDH, NPSHa/NPSHr, Hydraulic/Shaft/Motor power, Wet Well working volume, starts/hr + PyQtGraph Pump vs System curve).
  - **Modules 16–17:** Water Tank Sizing & Domestic Hot Water (DHW storage, recovery, heating power, recirculation flow).
  - **Modules 18–19:** Stormwater Runoff (Rational Method) & Grease/Oil/Sand Interceptors.
  - **Module 20:** Central Code Compliance Engine & Report Export (PDF, Excel `.xlsx`, CSV, JSON) + Licensed IPC Table JSON/CSV Importer.
  - **2D Network Designer & CAD:** Interactive `QGraphicsView` canvas, `NetworkX` directed DFU accumulation & cycle detection, `ezdxf` AutoCAD DXF export/import.

## Quick Start (Windows)

```powershell
cd PlumbingDesignPro
python -m pip install -r requirements.txt
python main.py
```

## Running Tests

```powershell
cd PlumbingDesignPro
python -m pytest
```
