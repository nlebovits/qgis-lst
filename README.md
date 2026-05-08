# Landsat LST QGIS Plugin

QGIS plugin to load Landsat-derived Land Surface Temperature (LST) data from cloud-optimized Zarr stores on [Source.Coop](https://source.coop/nlebovits/landsat-lst-test).

[![License](https://img.shields.io/badge/License-Apache%202.0-blue.svg)](https://opensource.org/licenses/Apache-2.0)

## Status

**Work in Progress** - This plugin is under active development.

## Features

- Load LST raster data from Zarr stores without downloading entire datasets
- Select geographic tiles and date ranges
- Automatic spatial subsetting to current map extent
- Uses rioxarray for efficient cloud-native data access

## Installation

**Requirements:**
- QGIS 3.28 or later
- Python packages: xarray, rioxarray, fsspec, s3fs, zarr

**Install dependencies in QGIS Python console:**

```python
import subprocess, sys
subprocess.check_call([
    sys.executable, '-m', 'pip', 'install',
    'xarray', 'rioxarray', 'fsspec', 's3fs', 'zarr'
])
```

Then restart QGIS.

**Install plugin:**

1. Download the latest release ZIP from [Releases](https://github.com/nlebovits/landsat-lst/releases)
2. In QGIS: Plugins → Manage and Install Plugins → Install from ZIP
3. Select the downloaded ZIP file
4. The plugin appears under Plugins → Landsat LST

## Usage

1. Open the plugin: Plugins → Landsat LST
2. Select a tile from the dropdown
3. Choose a date range
4. Click "Load Layer"

The plugin will:
1. Connect to the Zarr store on Source.Coop
2. Read the spatial subset using rioxarray
3. Write a temporary GeoTIFF
4. Load as a QGIS raster layer

## Data Source

Sample Zarr store location:
```
s3://us-west-2.opendata.source.coop/nlebovits/landsat-lst-test/sample.zarr/
```

Available tiles:
- `N40W075` - Philadelphia / New York region (40-45°N, 75-70°W)
- `N45W075` - Montreal / Vermont region (45-50°N, 75-70°W)

## Development

```bash
# Clone the repository
git clone https://github.com/nlebovits/landsat-lst.git
cd landsat-lst

# Create virtual environment
python -m venv .venv
source .venv/bin/activate

# Install development dependencies
pip install -r requirements-dev.txt

# Install pre-commit hooks
pre-commit install

# Run tests
pytest tests/ -v

# Run linting
ruff check .
ruff format .
```

## Architecture

```
Zarr on Source.Coop → rioxarray spatial subset → temp GeoTIFF → QGIS raster layer
```

This approach works on older QGIS versions (3.28 LTS) that don't have native GDAL Zarr support.

## License

Apache 2.0 - See [LICENSE](LICENSE) for details.

## Author

Nissim Lebovits - [nlebovits@pm.me](mailto:nlebovits@pm.me)

## Related

- [Issue #15](https://github.com/nlebovits/landsat-lst/issues/15) - Validate Zarr consumption path with QGIS plugin
