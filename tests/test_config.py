"""Tests for config module."""


class TestConfig:
    """Tests for configuration values."""

    def test_zarr_base_url_defined(self):
        """ZARR_BASE_URL should be defined."""
        from landsat_lst.config import ZARR_BASE_URL

        assert ZARR_BASE_URL is not None
        assert ZARR_BASE_URL.startswith("s3://")

    def test_available_tiles_not_empty(self):
        """AVAILABLE_TILES should contain at least one tile."""
        from landsat_lst.config import AVAILABLE_TILES

        assert len(AVAILABLE_TILES) > 0

    def test_tile_has_required_fields(self):
        """Each tile should have name, bounds, and description."""
        from landsat_lst.config import AVAILABLE_TILES

        for _tile_id, tile_info in AVAILABLE_TILES.items():
            assert "name" in tile_info
            assert "bounds" in tile_info
            assert "description" in tile_info
            assert len(tile_info["bounds"]) == 4

    def test_s3_config_has_anon(self):
        """S3_CONFIG should specify anonymous access."""
        from landsat_lst.config import S3_CONFIG

        assert "anon" in S3_CONFIG
        assert S3_CONFIG["anon"] is True

    def test_zarr_config_has_variable_name(self):
        """ZARR_CONFIG should specify variable name."""
        from landsat_lst.config import ZARR_CONFIG

        assert "variable_name" in ZARR_CONFIG
        assert ZARR_CONFIG["variable_name"] == "lst_p50"

    def test_date_range_valid(self):
        """DATE_RANGE should have valid start and end dates."""
        from landsat_lst.config import DATE_RANGE

        assert "start" in DATE_RANGE
        assert "end" in DATE_RANGE
        assert DATE_RANGE["start"] < DATE_RANGE["end"]
