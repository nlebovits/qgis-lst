"""Tests for plugin module."""

from unittest.mock import MagicMock, patch


class TestCheckDependencies:
    """Tests for dependency checking."""

    def test_check_dependencies_all_present(self):
        """Should return True when all dependencies are installed."""
        with patch.dict(
            "sys.modules",
            {
                "xarray": MagicMock(),
                "rioxarray": MagicMock(),
                "fsspec": MagicMock(),
                "s3fs": MagicMock(),
            },
        ):
            from landsat_lst.plugin import check_dependencies

            ok, missing = check_dependencies()
            assert ok is True
            assert missing == []

    def test_required_packages_list(self):
        """REQUIRED_PACKAGES should list the expected dependencies."""
        from landsat_lst.plugin import REQUIRED_PACKAGES

        assert "xarray" in REQUIRED_PACKAGES
        assert "rioxarray" in REQUIRED_PACKAGES
        assert "fsspec" in REQUIRED_PACKAGES
        assert "s3fs" in REQUIRED_PACKAGES
        assert "zarr" in REQUIRED_PACKAGES


class TestLandsatLSTPlugin:
    """Tests for main plugin class."""

    def test_plugin_init(self):
        """Plugin should initialize with iface."""
        from landsat_lst.plugin import LandsatLSTPlugin

        mock_iface = MagicMock()
        plugin = LandsatLSTPlugin(mock_iface)

        assert plugin.iface == mock_iface
        assert plugin.dialog is None
        assert plugin.action is None

    def test_plugin_has_required_methods(self):
        """Plugin should have initGui, unload, and run methods."""
        from landsat_lst.plugin import LandsatLSTPlugin

        mock_iface = MagicMock()
        plugin = LandsatLSTPlugin(mock_iface)

        assert hasattr(plugin, "initGui")
        assert hasattr(plugin, "unload")
        assert hasattr(plugin, "run")
        assert callable(plugin.initGui)
        assert callable(plugin.unload)
        assert callable(plugin.run)
