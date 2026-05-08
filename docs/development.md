# Development

## Setup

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
```

## Running Tests

```bash
# Run all tests
.venv/bin/pytest tests/ -v

# With coverage
.venv/bin/pytest tests/ --cov=. --cov-report=term-missing

# Specific test file
.venv/bin/pytest tests/test_config.py -v
```

## Linting

```bash
# Run all pre-commit hooks
.venv/bin/pre-commit run --all-files

# Just ruff
ruff check .
ruff format .
```

## Project Structure

```
landsat-lst/
├── landsat_lst/           # Plugin package
│   ├── __init__.py        # Plugin entry point
│   ├── plugin.py          # Main plugin class
│   ├── dialog.py          # UI logic
│   ├── dialog.ui          # Qt Designer UI file
│   ├── config.py          # Configuration
│   ├── metadata.txt       # QGIS plugin metadata
│   └── icon.png           # Plugin icon
├── tests/                 # Test suite
├── docs/                  # Documentation
├── .github/workflows/     # CI/CD
├── requirements.txt       # Runtime dependencies
├── requirements-dev.txt   # Development dependencies
├── pyproject.toml         # Tool configuration
└── CLAUDE.md              # AI assistant instructions
```

## Release Process

1. Update version in `landsat_lst/metadata.txt`
2. Update `docs/CHANGELOG.md`
3. Commit changes
4. Create tag: `git tag -a v0.X.Y -m "Release description"`
5. Push: `git push && git push origin v0.X.Y`
6. CI automatically publishes to QGIS plugin repository

## Architecture

```
Zarr on Source.Coop
        ↓
    fsspec/s3fs (S3 access)
        ↓
    xarray.open_zarr()
        ↓
    rioxarray spatial subset
        ↓
    temp GeoTIFF
        ↓
    QgsRasterLayer
```

This approach ensures compatibility with QGIS 3.28 LTS which lacks native GDAL Zarr support.
