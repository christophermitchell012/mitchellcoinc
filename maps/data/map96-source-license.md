# Map 96 source, calculation, and reuse notes

## Scope

Map 96 compares five county-level race-and-Hispanic-origin categories from the U.S. Census Bureau's 2020–2024 American Community Survey five-year table B03002. The dated same-origin snapshot contains 3,222 counties or county equivalents in the 50 states, District of Columbia, and Puerto Rico.

## Official source files

- ACS table B03002: `https://www2.census.gov/programs-surveys/acs/summary_file/2024/table-based-SF/data/5YRData/acsdt5y2024-b03002.dat`
- 2024 county cartographic boundaries, 1:20,000,000: `https://www2.census.gov/geo/tiger/GENZ2024/shp/cb_2024_us_county_20m.zip`
- Table-variable definitions: `https://api.census.gov/data/2024/acs/acs5/groups/B03002.json`
- ACS data release: `https://www.census.gov/programs-surveys/acs/news/data-releases/2024/release.html`
- Census Hispanic-origin guidance: `https://www.census.gov/acs/www/about/why-we-ask-each-question/ethnicity/`
- Census data terms: `https://www.census.gov/data/developers/about/terms-of-service.html`

The B03002 table and variable definitions were retrieved anonymously on 2026-12-02. The boundary-file checksum was verified for Map 91 on 2026-11-27, and Map 96 reuses the unchanged normalized geometry carried forward through Map 95. SHA-256 checksums:

- B03002 table: `ef1a9310905393bf477820de8edb2935c1e9bdb356be65b5ee5fb6fceda911c1`
- Boundary ZIP: `c9a54fd95422436b8822e0b070a45a9bc3de08eb13f943cdba66e7a9c2a135ff`
- Variable definitions: `775fc3f28b5c949af5b4a51c6778caf8f95b8df99e39560652ebb53c2870fded`

U.S. Census Bureau data are public-domain U.S. government works. OpenStreetMap basemap tiles are credited on the map and remain subject to OpenStreetMap's copyright and Open Database License terms.

## Categories and calculation

B03002_001E is the total-population estimate. The map displays:

- B03002_012E: Hispanic or Latino, of any race.
- B03002_003E: not Hispanic or Latino, White alone.
- B03002_004E: not Hispanic or Latino, Black or African American alone.
- B03002_006E: not Hispanic or Latino, Asian alone.
- B03002_009E: not Hispanic or Latino, two or more races.

These five displayed categories do not overlap, but they are not every category published in B03002. Each displayed share is the source count divided by B03002_001E, multiplied by 100, and rounded to one decimal place. No ranking, interpolation, imputation, forecast, biological inference, individual inference, or eligibility calculation is applied. Margins of error are not displayed.

`maps/scripts/map96_build_snapshot.py` joins B03002 to the same official 2024 generalized county geometry used by Map 95, validates counts, shares and geometry, emits canonical JSON, and creates deterministic gzip bytes with `mtime=0`.

## Definitions and limits

Race and Hispanic origin are separate concepts in the federal statistical system. People who identify as Hispanic or Latino may be of any race. The categories reflect self-identification and social definitions; they are not biological, anthropological, or genetic classifications.

The ACS values are survey estimates based on data collected from 2020 through 2024, not current headcounts or individual records. County values hide differences within counties and among identities, ages, neighborhoods, household types and other characteristics. Because margins of error are not displayed, small differences should not be treated as precise rankings. Generalized shapes are not legal boundaries.

The snapshot makes no runtime government-data or proprietary GIS-service request and requires no authentication.
