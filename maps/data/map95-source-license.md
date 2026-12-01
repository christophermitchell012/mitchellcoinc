# Map 95 source, calculation, and reuse notes

## Scope

Map 95 compares county-level estimates for the foreign-born population and citizenship status from the U.S. Census Bureau's 2020–2024 American Community Survey five-year table B05002. The dated same-origin snapshot contains 3,222 counties or county equivalents in the 50 states, District of Columbia, and Puerto Rico.

## Official source files

- ACS table B05002: `https://www2.census.gov/programs-surveys/acs/summary_file/2024/table-based-SF/data/5YRData/acsdt5y2024-b05002.dat`
- 2024 county cartographic boundaries, 1:20,000,000: `https://www2.census.gov/geo/tiger/GENZ2024/shp/cb_2024_us_county_20m.zip`
- Table-variable definitions: `https://api.census.gov/data/2024/acs/acs5/groups/B05002.json`
- ACS data release: `https://www.census.gov/programs-surveys/acs/news/data-releases/2024/release.html`
- Census foreign-born ACS guidance: `https://www.census.gov/topics/population/foreign-born/data/tables/acs-tables.html`
- Census data terms: `https://www.census.gov/data/developers/about/terms-of-service.html`

The B05002 table and variable definitions were retrieved anonymously on 2026-12-01. The boundary-file checksum was verified for Map 91 on 2026-11-27, and Map 95 reuses the unchanged normalized geometry carried forward through Map 94. SHA-256 checksums:

- B05002 table: `7c97161f6a299ba213b54acad4fc869bd993f438ca70287a61d5b857d98ba295`
- Boundary ZIP: `c9a54fd95422436b8822e0b070a45a9bc3de08eb13f943cdba66e7a9c2a135ff`
- Variable definitions: `40dd1ea2cf5fc534db54bd6a06c4721e8508c1dc657d7f7b2f956c45c72fa607`

U.S. Census Bureau data are public-domain U.S. government works. OpenStreetMap basemap tiles are credited on the map and remain subject to OpenStreetMap's copyright and Open Database License terms.

## Calculation

Field B05002_001E is the total-population estimate. B05002_013E is the foreign-born population; B05002_014E is the naturalized U.S.-citizen subset; and B05002_021E is the not-a-U.S.-citizen subset. Foreign-born share is B05002_013E divided by B05002_001E. Naturalized and not-a-citizen shares use B05002_013E as their denominator. Shares are multiplied by 100 and rounded to one decimal place.

`maps/scripts/map95_build_snapshot.py` joins B05002 to the same official 2024 generalized county geometry used by Map 94, validates counts, citizenship-category sums, shares and geometry, emits canonical JSON, and creates deterministic gzip bytes with `mtime=0`. No ranking, interpolation, imputation, forecast, individual inference, immigration-status inference, or eligibility calculation is applied. Margins of error are not displayed.

## Definitions and limits

The Census Bureau defines the foreign-born population as people who were not U.S. citizens at birth. The table's “not a U.S. citizen” response category does not distinguish immigration classifications and must not be interpreted as undocumented status, lawful presence, visa status, deportability, or eligibility.

The ACS values are survey estimates based on data collected from 2020 through 2024, not current headcounts. County values hide differences within counties and among origin, age, race, ethnicity, language, income, household and neighborhood groups. Because margins of error are not displayed, small differences should not be treated as precise rankings. Generalized shapes are not legal boundaries.

The snapshot makes no runtime government-data or proprietary GIS-service request and requires no authentication.
