# Installation

## Requirements

- QGIS 3.28 or later
- Python packages: xarray, rioxarray, fsspec, s3fs, zarr

## Install Dependencies

Open the QGIS Python console (Plugins → Python Console) and run:

```python
import subprocess, sys
subprocess.check_call([
    sys.executable, '-m', 'pip', 'install',
    'xarray', 'rioxarray', 'fsspec', 's3fs', 'zarr'
])
```

Restart QGIS after installation.

## Install Plugin

### From ZIP (recommended during development)

1. Download the latest release ZIP from [Releases](https://github.com/nlebovits/landsat-lst/releases)
2. In QGIS: **Plugins → Manage and Install Plugins → Install from ZIP**
3. Select the downloaded ZIP file
4. The plugin appears under **Plugins → Landsat LST**

### From QGIS Plugin Repository (coming soon)

Once published:

1. Open QGIS
2. Go to **Plugins → Manage and Install Plugins**
3. In the **All** tab, search for "Landsat LST"
4. Click **Install Plugin**

## Verify Installation

1. Open **Plugins → Landsat LST**
2. If you see the plugin dialog, installation was successful
3. If you see an error about missing dependencies, run the pip install command above
