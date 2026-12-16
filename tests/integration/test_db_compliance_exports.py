"""Integration tests: SQLite DB, Code Importer, Compliance Engine, Exports, and UI Smoke Test."""

import os
from pathlib import Path
from app.cad.dxf_io import export_network_to_dxf, import_dxf_entities
from app.code_engine.compliance import ComplianceEngine
from app.database.code_importer import import_drainage_capacities_json
from app.database.db import DatabaseManager
from app.engineering.drainage.dfu_calculator import calculate_dfu
from app.models.domain import ComplianceStatus, FixtureItemInput, VerificationStatus
from app.reports.exporter import export_results_csv, export_results_excel, export_results_json, export_results_pdf
from app.services.project_service import ProjectService


def test_db_seed_import_and_compliance(tmp_path: Path):
    db_file = tmp_path / "test_pdp.db"
    service = ProjectService(DatabaseManager(db_file))
    fixtures = service.list_fixture_types()
    assert len(fixtures) >= 22

    # Import verified JSON template
    tpl = Path(__file__).resolve().parents[2] / "data" / "code_tables" / "ipc_2024_template.json"
    with service.db.get_session() as session:
        count, tbl = import_drainage_capacities_json(session, tpl)
    assert count == 2
    assert tbl == "Table 710.1(1)"

    # Compliance engine must never mark DEMO_UNVERIFIED as PASS
    r_demo = calculate_dfu(
        [FixtureItemInput(fixture_code="LAVATORY", name_en="Lav", name_ar="مغسلة", quantity=1, dfu=1.0)],
        verification_status=VerificationStatus.DEMO_UNVERIFIED,
    )
    audit = ComplianceEngine().audit_results([r_demo])
    assert audit["overall_status"] == ComplianceStatus.NOT_VERIFIED.value
    assert audit["is_code_compliant"] is False


def test_dxf_and_report_exports(tmp_path: Path):
    nodes = [
        {"uid": "N1", "x": 0.0, "y": 0.0, "elevation_m": 1.0},
        {"uid": "N2", "x": 10.0, "y": 0.0, "elevation_m": 0.8},
    ]
    edges = [{"pipe_id": "P1", "from_node": "N1", "to_node": "N2", "network_kind": "sanitary"}]
    dxf_path = export_network_to_dxf(tmp_path / "net.dxf", nodes, edges)
    parsed = import_dxf_entities(dxf_path)
    assert len(parsed["lines"]) == 1

    from app.cad.plan_evaluator import evaluate_dxf_plan
    ev = evaluate_dxf_plan(dxf_path)
    assert ev["audit_result"].result == 1
    assert len(ev["findings"]) >= 4

    res = calculate_dfu(
        [FixtureItemInput(fixture_code="LAVATORY", name_en="Lav", name_ar="مغسلة", quantity=2, dfu=1.0)],
        verification_status=VerificationStatus.VERIFIED_OFFICIAL,
    )
    proj = {"project_name": "Integration Test Project", "selected_code": "IPC 2024"}
    assert export_results_json(tmp_path / "r.json", proj, [res]).exists()
    assert export_results_csv(tmp_path / "r.csv", [res]).exists()
    assert export_results_excel(tmp_path / "r.xlsx", proj, [res]).exists()
    assert export_results_pdf(tmp_path / "r.pdf", proj, [res]).exists()


def test_ui_main_window_smoke(tmp_path: Path):
    from PySide6.QtWidgets import QApplication
    from app.ui.main_window import MainWindow

    app = QApplication.instance() or QApplication([])
    service = ProjectService(DatabaseManager(tmp_path / "ui_test.db"))
    win = MainWindow(service)
    assert win.stack.count() == 17
    win._toggle_language()
    assert win.translator.lang == "ar"
    win._toggle_theme()
    assert win.dark_mode is False
    app.processEvents()
    win.close()
    win.deleteLater()
    app.processEvents()
