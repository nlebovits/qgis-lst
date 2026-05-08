import os

from qgis.PyQt.QtGui import QIcon
from qgis.PyQt.QtWidgets import QAction, QMessageBox

REQUIRED_PACKAGES = ["xarray", "rioxarray", "fsspec", "s3fs", "zarr"]


def check_dependencies():
    """Check that required packages are installed."""
    missing = []
    for pkg in REQUIRED_PACKAGES:
        try:
            __import__(pkg)
        except ImportError:
            missing.append(pkg)

    if missing:
        return False, missing
    return True, []


class LandsatLSTPlugin:
    def __init__(self, iface):
        self.iface = iface
        self.dialog = None
        self.action = None

    def initGui(self):
        """Initialize the plugin GUI."""
        icon_path = os.path.join(os.path.dirname(__file__), "icon.png")
        self.action = QAction(QIcon(icon_path), "Landsat LST", self.iface.mainWindow())
        self.action.triggered.connect(self.run)
        self.action.setStatusTip("Load Landsat Land Surface Temperature data")

        self.iface.addToolBarIcon(self.action)
        self.iface.addPluginToMenu("&Landsat LST", self.action)

    def unload(self):
        """Remove the plugin menu item and icon."""
        self.iface.removePluginMenu("&Landsat LST", self.action)
        self.iface.removeToolBarIcon(self.action)

    def run(self):
        """Show the dialog."""
        deps_ok, missing = check_dependencies()
        if not deps_ok:
            missing_str = ", ".join(missing)
            msg = (
                f"<b>Missing required packages: {missing_str}</b><br><br>"
                f"This plugin requires xarray, rioxarray, fsspec, s3fs, and zarr.<br><br>"
                f"<b>To install, run in QGIS Python console:</b><br>"
                f"<code>import subprocess, sys<br>"
                f"subprocess.check_call([sys.executable, '-m', 'pip', 'install', "
                f"'xarray', 'rioxarray', 'fsspec', 's3fs', 'zarr'])</code><br><br>"
                f"<b>Then restart QGIS.</b>"
            )
            QMessageBox.critical(
                self.iface.mainWindow(),
                "Landsat LST - Missing Dependencies",
                msg,
            )
            return

        # Lazy import to avoid loading dialog until dependencies are confirmed
        from .dialog import LandsatLSTDialog

        if self.dialog is None:
            self.dialog = LandsatLSTDialog()

        self.dialog.show()
        self.dialog.raise_()
        self.dialog.activateWindow()
