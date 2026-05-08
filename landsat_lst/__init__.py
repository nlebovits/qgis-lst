def classFactory(iface):
    from .plugin import LandsatLSTPlugin

    return LandsatLSTPlugin(iface)
