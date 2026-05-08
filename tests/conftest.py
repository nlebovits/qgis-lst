"""Shared test fixtures for landsat-lst tests."""

import sys
import tempfile
from pathlib import Path
from unittest.mock import MagicMock

import pytest


def pytest_addoption(parser):
    """Add custom pytest options."""
    parser.addoption(
        "--run-integration",
        action="store_true",
        default=False,
        help="Run integration tests (requires internet connection)",
    )


# Mock QGIS modules before any imports
sys.modules["qgis"] = MagicMock()
sys.modules["qgis.core"] = MagicMock()
sys.modules["qgis.PyQt"] = MagicMock()
sys.modules["qgis.PyQt.QtCore"] = MagicMock()
sys.modules["qgis.PyQt.QtWidgets"] = MagicMock()
sys.modules["qgis.PyQt.QtGui"] = MagicMock()
sys.modules["qgis.utils"] = MagicMock()


@pytest.fixture
def temp_dir():
    """Temporary directory for testing."""
    with tempfile.TemporaryDirectory() as tmpdir:
        yield Path(tmpdir)


@pytest.fixture
def sample_tile_config():
    """Sample tile configuration for testing."""
    return {
        "N40W075": {
            "name": "N40W075",
            "bounds": (-75.0, 40.0, -70.0, 45.0),
            "description": "Philadelphia / New York region",
        },
    }
