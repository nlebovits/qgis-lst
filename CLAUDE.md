# Landsat LST QGIS Plugin - Instructions for Claude

## Fundamental Rules

1. **Language**: English for all documentation, commits, comments, messages
2. **Testing**: ALWAYS use `.venv/bin/pytest` (NEVER `pytest` directly)
3. **Linting**: ALWAYS use `.venv/bin/pre-commit` (NEVER `pre-commit` directly)
4. **Commits**: Descriptive messages in English, conventional format

## Plugin Architecture

### Data Flow
```
plugin.py → dialog.py → rioxarray → Zarr (Source.Coop)
                            ↓
                      temp GeoTIFF → QGIS raster layer
```

### Key Files
- `metadata.txt`: Plugin version control (update before release)
- `config.py`: Zarr URLs, tile configuration, S3 settings
- `dialog.py`: UI interactions and data loading logic
- `plugin.py`: QGIS plugin entry point

### Design Decisions
- **Zarr via rioxarray**: Cloud-native access without full downloads
- **Temp GeoTIFF**: Compatibility with older QGIS versions (no native Zarr)
- **S3 anonymous access**: Public data on Source.Coop

## Essential Commands

### Testing
```bash
# Run all tests
.venv/bin/pytest tests/ -v

# With coverage
.venv/bin/pytest tests/ --cov=. --cov-report=term-missing

# Specific test
.venv/bin/pytest tests/test_config.py -v
```

### Linting and Formatting
```bash
# Check and fix code
.venv/bin/pre-commit run --all-files

# Only staged files
.venv/bin/pre-commit run
```

## Release Process

1. Update version in `metadata.txt`
2. Create tag: `git tag -a v0.X.Y -m "Release description"`
3. Push: `git push && git push origin v0.X.Y`
4. CI automatically publishes to QGIS plugin repository

## Common Issues

### Plugin doesn't load in QGIS
Check: View → Panels → Log Messages

### Missing dependencies
Install in QGIS Python console:
```python
import subprocess, sys
subprocess.check_call([
    sys.executable, '-m', 'pip', 'install',
    'xarray', 'rioxarray', 'fsspec', 's3fs', 'zarr'
])
```

### S3 access errors
Verify anonymous access works:
```python
import fsspec
store = fsspec.get_mapper(
    "s3://us-west-2.opendata.source.coop/nlebovits/landsat-lst-test/sample.zarr/N40W075",
    anon=True
)
```

## Code Conventions

```python
# Variables and functions: snake_case
def load_lst_layer(tile_id, start_date, end_date):
    temp_path = create_temp_geotiff()

# Constants: UPPER_CASE
ZARR_BASE_URL = "s3://..."

# Classes: PascalCase
class LandsatLSTDialog:

# Imports: standard → third-party → local
import os
import tempfile

import xarray as xr
import rioxarray

from .config import AVAILABLE_TILES
```

## TODO: Implementation Tasks

The following need implementation (currently stubs):

1. **dialog.py `_load_lst_layer()`**: 
   - Connect to Zarr via fsspec/s3fs
   - Open with xarray.open_zarr()
   - Subset by tile and date range
   - Write to temp GeoTIFF with rioxarray
   - Return QgsRasterLayer

2. **Tests**: Update test suite for new architecture

## Resources

- **Repository**: https://github.com/nlebovits/landsat-lst
- **Sample Data**: s3://us-west-2.opendata.source.coop/nlebovits/landsat-lst-test/sample.zarr/
- **Issue #15**: Validation ticket for QGIS plugin approach
