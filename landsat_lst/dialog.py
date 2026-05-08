"""Dialog for Landsat LST plugin."""

import os
import tempfile
import webbrowser

import fsspec
import rioxarray  # noqa: F401 - registers .rio accessor on xarray objects
import xarray as xr
from qgis.core import Qgis, QgsMessageLog, QgsProject, QgsRasterLayer
from qgis.PyQt import QtWidgets, uic
from qgis.PyQt.QtCore import QCoreApplication, QThread, pyqtSignal
from qgis.PyQt.QtGui import QIcon

from .config import AVAILABLE_TILES, DATE_RANGE, S3_CONFIG, ZARR_BASE_URL, ZARR_CONFIG

FORM_CLASS, _ = uic.loadUiType(os.path.join(os.path.dirname(__file__), "dialog.ui"))


class DataLoaderThread(QThread):
    """Thread for loading data asynchronously."""

    finished = pyqtSignal(object, str)
    error = pyqtSignal(str, str)

    def __init__(self, load_func, data_type, *args, **kwargs):
        super().__init__()
        self.load_func = load_func
        self.data_type = data_type
        self.args = args
        self.kwargs = kwargs

    def run(self):
        try:
            result = self.load_func(*self.args, **self.kwargs)
            self.finished.emit(result, self.data_type)
        except Exception as e:
            self.error.emit(str(e), self.data_type)


class LandsatLSTDialog(QtWidgets.QDialog, FORM_CLASS):
    """Main dialog for Landsat LST plugin."""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setupUi(self)

        self.loader_threads = []
        self.temp_files = []

        self.progressBar.hide()
        self.lblStatus.hide()

        self.setup_help_button_icons()
        self.init_tile_combo()
        self.init_date_range()

        self.btnLoad.clicked.connect(self.on_load_clicked)
        self.btnDocs.clicked.connect(self.on_docs_clicked)
        self.btnReportBug.clicked.connect(self.on_report_bug_clicked)

    def setup_help_button_icons(self):
        """Configure icons for help buttons using QGIS built-in icons."""
        self.btnDocs.setIcon(QIcon.fromTheme("dialog-information"))
        self.btnReportBug.setIcon(QIcon.fromTheme("tools-report-bug"))

    def init_tile_combo(self):
        """Initialize tile dropdown with available tiles."""
        self.comboTile.clear()
        for tile_id, tile_info in AVAILABLE_TILES.items():
            label = f"{tile_id} - {tile_info['description']}"
            self.comboTile.addItem(label, tile_id)

    def init_date_range(self):
        """Initialize date range inputs."""
        from qgis.PyQt.QtCore import QDate

        start_date = QDate.fromString(DATE_RANGE["start"], "yyyy-MM-dd")
        end_date = QDate.fromString(DATE_RANGE["end"], "yyyy-MM-dd")

        self.dateStart.setDate(start_date)
        self.dateEnd.setDate(end_date)
        self.dateStart.setMinimumDate(start_date)
        self.dateStart.setMaximumDate(end_date)
        self.dateEnd.setMinimumDate(start_date)
        self.dateEnd.setMaximumDate(end_date)

    def update_progress(self, percent, message):
        """Update progress bar and status."""
        self.progressBar.setValue(percent)
        self.lblStatus.setText(message)
        QCoreApplication.processEvents()

    def on_load_clicked(self):
        """Load LST raster layer for selected tile and date range."""
        tile_id = self.comboTile.currentData()
        start_date = self.dateStart.date().toString("yyyy-MM-dd")
        end_date = self.dateEnd.date().toString("yyyy-MM-dd")

        if not tile_id:
            self.lblStatus.setText("Please select a tile")
            self.lblStatus.show()
            return

        self.progressBar.show()
        self.lblStatus.show()
        self.progressBar.setValue(0)
        self.btnLoad.setEnabled(False)

        try:
            self.update_progress(10, "Connecting to Zarr store...")

            # TODO: Implement actual Zarr loading
            # This is where rioxarray will read from the Zarr store
            # and create a temp GeoTIFF for QGIS
            layer = self._load_lst_layer(tile_id, start_date, end_date)

            if layer and layer.isValid():
                QgsProject.instance().addMapLayer(layer)
                self.lblStatus.setText(f"Layer loaded: {layer.name()}")
                QgsMessageLog.logMessage(
                    f"Loaded LST layer: {layer.name()}",
                    "Landsat LST",
                    Qgis.Info,
                )
            else:
                self.lblStatus.setText("Error: Invalid layer created")
                QgsMessageLog.logMessage(
                    "Failed to create valid layer",
                    "Landsat LST",
                    Qgis.Critical,
                )

        except Exception as e:
            self.lblStatus.setText(f"Error: {str(e)}")
            QgsMessageLog.logMessage(
                f"Error loading layer: {str(e)}",
                "Landsat LST",
                Qgis.Critical,
            )

        finally:
            self.progressBar.hide()
            self.btnLoad.setEnabled(True)

    def _load_lst_layer(self, tile_id, start_date, end_date):
        """
        Load LST data from Zarr store and return as QgsRasterLayer.

        Flow:
        1. Connect to Zarr store via fsspec/s3fs (anonymous S3 access)
        2. Open dataset with xarray.open_zarr()
        3. Extract LST variable (currently lst_p50 median composite)
        4. Set spatial dims and CRS for rioxarray
        5. Write to temp GeoTIFF
        6. Load GeoTIFF as QgsRasterLayer

        Args:
            tile_id: Tile identifier (e.g., "N40W075")
            start_date: Start date string (YYYY-MM-DD) — reserved for future use
            end_date: End date string (YYYY-MM-DD) — reserved for future use

        Returns:
            QgsRasterLayer or None
        """
        self.update_progress(20, f"Connecting to {tile_id}...")

        url = f"{ZARR_BASE_URL}/{tile_id}"
        store = fsspec.get_mapper(url, **S3_CONFIG)

        self.update_progress(40, "Opening Zarr dataset...")
        ds = xr.open_zarr(store)

        self.update_progress(60, "Extracting LST data...")
        variable_name = ZARR_CONFIG["variable_name"]
        lst = ds[variable_name]

        lst = lst.rio.set_spatial_dims(x_dim="longitude", y_dim="latitude")
        lst = lst.rio.write_crs(ZARR_CONFIG["crs"])

        self.update_progress(80, "Writing to GeoTIFF...")
        temp_path = tempfile.mktemp(suffix=".tif", prefix=f"lst_{tile_id}_")
        lst.rio.to_raster(temp_path)
        self.temp_files.append(temp_path)

        self.update_progress(90, "Creating QGIS layer...")
        layer_name = f"LST {tile_id} ({start_date} to {end_date})"
        layer = QgsRasterLayer(temp_path, layer_name)

        QgsMessageLog.logMessage(
            f"Loaded {variable_name} from {url}",
            "Landsat LST",
            Qgis.Info,
        )

        self.update_progress(100, "Done")
        return layer

    def on_docs_clicked(self):
        """Open documentation in browser."""
        docs_url = "https://github.com/nlebovits/landsat-lst"
        webbrowser.open(docs_url)
        QgsMessageLog.logMessage(
            f"Opening documentation: {docs_url}",
            "Landsat LST",
            Qgis.Info,
        )

    def on_report_bug_clicked(self):
        """Open GitHub issues page to report a bug."""
        issues_url = "https://github.com/nlebovits/landsat-lst/issues/new"
        webbrowser.open(issues_url)
        QgsMessageLog.logMessage(
            f"Opening bug report page: {issues_url}",
            "Landsat LST",
            Qgis.Info,
        )

    def closeEvent(self, event):
        """Clean up temp files on close."""
        for temp_file in self.temp_files:
            try:
                if os.path.exists(temp_file):
                    os.remove(temp_file)
            except Exception:
                pass
        super().closeEvent(event)
