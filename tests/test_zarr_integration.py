"""Integration tests for Zarr loading pipeline."""

import os
import tempfile

import fsspec
import pytest
import rioxarray  # noqa: F401
import xarray as xr

from landsat_lst.config import S3_CONFIG, ZARR_BASE_URL, ZARR_CONFIG


@pytest.fixture
def sample_tile_url():
    """Return URL for sample tile N40W075."""
    return f"{ZARR_BASE_URL}/N40W075"


class TestZarrLoading:
    """Test Zarr loading from Source.Coop."""

    @pytest.mark.integration
    def test_can_connect_to_zarr_store(self, sample_tile_url):
        """Should connect to S3 Zarr store anonymously."""
        store = fsspec.get_mapper(sample_tile_url, **S3_CONFIG)
        assert store is not None

    @pytest.mark.integration
    def test_can_open_zarr_dataset(self, sample_tile_url):
        """Should open Zarr as xarray Dataset."""
        store = fsspec.get_mapper(sample_tile_url, **S3_CONFIG)
        ds = xr.open_zarr(store)

        assert ds is not None
        assert "latitude" in ds.coords
        assert "longitude" in ds.coords

    @pytest.mark.integration
    def test_dataset_has_expected_variable(self, sample_tile_url):
        """Dataset should contain the configured LST variable."""
        store = fsspec.get_mapper(sample_tile_url, **S3_CONFIG)
        ds = xr.open_zarr(store)

        variable_name = ZARR_CONFIG["variable_name"]
        assert variable_name in ds.data_vars

    @pytest.mark.integration
    def test_can_write_to_geotiff(self, sample_tile_url):
        """Should convert Zarr data to GeoTIFF via rioxarray."""
        store = fsspec.get_mapper(sample_tile_url, **S3_CONFIG)
        ds = xr.open_zarr(store)

        variable_name = ZARR_CONFIG["variable_name"]
        lst = ds[variable_name]

        lst = lst.rio.set_spatial_dims(x_dim="longitude", y_dim="latitude")
        lst = lst.rio.write_crs(ZARR_CONFIG["crs"])

        with tempfile.NamedTemporaryFile(suffix=".tif", delete=False) as f:
            temp_path = f.name

        try:
            lst.rio.to_raster(temp_path)
            assert os.path.exists(temp_path)
            assert os.path.getsize(temp_path) > 0
        finally:
            if os.path.exists(temp_path):
                os.remove(temp_path)
