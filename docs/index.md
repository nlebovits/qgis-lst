# Landsat LST

QGIS plugin to load Landsat Land Surface Temperature data from cloud-optimized Zarr stores.

## What does it do?

Loads LST data from [Source.Coop](https://source.coop/nlebovits/landsat-lst-test) and displays it as raster layers in QGIS. Uses rioxarray for efficient spatial subsetting without downloading entire datasets.

## Features

- **Cloud-native access**: Read directly from Zarr stores on S3
- **Spatial subsetting**: Clip to current map extent
- **Temporal queries**: Select date ranges
- **QGIS 3.28+ support**: Works on older versions via temp GeoTIFF conversion

## Quick Start

1. [Install the plugin](installation.md)
2. Open **Plugins → Landsat LST**
3. Select a tile and date range
4. Click **Load Layer**

## Data Source

Sample data is available at:
```
s3://us-west-2.opendata.source.coop/nlebovits/landsat-lst-test/sample.zarr/
```

Available tiles:

- **N40W075** - Philadelphia / New York region (40-45°N, 75-70°W)
- **N45W075** - Montreal / Vermont region (45-50°N, 75-70°W)
