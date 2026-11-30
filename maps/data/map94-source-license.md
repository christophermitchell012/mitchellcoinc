# Map 94 source, calculation, and reuse notes

## Scope

Map 94 compares county-level estimates for the population age 65 and over and age 85 and over from the U.S. Census Bureau's 2020–2024 American Community Survey five-year table B01001. The dated same-origin snapshot contains 3,222 counties or county equivalents in the 50 states, District of Columbia, and Puerto Rico.

## Official source files

- ACS table B01001: `https://www2.census.gov/programs-surveys/acs/summary_file/2024/table-based-SF/data/5YRData/acsdt5y2024-b01001.dat`
- 2024 county cartographic boundaries, 1:20,000,000: `https://www2.census.gov/geo/tiger/GENZ2024/shp/cb_2024_us_county_20m.zip`
- Table-variable definitions: `https://api.census.gov/data/2024/acs/acs5/groups/B01001.json`
- ACS data release: `https://www.census.gov/programs-surveys/acs/news/data-releases/2024/release.html`
- Census older-population guidance: `https://www.census.gov/topics/population/older-aging/about.html`
- Census data terms: `https://www.census.gov/data/developers/about/terms-of-service.html`

The B01001 table and variable definitions were retrieved anonymously on 2026-11-30. The boundary-file checksum was verified for Map 91 on 2026-11-27, and Map 94 reuses the unchanged normalized geometry carried forward through Map 93. SHA-256 checksums:

- B01001 table: `1637b18a96881b81e050df1cd3d5ac38a33208b9b69b40e1dbeb3c4e13718f0e`
- Boundary ZIP: `c9a54fd95422436b8822e0b070a45a9bc3de08eb13f943cdba66e7a9c2a135ff`
- Variable definitions: `0f0422e346fdd3369363f040127fe61a3e35a47215755bcd300615bbfc7abcc6`

U.S. Census Bureau data are public-domain U.S. government works. OpenStreetMap basemap tiles are credited on the map and remain subject to OpenStreetMap's copyright and Open Database License terms.

## Calculation

Field B01001_001E is the total-population estimate. The age-65-and-over count is the sum of the six published male age categories B01001_020E through B01001_025E and the six corresponding female categories B01001_044E through B01001_049E. The age-85-and-over count is B01001_025E plus B01001_049E. Each share is its derived count divided by B01001_001E and multiplied by 100, rounded to one decimal place. No ranking, interpolation, imputation, forecast, individual inference, or eligibility calculation is applied. Margins of error are not displayed.

`maps/scripts/map94_build_snapshot.py` joins B01001 to the same official 2024 generalized county geometry used by Map 93, validates counts, shares and geometry, emits canonical JSON, and creates deterministic gzip bytes with `mtime=0`.

## Limits

The ACS values are survey estimates based on data collected from 2020 through 2024, not current headcounts. Age 65 and over is a demographic age group, not a measure of retirement, disability, health, life expectancy, care need, income, benefit eligibility, or individual status. County values hide differences within broad age groups and among neighborhoods and population groups. Because margins of error are not displayed, small differences should not be treated as precise rankings. Generalized shapes are not legal boundaries.

The snapshot makes no runtime government-data or proprietary GIS-service request and requires no authentication.
