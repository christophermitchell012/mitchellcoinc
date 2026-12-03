# Map 97 source, calculation and reuse notes

## Scope

Map 97 displays county-level residence-one-year-ago estimates from U.S. Census Bureau 2020–2024 American Community Survey 5-year detailed table B07003, **Geographical Mobility in the Past Year by Sex for Current Residence in the United States**. Its universe is the population age 1 year and over in the United States.

The same-origin snapshot joins table B07003 to the Census Bureau's 2024 1:20,000,000 county cartographic boundary file. It contains 3,222 counties or county equivalents in the 50 states, District of Columbia and Puerto Rico.

## Fields and calculations

The builder retains the published total and five mutually exclusive categories: same house one year ago, moved within the same county, moved from a different county in the same state, moved from a different state, and moved from abroad. Category shares divide each estimate by `B07003_E001`. The displayed “moved in past year” count is the sum of the four published mover categories; its share uses the same total.

The deterministic builder checks that all five categories sum to the published total for every record with complete values. It does not infer missing estimates. Margins of error are not included in this map.

## Interpretation limits

ACS 5-year values combine survey responses collected over 2020–2024; they are not live moving activity or a count for one calendar year. “Moved from abroad” describes residence one year before the survey, not citizenship or immigration status. The categories do not identify why a person moved, whether a move was voluntary, displacement, housing availability, affordability, or an individual's history. Small differences should not be treated as precise rankings. Generalized shapes are for visualization and are not legal boundaries.

## Sources and reuse

- U.S. Census Bureau, [2024 ACS 5-year release](https://www.census.gov/programs-surveys/acs/news/data-releases/2024/release.html)
- U.S. Census Bureau, [ACS table B07003 metadata](https://api.census.gov/data/2024/acs/acs5/groups/B07003.html)
- U.S. Census Bureau, [2024 table-based ACS 5-year summary files](https://www.census.gov/programs-surveys/acs/data/summary-file.2024.html)
- U.S. Census Bureau, [2024 cartographic boundary files](https://www.census.gov/geographies/mapping-files/time-series/geo/cartographic-boundary.html)
- U.S. Census Bureau, [public-use and citation guidance](https://www.census.gov/about/policies/citation.html)

The Census Bureau is the source of the public-domain federal data. MitchellCo's normalization, derived shares, interface and documentation are provided under this repository's license. Source attribution does not imply Census Bureau endorsement.
