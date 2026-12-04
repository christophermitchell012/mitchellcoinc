# Map 98 source, calculation and reuse notes

## Scope

Map 98 displays county-level household-type estimates from U.S. Census Bureau 2020–2024 American Community Survey 5-year detailed table B11001, **Household Type (Including Living Alone)**. Its universe is households.

The same-origin snapshot joins table B11001 to the Census Bureau's 2024 1:20,000,000 county cartographic boundary file. It contains 3,222 counties or county equivalents in the 50 states, District of Columbia and Puerto Rico.

## Fields and calculations

The builder retains the published total and eight nested categories: family households, married-couple families, other families, male householder with no spouse present, female householder with no spouse present, nonfamily households, householders living alone, and nonfamily householders not living alone. Displayed shares divide each category estimate by total households in the county.

The deterministic builder verifies the published hierarchy: family plus nonfamily equals total; married-couple plus other family equals family; the two no-spouse-present categories equal other family; and living-alone plus nonfamily-not-living-alone equals nonfamily. It does not infer missing estimates. Margins of error are not included.

## Interpretation limits

ACS 5-year values combine survey responses collected over 2020–2024; they are not current household records. “No spouse present” is the Census table label and does not establish whether a householder is a parent, unmarried partner, widowed, divorced or otherwise partnered. A family household includes at least one person related to the householder by birth, marriage or adoption; a nonfamily household may include unrelated people. “Living alone” counts one-person households, not social isolation, loneliness, need for assistance or housing insecurity. County aggregates hide household and neighborhood differences.

## Sources and reuse

- U.S. Census Bureau, [2024 ACS 5-year release](https://www.census.gov/programs-surveys/acs/news/data-releases/2024/release.html)
- U.S. Census Bureau, [ACS table B11001 metadata](https://api.census.gov/data/2024/acs/acs5/groups/B11001.html)
- U.S. Census Bureau, [2024 table-based ACS 5-year summary files](https://www.census.gov/programs-surveys/acs/data/summary-file.2024.html)
- U.S. Census Bureau, [2024 cartographic boundary files](https://www.census.gov/geographies/mapping-files/time-series/geo/cartographic-boundary.html)
- U.S. Census Bureau, [public-use and citation guidance](https://www.census.gov/about/policies/citation.html)

The Census Bureau is the source of the public-domain federal data. MitchellCo's normalization, derived shares, interface and documentation are provided under this repository's license. Source attribution does not imply Census Bureau endorsement.
