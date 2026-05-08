# Usage

## Loading LST Data

1. Open **Plugins → Landsat LST**
2. Select a tile from the dropdown
3. Choose a date range using the date pickers
4. Optionally check "Clip to current map extent"
5. Click **Load Layer**

The plugin will:

1. Connect to the Zarr store on Source.Coop
2. Read the spatial subset using rioxarray
3. Write a temporary GeoTIFF
4. Load as a QGIS raster layer

## Available Tiles

| Tile ID | Region | Bounds |
|---------|--------|--------|
| N40W075 | Philadelphia / New York | 40-45°N, 75-70°W |
| N45W075 | Montreal / Vermont | 45-50°N, 75-70°W |

## Tips

### Save Layers Permanently

Layers loaded by the plugin are temporary. To save:

1. Right-click the layer in the Layers panel
2. Select **Make Permanent**
3. Choose a location and format (GeoTIFF recommended)

### Performance

- First load may take 10-30 seconds depending on network
- Spatial subsetting significantly reduces data transfer
- Date range filtering reduces temporal data loaded

## Troubleshooting

### Plugin doesn't load

Check **View → Panels → Log Messages** for error details.

### Missing dependencies

Run in QGIS Python console:

```python
import subprocess, sys
subprocess.check_call([
    sys.executable, '-m', 'pip', 'install',
    'xarray', 'rioxarray', 'fsspec', 's3fs', 'zarr'
])
```

### S3 connection errors

Verify your network allows S3 access. The plugin uses anonymous access to public data.
