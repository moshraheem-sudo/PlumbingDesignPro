# Engineering Validation Report — Plumbing Design Pro

> **Disclaimer:** Passing software unit and integration tests verifies mathematical implementation and software behavior against reference formulas; it does **not** constitute official engineering certification or regulatory approval. Licensed engineers must verify all inputs, local authority requirements, and licensed IPC 2024 code tables before signing off on final designs.

## Validation Methodology

| Module | Independent Reference | Test File | Status |
|---|---|---|---|
| **Manning Open Channel** | Closed-form circular full-pipe formula $Q = \frac{1}{n} \frac{\pi D^2}{4} (\frac{D}{4})^{2/3} S^{1/2}$ & half-full $V_{half} = V_{full}$ property | `tests/unit/test_hydraulics_and_water.py` | Verified |
| **Hazen-Williams** | Analytical formula $h_f = 10.67 L Q^{1.852} / (C^{1.852} D^{4.87})$ | `tests/unit/test_hydraulics_and_water.py` | Verified |
| **Darcy-Weisbach & Reynolds** | `fluids.friction.friction_factor` (Colebrook/Clamond) using actual ID | `tests/unit/test_hydraulics_and_water.py` | Verified |
| **Water Sizing (Actual ID)** | Continuity $V = Q / (\pi D_{id}^2 / 4) \le V_{max}$ | `tests/unit/test_hydraulics_and_water.py` | Verified |
| **DFU & Drainage Sizing** | Branch vs Building Drain separation, downstream reduction check, double-counting warning | `tests/unit/test_units_and_dfu.py`, `test_drainage_and_vents.py` | Verified |
| **WSFU & Hunter Curve** | Independent Cold/Hot/Total WSFU, strict `[0, 3000]` domain bound | `tests/unit/test_hydraulics_and_water.py` | Verified |
| **Pumps, Tanks, DHW, Storm** | First-principles energy/mass/rational equations | `tests/unit/test_mechanical_and_network.py` | Verified |
| **Compliance Engine** | Enforces `NOT_VERIFIED` on `DEMO_UNVERIFIED` code tables | `tests/integration/test_db_compliance_exports.py` | Verified |
