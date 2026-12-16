# Software Architecture Document — Plumbing Design Pro

## 1. Architectural Principles

1. **Strict Separation of Concerns:**
   - `app/engineering/`: Pure Python engineering calculation engines. Zero Qt/UI imports, zero direct SQLite queries. Accepts Pydantic input models / SI values and returns structured, auditable calculation results.
   - `app/code_engine/`: Central IPC 2024 (and future Iraqi/IPC editions) compliance engine. Evaluates calculation results against database-stored code tables and rules, returning `PASS`, `FAIL`, `WARNING`, `NOT_VERIFIED`, or `NOT_APPLICABLE` with full equation, intermediate values, code section, table reference, and assumptions.
   - `app/database/`: SQLAlchemy ORM + SQLite schema + migrations + seed/import services. Code tables are data-driven and updatable without altering calculation code.
   - `app/services/`: Application orchestration layer connecting database persistence, engineering engines, code compliance, and UI controllers.
   - `app/ui/`: PySide6 desktop interface (MVVM/MVP-style separation). Supports Light/Dark themes, Arabic (RTL) & English (LTR), High-DPI/4K, and keyboard shortcuts.
   - `app/units/`: `Pint`-backed unit registry enforcing **SI units internally** (`m`, `m/s`, `m³/s`, `Pa`, `kg/m³`, `K`) while converting seamlessly for Metric (`mm`, `L/s`, `kPa`, `m`) and Imperial (`in`, `ft`, `GPM`, `psi`) display.

2. **Code Compliance & Data Integrity:**
   - Every fixture, code table, and rule carries `code_edition`, `code_section`, `table_number`, and `verification_status` (`VERIFIED_OFFICIAL`, `USER_IMPORTED`, `DEMO_UNVERIFIED`).
   - The Compliance Engine **never** emits `Code Compliant` / `PASS` when underlying code table data is marked `DEMO_UNVERIFIED` or missing required inputs — it reports `NOT_VERIFIED` or `WARNING` with explicit provenance.
   - No fixed conversion between DFU and L/s or between WSFU and GPM.
   - Hydraulic calculations always use **actual internal diameter (ID)** from the pipe material catalog, never nominal diameter.

3. **Offline-First & Local Persistence:**
   - All project files, SQLite databases, backups, and exports remain strictly local on the user's machine. Zero telemetry or external network calls.

---

## 2. Package Structure

```
PlumbingDesignPro/
├── main.py                     # Application entry point (High-DPI, localization, DB init)
├── pyproject.toml              # Project metadata & pytest config
├── requirements.txt            # Pinned Python dependencies
├── app/
│   ├── core/                   # Config, logging, exceptions, undo/redo command stack
│   ├── units/                  # Pint UnitRegistry & SI <-> Metric/Imperial converters
│   ├── localization/           # Bilingual EN/AR strings & RTL layout helpers
│   ├── database/               # SQLAlchemy engine, models, migrations, code table importer
│   ├── models/                 # Pydantic domain schemas & auditable result models
│   ├── engineering/            # Pure engineering engines (zero UI dependency)
│   │   ├── drainage/           # DFU, drainage sizing, slope, vertical stacks, manholes
│   │   ├── vents/              # Individual, common, wet, circuit, stack, relief, AAV
│   │   ├── hydraulics/         # Manning (partial/full), Hazen-Williams, Darcy-Weisbach, minor losses
│   │   ├── water_supply/       # WSFU, Hunter Curve, water pipe sizing, pressure drop
│   │   ├── pumps/              # Booster pumps & sewage lift stations
│   │   ├── tanks/              # Water storage tanks
│   │   ├── hot_water/          # DHW demand, storage, recovery, recirculation
│   │   ├── stormwater/         # Rational method, roof drains, downpipes
│   │   └── interceptors/       # Grease, oil, sand/sediment interceptors
│   ├── code_engine/            # Central compliance verifier & audit trail builder
│   ├── network/                # NetworkX directed drainage & pressurized water graph solver
│   ├── simulation/             # EPANET/WNTR & SWMM/PySWMM adapters
│   ├── cad/                    # ezdxf DXF import/export & layer/block mapping
│   ├── reports/                # PDF (ReportLab, Arabic RTL support), Excel, CSV, JSON, PNG
│   ├── services/               # Project service, calculation service, export service
│   └── ui/                     # PySide6 main window, sidebar, workspaces, network canvas, charts
├── data/
│   ├── code_tables/            # JSON/CSV code table templates & import schemas
│   ├── pipe_materials/         # PPR, PP-RCT, HDPE, PVC, CPVC, PEX, Copper, SS, GI dimensions
│   └── sample_projects/        # 9 sample projects (clearly marked DEMO/SAMPLE)
├── tests/
│   ├── unit/                   # Pure engineering & unit conversion tests
│   ├── integration/            # DB + Code Engine + Services + Report export tests
│   └── validation/             # Independent textbook & IPC reference validation tests
└── docs/                       # Audit, architecture, engineering validation, user manual
```
