"""Configuration for Landsat LST Zarr data access."""

# Base S3 URL for the Zarr store on Source.Coop
ZARR_BASE_URL = "s3://us-west-2.opendata.source.coop/nlebovits/landsat-lst-test/sample.zarr"

# Available tiles in the sample dataset
# Format: tile_id -> bounding box (west, south, east, north) in EPSG:4326
AVAILABLE_TILES = {
    "N40W075": {
        "name": "N40W075",
        "bounds": (-75.0, 40.0, -70.0, 45.0),
        "description": "Philadelphia / New York region",
    },
    "N45W075": {
        "name": "N45W075",
        "bounds": (-75.0, 45.0, -70.0, 50.0),
        "description": "Montreal / Vermont region",
    },
}

# S3 access configuration (anonymous access for public data)
S3_CONFIG = {
    "anon": True,
    "client_kwargs": {"region_name": "us-west-2"},
}

# Zarr dataset configuration
ZARR_CONFIG = {
    "variable_name": "lst_p50",  # Median LST composite
    "crs": "EPSG:4326",
    "chunk_size": (500, 500),
    "nodata_value": -9999,
}

# Date range for sample data
DATE_RANGE = {
    "start": "2020-01-01",
    "end": "2020-12-31",
}
