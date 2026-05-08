"""Vulture whitelist - false positives for QGIS plugin code.

Vulture detects "dead" code but doesn't understand QGIS plugin context.
These identifiers are used by QGIS at runtime.

Format: use attributes of _ (underscore) to indicate used names.
"""

# Placeholder object for whitelist
_ = type("_", (), {})()

# === QGIS Plugin Entry Points ===
_.classFactory  # __init__.py - plugin entry point
_.initGui  # plugin.py - GUI initialization by QGIS
_.unload  # plugin.py - plugin unload by QGIS

# === QGIS Plugin Lifecycle ===
_.iface  # Main QGIS interface passed to plugin
_.run  # Executed when user clicks plugin button

# === PyQt Signals ===
_.finished  # QThread.finished signal
_.progress  # Custom progress signal
_.error  # Custom error signal

# === Test Fixtures ===
_.temp_dir  # conftest.py fixture
_.sample_tile_config  # conftest.py fixture

# === pytest hooks ===
_.pytest_addoption  # conftest.py - adds CLI options
