"""Plumbing Design Pro — Application Entry Point."""

from __future__ import annotations

import sys
from PySide6.QtCore import Qt
from PySide6.QtWidgets import QApplication

from app.core.logging_config import setup_logging
from app.database.db import DatabaseManager
from app.services.project_service import ProjectService
from app.ui.main_window import MainWindow


def main() -> int:
    logger = setup_logging()
    logger.info("Starting Plumbing Design Pro v1.0.0 (Offline-First)")

    QApplication.setHighDpiScaleFactorRoundingPolicy(
        Qt.HighDpiScaleFactorRoundingPolicy.PassThrough
    )
    app = QApplication(sys.argv)
    app.setApplicationName("Plumbing Design Pro")
    app.setApplicationVersion("1.0.0")

    db_manager = DatabaseManager()
    service = ProjectService(db_manager)

    window = MainWindow(service)
    window.show()
    return app.exec()


if __name__ == "__main__":
    sys.exit(main())
