# Changelog

## [0.1.0] - 2026-05-08

### Added
- Initial plugin structure based on censo-argentino-qgis template
- Configuration for Zarr store access on Source.Coop
- Basic dialog UI with tile and date range selection
- TODO stubs for rioxarray Zarr loading implementation
- CI/CD workflows for testing and release
- Documentation site structure

### Architecture
- Plugin flow: Zarr → rioxarray → temp GeoTIFF → QGIS raster layer
- S3 anonymous access to Source.Coop public data
- Compatibility target: QGIS 3.28 LTS

### Tiles Available
- N40W075 - Philadelphia / New York region
- N45W075 - Montreal / Vermont region

### TODO
- Implement `_load_lst_layer()` with actual rioxarray Zarr reading
- Add integration tests with sample Zarr data
- Complete dependency validation
