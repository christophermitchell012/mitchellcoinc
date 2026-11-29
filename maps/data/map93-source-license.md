# Map 93 source, calculation, and reuse notes

## Scope

Map 93 compares county-level civilian veteran counts, veteran shares, and published count uncertainty from the U.S. Census Bureau's 2020–2024 American Community Survey five-year table B21001. The dated same-origin snapshot contains 3,222 counties or county equivalents in the 50 states, District of Columbia, and Puerto Rico.

## Official source files

- ACS table B21001: `https://www2.census.gov/programs-surveys/acs/summary_file/2024/table-based-SF/data/5YRData/acsdt5y2024-b21001.dat`
- 2024 county cartographic boundaries, 1:20,000,000: `https://www2.census.gov/geo/tiger/GENZ2024/shp/cb_2024_us_county_20m.zip`
- Table-variable definitions: `https://api.census.gov/data/2024/acs/acs5/groups/B21001.json`
- ACS data release: `https://www.census.gov/programs-surveys/acs/news/data-releases/2024/release.html`
- ACS veteran-status guidance: `https://www.census.gov/content/dam/Census/topics/population/veterans/guidance/acs-topic-information-veterans.pdf`
- ACS margin-of-error guidance: `https://www.census.gov/programs-surveys/acs/guidance/training-presentations/acs-moe.html`
- Census data terms: `https://www.census.gov/data/developers/about/terms-of-service.html`

The B21001 table and variable definitions were retrieved on 2026-11-29. The boundary file checksum was verified for Map 91 on 2026-11-27, and Map 93 reuses the unchanged normalized geometry. SHA-256 checksums:

- B21001 table: `fd9787b05a24038dadaa5d4ed232fa0ae7384434dc8cd2a48dc23ed14f3b425b`
- Boundary ZIP: `c9a54fd95422436b8822e0b070a45a9bc3de08eb13f943cdba66e7a9c2a135ff`
- Variable definitions: `c541420228c89654c6fece812f86ce8cc99a20d61af25dc7bc98b6d1bbb5616a`

U.S. Census Bureau data are public-domain U.S. government works. OpenStreetMap basemap tiles are credited on the map and remain subject to OpenStreetMap's copyright and Open Database License terms.

## Calculation

Field B21001_001E is the civilian population age 18 and over. B21001_002E is the civilian veteran count, and B21001_002M is its published 90% margin of error. Veteran share is `veteran count / civilian population age 18 and over × 100`, rounded to one decimal place. Relative count margin is `published veteran-count margin / veteran count × 100`, rounded to one decimal place. The published count margin is not represented as a margin for the derived share. No ranking, interpolation, imputation, VA-enrollment match, eligibility calculation, or individual inference is applied.

`maps/scripts/map93_build_snapshot.py` joins B21001 to the same official 2024 generalized county geometry verified for Map 92, validates counts and geometry, verifies both derived rates, emits canonical JSON, and creates deterministic gzip bytes with `mtime=0`.

## Limits

For ACS products, a civilian veteran is a person age 18 or older who served on active duty but is not currently serving. National Guard or reserve service counts only when the person was called or ordered to active duty beyond initial training or annual camps. These survey estimates are not current VA enrollment, benefit eligibility, active-duty population, reserve status, service history, disability status, need, or an individual record. County values hide differences by age, sex, service period, and other characteristics. Comparisons should consider the veteran-count margin of error. Generalized shapes are not legal boundaries.

The snapshot makes no runtime government-data or proprietary GIS-service request and requires no authentication.
