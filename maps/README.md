# MitchellCo Interactive Data Maps

Interactive, standalone public-data maps for weather, wildfire, earthquakes, drought, floods, geology, infrastructure, environment, public risk, space weather, marine conditions, astronomy context, and current events.

## Published collection

Browse: https://mitchellcoinc.com/maps/

The collection contains Maps 00 through 98:

- 00 WildfireWatch
- 01 Flash Flood & River Flood Risk
- 02 Extreme Heat Health Risk
- 03 Wildfire Smoke Exposure
- 04 Hurricane & Storm Surge Impact
- 05 Breaking News Geography
- 06 Severe Storm & Tornado Exposure
- 07 Wildfire Evacuation Risk
- 08 Drought & Water Supply Stress
- 09 Power Grid Stress & Extreme Weather
- 10 Drinking Water Quality Risk
- 11 Internet Outage Watch
- 12 Coastal Flooding & High Tide Risk
- 13 Earthquake Impact
- 14 FEMA Disaster Declarations
- 15 Air Quality Health Risk
- 16 Reservoir Water Shortage Monitor
- 17 Agricultural Drought & Farm Exposure
- 18 National Weather Alert Impact
- 19 Aurora & Geomagnetic Impact
- 20 Earthquake Shaking Impact
- 21 Northern Hemisphere Snow & Ice Conditions
- 22 MarineWatch
- 23 VolcanoWatch
- 24 Deep Time Under Your Feet
- 25 Watershed Explorer
- 26 Dark Sky Tonight
- 27 Your Compass Lies
- 28 Daylight Explorer
- 29 Groundwater Level & Drought Stress
- 30 River Ice Jam History & Current Conditions
- 31 Tornado Climatology & Current Severe Weather Context
- 32 Hail Warning Exposure & Property Risk Context
- 33 High Wind Alerts & Infrastructure Impact Context
- 34 Freeze & Frost Alerts: Crop, Pipe & Health Context
- 35 Beach & Surf Hazard Alerts: Shoreline Safety Context
- 36 Dense Fog Alerts: Transportation Visibility Context
- 37 Fire Weather Alerts: Wildfire Readiness Context
- 38 Gale & Storm Marine Alerts: Coastal Operations Context
- 39 Superfund National Priorities List Sites & Cleanup Status
- 40 Global Natural Events: NASA EONET Open Events
- 41 Stream Temperature Explorer: Latest USGS Measurements
- 42 Dissolved Oxygen Explorer: Recent USGS Measurements
- 43 Stream pH Explorer: Recent USGS Measurements
- 44 Specific Conductance Explorer: Recent USGS Measurements
- 45 Streamflow Explorer: Recent USGS Discharge Measurements
- 46 River Gage Height Explorer: Recent USGS Measurements
- 47 Stream Turbidity Explorer: Recent USGS Measurements
- 48 Dissolved Oxygen Saturation Explorer: Recent USGS Measurements
- 49 Nitrate + Nitrite Explorer: Recent USGS Measurements
- 50 Precipitation Observation Explorer: Recent USGS Values
- 51 Global Soil Moisture & Drought Watch
- 52 California Coastal Erosion & Shoreline Change
- 53 U.S. Beach Water Quality & Advisory History
- 54 Global Marine Heatwave & Ocean Temperature Watch
- 55 U.S. Rail Network Weather & Hazard Exposure
- 56 U.S. Highway Weather & Bridge Exposure
- 57 Global Port Performance & Hazard Exposure
- 58 Global Dams, Reservoirs & Water Exposure
- 59 U.S. Levee Systems & Flood-Exposure Context
- 60 Global Water Stress & Supply Pressure
- 61 Global Water-Use Efficiency
- 62 U.S. Utility Provider Finder
- 63 Global Renewable Freshwater Resources
- 64 Global Electricity Access
- 65 Global Under-Five Mortality
- 66 Global Childhood Vaccination Coverage
- 67 Global Maternal Mortality
- 68 Global Life Expectancy
- 69 Wind & Solar Resource Explorer
- 70 Energy Mix & Emissions by Country
- 71 Wildlife Observation Explorer
- 72 U.S. Fatal Crash Atlas
- 73 U.S. Housing Cost Burden by County
- 74 U.S. Home Heating Fuel by County
- 75 U.S. Commute Mode by County
- 76 U.S. Uninsured Population by Age and County
- 77 U.S. Household Internet Subscription by County
- 78 U.S. Household Vehicle Availability by County
- 79 U.S. Occupied Housing Crowding by County
- 80 U.S. Housing Vacancy by County
- 81 U.S. Housing Age by County
- 82 U.S. Housing Plumbing Access by County
- 83 U.S. Housing Kitchen Access by County
- 84 U.S. Labor Force Status by County
- 85 U.S. Poverty Status by County
- 86 U.S. Disability Prevalence by Age and County
- 87 U.S. Educational Attainment by County
- 88 U.S. Language and English Proficiency by County
- 89 U.S. Median Household Income by County
- 90 U.S. Median Gross Rent by County
- 91 U.S. Median Home Value by County
- 92 U.S. Income Inequality by County
- 93 U.S. Veteran Population by County
- 94 U.S. Older Adult Population by County
- 95 U.S. Foreign-Born Population by County
- 96 U.S. Race and Ethnicity Population by County
- 97 U.S. Residential Mobility by County
- 98 U.S. Household Types and Living Alone by County

## Repository architecture

The authoritative repository is `christophermitchell012/mitchellcoinc`, branch `main`. Numbered maps live under `maps/` as `NN-map-name.html`. Saved snapshots and reusable reference data live under `maps/data/`. Topic identity SVGs live under `maps/assets/icons/` and are linked as resources rather than embedded in HTML.

Publication is intentionally simple: prepare the complete map/data/index/sitemap/docs state, run `python3 maps/scripts/check_publication.py`, commit the coherent tree, then let the read-only publication Action validate it and GitHub Pages deploy the exact committed tree. Actions do not generate, commit, or push repository content.

Static, slow-changing, rate-limited, or browser-incompatible source data should be acquired and normalized at build time. Runtime cross-origin requests are reserved for authoritative anonymous/keyless browser-CORS sources with safe client fan-out.

## Current roadmap

The approved sequence below governs the next releases. Numbers identify sequence, not a promise to publish a candidate that fails the source gate. A failed candidate is documented and deferred without consuming its number; the next feasible candidate inherits the lowest unused number.

| Sequence | Candidate | Primary source | Status |
|---|---|---|---|
| 51 | Global Soil Moisture & Drought Watch | NOAA CPC | Published |
| 52 | Coastal Erosion & Shoreline Change | USGS Coastal Change Hazards | Published |
| 53 | Beach Water Quality & Advisory History | EPA BEACON | Published |
| 54 | Global Marine Heatwave & Ocean Temperature Watch | NOAA OISST / Coral Reef Watch | Published |
| 55 | Rail Network Weather & Hazard Exposure | BTS NTAD / NOAA | Published |
| 56 | Highway Weather & Bridge Exposure | FHWA NBI / NOAA | Published |
| 57 | Global Port Performance & Hazard Exposure | World Bank CPPI | Published |
| 58 | Global Dams, Reservoirs & Water Exposure | FAO | Published |
| 59 | Levee & Flood-Control Infrastructure Risk | USACE National Levee Database | Published as U.S. Levee Systems & Flood-Exposure Context |
| 60 | Global Water Stress & Supply Pressure | FAO AQUASTAT / SDG 6.4.2 | Published |
| 61 | Global Water-Use Efficiency | FAO AQUASTAT / SDG 6.4.1 | Published |
| 62 | U.S. Utility Provider Finder | PNNL electric / public gas and water FeatureServers | Published with a user-approved Esri exception limited to this map |
| 63 | Global Renewable Freshwater Resources | FAO AQUASTAT via World Bank WDI | Published |
| 64 | Global Electricity Access | World Bank SDG 7.1.1 Electrification Dataset | Published |
| 65 | Global Under-Five Mortality | UN IGME via World Bank WDI | Published |
| 66 | Global Childhood Vaccination Coverage | WHO/UNICEF via World Bank WDI | Published |
| 67 | Global Maternal Mortality | UN MMEIG via World Bank WDI | Published |
| 68 | Global Life Expectancy | UN Population Division / national statistics via World Bank WDI | Published |
| 69 | Wind & Solar Resource Explorer | NASA POWER climatology point API | Published |
| 70 | Energy Mix & Emissions by Country | Ember and Global Carbon Budget via Our World in Data | Published |
| 71 | Live Wildlife Observations | iNaturalist and GBIF | Published as Wildlife Observation Explorer |
| 72 | U.S. Fatal Crash Atlas | NHTSA FARS 2024 annual flat file | Published; dated same-origin crash-level snapshot |
| 73 | U.S. Housing Cost Burden by County | U.S. Census Bureau 2020–2024 ACS 5-year summary files | Published; dated same-origin county snapshot |
| 74 | U.S. Home Heating Fuel by County | U.S. Census Bureau 2020–2024 ACS 5-year summary file | Published; dated same-origin county snapshot |
| 75 | U.S. Commute Mode by County | U.S. Census Bureau 2020–2024 ACS 5-year summary file | Published; dated same-origin county snapshot |
| 76 | U.S. Uninsured Population by Age and County | U.S. Census Bureau 2020–2024 ACS 5-year summary file | Published; dated same-origin county snapshot |
| 77 | U.S. Household Internet Subscription by County | U.S. Census Bureau 2020–2024 ACS 5-year summary file | Published; dated same-origin county snapshot |
| 78 | U.S. Household Vehicle Availability by County | U.S. Census Bureau 2020–2024 ACS 5-year summary file | Published; dated same-origin county snapshot |
| 79 | U.S. Occupied Housing Crowding by County | U.S. Census Bureau 2020–2024 ACS 5-year summary file | Published; dated same-origin county snapshot |
| 80 | U.S. Housing Vacancy by County | U.S. Census Bureau 2020–2024 ACS 5-year summary files | Published; dated same-origin county snapshot |
| 81 | U.S. Housing Age by County | U.S. Census Bureau 2020–2024 ACS 5-year summary file | Published; dated same-origin county snapshot |
| 82 | U.S. Housing Plumbing Access by County | U.S. Census Bureau 2020–2024 ACS 5-year summary file | Published; dated same-origin county snapshot |
| 83 | U.S. Housing Kitchen Access by County | U.S. Census Bureau 2020–2024 ACS 5-year summary file | Published; dated same-origin county snapshot |
| 84 | U.S. Labor Force Status by County | U.S. Census Bureau 2020–2024 ACS 5-year summary file | Published; dated same-origin county snapshot |
| 85 | U.S. Poverty Status by County | U.S. Census Bureau 2020–2024 ACS 5-year summary file | Published; dated same-origin county snapshot |
| 86 | U.S. Disability Prevalence by Age and County | U.S. Census Bureau 2020–2024 ACS 5-year summary file | Published; dated same-origin county snapshot |
| 87 | U.S. Educational Attainment by County | U.S. Census Bureau 2020–2024 ACS 5-year summary file | Published; dated same-origin county snapshot |
| 88 | U.S. Language and English Proficiency by County | U.S. Census Bureau 2020–2024 ACS 5-year summary file | Published; dated same-origin county snapshot |
| 89 | U.S. Median Household Income by County | U.S. Census Bureau 2020–2024 ACS 5-year summary file | Published; dated same-origin county snapshot |
| 90 | U.S. Median Gross Rent by County | U.S. Census Bureau 2020–2024 ACS 5-year summary file | Published; dated same-origin county snapshot |
| 91 | U.S. Median Home Value by County | U.S. Census Bureau 2020–2024 ACS 5-year summary file | Published; dated same-origin county snapshot |
| 92 | U.S. Income Inequality by County | U.S. Census Bureau 2020–2024 ACS 5-year summary file | Published; dated same-origin county snapshot |
| 93 | U.S. Veteran Population by County | U.S. Census Bureau 2020–2024 ACS 5-year summary file | Published; dated same-origin county snapshot |
| 94 | U.S. Older Adult Population by County | U.S. Census Bureau 2020–2024 ACS 5-year summary file | Published; dated same-origin county snapshot |
| 95 | U.S. Foreign-Born Population by County | U.S. Census Bureau 2020–2024 ACS 5-year summary file | Published; dated same-origin county snapshot |
| 96 | U.S. Race and Ethnicity Population by County | U.S. Census Bureau 2020–2024 ACS 5-year summary file | Published; dated same-origin county snapshot |
| 97 | U.S. Residential Mobility by County | U.S. Census Bureau 2020–2024 ACS 5-year summary file | Published; dated same-origin county snapshot |
| 98 | U.S. Household Types and Living Alone by County | U.S. Census Bureau 2020–2024 ACS 5-year summary file | Published; dated same-origin county snapshot |

This candidate list was rebuilt on 2026-11-05 from the user-supplied `map-roadmap-specs.md`. Previously blocked backlog entries were removed. The proposed Global Hazard Feed was not duplicated because Map 40 already provides the NASA EONET scope. Satellite Overhead Tonight and Nearest Help were omitted because their runtime sources remained inconclusive. Sea-Level Elevation Exposure was omitted because the tested terrain-tile delivery did not provide the browser canvas CORS permission its client-side analysis requires. Avalanche Forecast Zones was omitted because explicit content-reuse terms were not established. The Bike/Scooter Share candidate was deferred on 2026-11-08 after six selected GBFS discovery and data feeds returned no browser CORS permission for the production origin; it did not consume a number. Map 72 therefore used NHTSA's downloadable 2024 FARS annual file rather than the browser-blocked CrashAPI. After that queue was exhausted, Maps 73–98 were independently researched and source-gated on 2026-11-09 through 2026-12-04 using downloadable ACS tables B25070/B25091, B25040, B08301, B27001, B28002, B08201, B25014, B25002/B25004, B25034, B25049, B25053, B23025, B17001, B18101, B15003, C16001, B19013, B25064, B25077, B19083, B21001, B01001, B05002, B03002, B07003 and B11001 with official generalized county boundaries. The active candidate queue is again exhausted; the next run must research and source-gate a new non-duplicate proposal without reviving a blocked entry unless the blocking evidence changes.

Assign each passing candidate the lowest unused map number after checking the published collection. A candidate that fails its source, licensing, CORS, coverage or validation gate does not consume a number.

## Recent source contracts

- **Map 21:** U.S. National Ice Center IMS daily chart images, displayed directly; no snow-depth or ice-thickness claim.
- **Map 24:** Macrostrat surface geology plus EarthByte/GPlates reconstruction context.
- **Map 25:** USGS NLDI connected-flowline navigation with bounded distance.
- **Map 26:** NASA VIIRS Black Marble reference radiance, NOAA/NWS cloud forecast, and derived Sun/Moon context. Its build tooling may use the user-authorized `EARTHDATA_TOKEN`; the token is never published.
- **Map 27:** NOAA/BGS WMM2025 coefficients and official test vectors loaded same-origin.
- **Map 28:** Client-side solar geometry with no runtime weather claims.
- **Map 29:** USGS Water Data OGC `latest-continuous`, parameter 72019, loaded only on explicit user action; raw groundwater depth is not converted into a drought score.
- **Map 30:** USACE CRREL Ice Jam Database. The map uses a dated same-origin factual subset of the anonymous Water Year 2026 report. It is not a forecast, live closure feed, or exhaustive copy. See `data/map30-source-license.md`.
- **Map 31:** NOAA SPC `1950-2025_actual_tornadoes.csv`, stored as a dated same-origin snapshot (`scripts/map31_build_snapshot.py` rebuilds it). Historical counts are 1-degree start-point counts with no forecast or risk score. A live layer requests active NWS tornado alerts from `api.weather.gov` in the visitor's browser and degrades to a status message if it fails. See `data/map31-source-license.md`.
- **Map 32:** NOAA/NWS active Severe Thunderstorm Warnings requested anonymously from `api.weather.gov` in the visitor's browser. The page displays only warnings with a positive structured `maxHailSize`, preserves NWS geometry and wording, and calculates no forecast, damage estimate, or proprietary risk score. See `data/map32-source-license.md`.
- **Map 33:** NOAA/NWS active wind-related alerts requested anonymously from `api.weather.gov`. Official alert polygons are used when present; a bounded 80-zone fallback retrieves official affected-zone geometry for alerts such as Wind Advisories. Structured gusts are displayed without inferring missing values, and no outage, damage, or proprietary risk score is calculated. See `data/map33-source-license.md`.
- **Map 34:** NOAA/NWS active Freeze Warnings, Frost Advisories, Hard Freeze Warnings, Freeze Watches, and Cold Weather Advisories. The alert feed loads anonymously; exact NWS affected-zone geometry loads only on explicit user action with caching, four-request concurrency, and an 80-zone ceiling. The page calculates no crop, plumbing, health, or loss score. See `data/map34-source-license.md`.
- **Map 35:** NOAA/NWS active Rip Current Statements, Beach Hazards Statements, High Surf Advisories, and High Surf Warnings. The alert feed loads anonymously; exact NWS affected-zone geometry loads only on explicit user action with caching, four-request concurrency, and an 80-zone ceiling. The page reports no lifeguard, closure, rescue, proprietary risk, or personal-safety claim. See `data/map35-source-license.md`.
- **Map 36:** NOAA/NWS active Dense Fog Advisories and Freezing Fog Advisories. The alert feed loads anonymously; exact NWS affected-zone geometry loads only on explicit user action with caching, four-request concurrency, and an 80-zone ceiling. The page reports no measured visibility, crash, closure, delay, pavement-condition, proprietary risk, or route-safety claim. See `data/map36-source-license.md`.
- **Map 37:** NOAA/NWS active Red Flag Warnings and Fire Weather Watches. The alert feed loads anonymously; exact NWS affected-zone geometry loads only on explicit user action with caching, four-request concurrency, and an 80-zone ceiling. The page reports no active-fire, ignition, spread, evacuation, restriction, loss, proprietary-risk, or readiness recommendation. See `data/map37-source-license.md`.
- **Map 38:** NOAA/NWS active Gale Warnings/Watches, Storm Warnings/Watches, Hurricane Force Wind Warnings/Watches, Hazardous Seas Warnings/Watches, and Special Marine Warnings. The alert feed loads anonymously; exact NWS marine-zone geometry loads only on explicit user action with caching, four-request concurrency, and an 80-zone ceiling. The page provides no vessel routing, port-closure, inferred wave-height, loss, proprietary-risk, or operating recommendation. See `data/map38-source-license.md`.
- **Map 39:** U.S. EPA Envirofacts SEMS proposed, final, and deleted National Priorities List site records. A dated, normalized same-origin snapshot contains 1,840 official source points retrieved anonymously on 2026-10-07; the page calculates no contamination boundary, exposure, cleanup-completion, liability, health-risk, or property-safety score. See `data/map39-source-license.md`.
- **Map 40:** NASA EONET v3 open natural-event records requested anonymously at runtime, capped at 500 records. The page displays each event's latest supplied geometry and treats “open” only as an EONET lifecycle status; it calculates no alert, forecast, risk, exposure, loss, or evacuation guidance. See `data/map40-source-license.md`.
- **Map 41:** USGS Water Data OGC `latest-continuous`, parameter 00010, requested anonymously only after explicit user action for the visible map area and prior 48 hours, capped at 500 records with a 60-second client cooldown. Temperature bands are descriptive labels, not safety, ecological, regulatory, or biological thresholds. See `data/map41-source-license.md`.
- **Map 42:** USGS Water Data OGC `latest-continuous`, parameter 00300, requested anonymously only after explicit user action for stream sites in the visible map area and prior 48 hours, capped at 500 records with a 60-second client cooldown. The map preserves time-series IDs and treats value colors only as descriptive display bands, not ecological, safety, impairment, or regulatory thresholds. See `data/map42-source-license.md`.
- **Map 43:** USGS Water Data OGC `latest-continuous`, parameter 00400, requested anonymously only after explicit user action for stream sites in the visible map area and prior 48 hours, capped at 500 records with a 60-second client cooldown. The map preserves time-series IDs and treats pH colors only as descriptive display bands, not ecological, drinking-water, recreational-safety, impairment, corrosivity, or regulatory thresholds. See `data/map43-source-license.md`.
- **Map 44:** USGS Water Data OGC `latest-continuous`, parameter 00095, requested anonymously only after explicit user action for stream sites in the visible map area and prior 48 hours, capped at 500 records with a 60-second client cooldown. The map excludes missing and negative values, preserves time-series IDs, and treats colors only as descriptive bins, not salinity, ecological, drinking-water, agricultural, contamination, impairment, or regulatory thresholds. See `data/map44-source-license.md`.
- **Map 45:** USGS Water Data OGC `latest-continuous`, parameter 00060, requested anonymously only after explicit user action for stream sites in the visible map area and prior 48 hours, capped at 500 records with a 60-second client cooldown. The map excludes missing and negative values, preserves time-series IDs, and treats colors only as descriptive magnitude bins, not low-flow, normal-flow, flood, navigability, safety, ecological, drought, or regulatory thresholds. See `data/map45-source-license.md`.
- **Map 46:** USGS Water Data OGC `latest-continuous`, parameter 00065, requested anonymously only after explicit user action for stream sites in the visible map area and prior 48 hours, capped at 500 records with a 60-second client cooldown. The map preserves finite negative values because gage height is relative to a local datum, preserves time-series IDs, and uses one marker color to avoid implying cross-site flood, bankfull, navigation, safety, ecological, or regulatory thresholds. See `data/map46-source-license.md`.
- **Map 47:** USGS Water Data OGC `latest-continuous`, parameter 63680, requested anonymously only after explicit user action for stream sites in the visible map area and prior 48 hours, capped at 500 records with a 60-second client cooldown. The map excludes missing and negative values, preserves time-series IDs, normalizes the API's `_FNU` display string to the official `FNU` unit, and treats colors only as descriptive bands, not water-clarity, drinking-water, ecological, recreational, impairment, or regulatory thresholds. See `data/map47-source-license.md`.
- **Map 48:** USGS Water Data OGC `latest-continuous`, parameter 00301, requested anonymously only after explicit user action for stream sites in the visible map area and prior 48 hours, capped at 500 records with a 60-second client cooldown. The map excludes missing and negative values, preserves time-series IDs, expands the API's `%` unit label to `% saturation`, and treats colors only as descriptive bands, not oxygen-stress, ecosystem-health, impairment, treatment, safety, or regulatory thresholds. See `data/map48-source-license.md`.
- **Map 49:** USGS Water Data OGC `latest-continuous`, parameter 99133, requested anonymously only after explicit user action for stream sites in the visible map area and prior 48 hours, capped at 500 records with a 60-second client cooldown. The map excludes missing and negative values, preserves time-series IDs, and treats colors only as descriptive bands, not drinking-water, aquatic-life, health, agricultural, impairment, treatment, or regulatory thresholds. See `data/map49-source-license.md`.
- **Map 50:** USGS Water Data OGC `latest-continuous`, parameter 00045, requested anonymously only after explicit user action for stream sites in the visible map area and prior 48 hours, capped at 500 records with a 60-second client cooldown. The map excludes missing and negative values, preserves time-series and supplied statistic IDs, and uses one marker color because the parameter definition supplies no universal accumulation time basis. It makes no storm-total, daily-total, rate, intensity, forecast, flood, damage, safety, or compliance claim. See `data/map50-source-license.md`.
- **Map 51:** NOAA CPC Global Land Surface Monitor soil-moisture percentile and anomaly images, loaded one at a time directly from the official source without credentials. The interface preserves the official embedded date and legend, does not sample or georegister image pixels, and makes no sensor-reading, parcel, drought-declaration, flash-drought, crop-loss, fire, water-availability, forecast, safety, or regulatory claim. See `data/map51-source-license.md`.
- **Map 52:** USGS Data Report 1187 long-term California shoreline-change summary statistics, stored as a dated same-origin snapshot. The map presents the three regional rates, erosional/accretional shares, confidence intervals, and six named maximum-rate locations. Location markers are approximate orientation points, not source transects, parcels, hazard boundaries, live shorelines, forecasts, surveys, setback maps, engineering assessments, or property estimates. See `data/map52-source-license.md`.
- **Map 53:** EPA BEACH Program national geospatial download, stored as a dated same-origin snapshot of 8,450 beach profiles with valid reference coordinates. Each point links to EPA BEACON's official advisory/closure and monitoring reports; those report rows are not copied locally. The map is a directory, not a live advisory feed, current closure list, sampling feed, beach boundary, monitoring-station map, contamination footprint, or swimming-safety determination. See `data/map53-source-license.md`.
- **Map 54:** NOAA Coral Reef Watch Marine Heatwave Watch v1.0.1, stored as the dated 2026-10-18 same-origin global 5 km category pixel image. Click identification uses NOAA's exact palette; category is not degrees Celsius. The map is not live, a forecast, local sensor reading, coral-bleaching alert, fishery/navigation advisory, or safety determination. See `data/map54-source-license.md`.
- **Map 55:** BTS/FRA North American Rail Network, stored as a dated 2024-10-16 same-origin generalized transparent rail raster plus state summary. Active NOAA/NWS land-weather polygons load only after explicit user action. Geographic overlap does not establish rail disruption, closure, delay, track condition, damage, or operating restriction. See `data/map55-source-license.md`.
- **Map 56:** FHWA 2025 National Bridge Inventory, stored as three dated same-origin generalized transparent condition rasters plus a state summary. Active NOAA/NWS land-weather polygons load only after explicit user action. Condition labels reproduce FHWA's source field; geographic overlap does not establish damage, closure, restriction, condition change, route clearance, accessibility, or safety. See `data/map56-source-license.md`.
- **Map 57:** World Bank CPPI 2020–2024 Annex joined to the CC BY 4.0 World Bank International Ports coordinate layer. The dated same-origin snapshot retains 338 of 403 CPPI rows; 65 unmatched rows are omitted rather than geocoded or guessed. Open NASA EONET event geometries load only after explicit user action. Geographic coincidence does not establish disruption, delay, damage, closure, capacity change, cargo loss, route safety, or operating conditions. See `data/map57-source-license.md`.
- **Map 58:** FAO AQUASTAT regional dam workbooks, cataloged as edition 2026 under CC BY 4.0. The dated same-origin snapshot retains 8,502 rows with valid coordinates and omits 6,078 rows without coordinates rather than geocoding or guessing. Open NASA EONET event geometries load only after explicit user action. Geographic coincidence does not establish dam safety, failure probability, structural condition, storage status, water level, downstream impact, or operating conditions. See `data/map58-source-license.md`.
- **Map 59:** USACE National Levee Database generalized public search-page alignments, stored as a dated same-origin snapshot of 6,102 features. Approximate state filters are derived from line midpoints only for display. Active NWS flood-related polygons load only after explicit user action. Presence or overlap does not establish ownership, accreditation, certification, inspection, structural condition, loading, protection, damage, failure, breach, closure, or safety. See `data/map59-source-license.md`.
- **Map 60:** FAO Data Explorer SDG indicator 6.4.2, stored as a dated same-origin snapshot of 16,487 country observations for 182 ISO3 areas from 2000–2023. Generalized Natural Earth polygons draw 180 areas; French Guiana and Réunion remain counted but are not separately drawn. The map is not a live supply gauge, local-basin model, drought monitor, household-access measure, drinking-water assessment, forecast, allocation recommendation, or safety determination. See `data/map60-source-license.md`.
- **Map 61:** FAO Data Explorer SDG indicator 6.4.1, stored as a dated same-origin snapshot of 15,805 country/activity observations for 184 ISO3 areas from 2000–2023. The map exposes overall, agriculture, industry and services estimates without inferring missing values. It is an annual economic-productivity indicator, not a direct measure of conservation, water availability, scarcity, sustainability, service quality, household access, drinking-water safety, affordability, infrastructure performance, or operating guidance. See `data/map61-source-license.md`.
- **Map 62:** OpenStreetMap Nominatim with Photon fallback geocodes a user-entered U.S. address; three public FeatureServer layers then return candidate electric, natural-gas and public-water polygon intersections and selectable GeoJSON overlays for that point. Red, yellow and blue overlays can be toggled independently; the orange internet card performs no lookup and links only to the FCC National Broadband Map. Results are approximate and do not prove parcel service. This is the sole user-approved exception to the zero-Esri rule; it uses no credentials and grants no exception to other maps. See `data/map62-source-license.md`.
- **Map 63:** FAO AQUASTAT renewable internal freshwater resource estimates, distributed through the World Bank World Development Indicators API under CC BY 4.0, stored as a dated same-origin snapshot. The map compares latest per-capita and total-volume estimates for 183 mapped countries without inferring missing values. It is not total actual renewable water, live supply, storage, withdrawals, service access, water quality or a safety determination. See `data/map63-source-license.md`.
- **Map 64:** World Bank SDG 7.1.1 electricity-access estimates, stored as a dated same-origin snapshot under CC BY 4.0. The map compares the latest national, urban and rural population percentages for 213 mapped countries or areas without inferring missing values. It is not an address-level service, utility territory, connection-quality, affordability, reliability, service-hours, voltage-quality or fuel-mix determination. See `data/map64-source-license.md`.
- **Map 65:** UN Inter-agency Group for Child Mortality Estimation overall, female and male under-five mortality rates, distributed through World Bank WDI under CC BY 4.0 and stored as a dated same-origin snapshot. The map compares each country's latest estimate for 195 mapped countries or areas without inferring missing values. It is not a death count, live surveillance, local clinical data, an individual risk prediction, a causal explanation or medical advice. See `data/map65-source-license.md`.
- **Map 66:** WHO/UNICEF national DPT, measles and hepatitis B vaccination-coverage estimates, distributed through World Bank WDI under CC BY 4.0 and stored as a dated same-origin snapshot. The map compares each country's latest estimate for 193 mapped countries or areas without inferring missing values. It is not a live immunization record, vaccine-effectiveness measure, local availability check, proof of individual protection or medical advice. See `data/map66-source-license.md`.
- **Map 67:** UN Maternal Mortality Estimation Inter-Agency Group modeled ratio, lifetime-risk percentage and maternal-death estimates, distributed through World Bank WDI under CC BY 4.0 and stored as a dated same-origin snapshot. The map compares each country's latest estimate for 194 mapped countries or areas without inferring missing values. It is not live surveillance, an individual risk prediction, health-system ranking, causal analysis or medical advice. See `data/map67-source-license.md`.
- **Map 68:** UN Population Division, national-statistical-office and Eurostat life-expectancy estimates, distributed through World Bank WDI under CC BY 4.0 and stored as a dated same-origin snapshot. The map compares total, female and male life expectancy at birth for 214 mapped countries or areas without inferring missing values. It is not an individual lifespan prediction, healthy-life-expectancy measure, live surveillance, health-system ranking, causal analysis or medical advice. See `data/map68-source-license.md`.
- **Map 69:** NASA POWER 2001–2025 climatology point estimates for all-sky solar irradiance and modeled wind speed at 50 metres, requested anonymously only after an explicit map click or coordinate submission. Values are coarse-grid long-term averages, not site measurements, current conditions, forecasts, engineering studies, energy-production guarantees or project-suitability determinations. See `data/map69-source-license.md`.
- **Map 70:** Ember electricity-generation shares and Global Carbon Budget territorial fossil-fuel and industrial CO₂ emissions per person, distributed through Our World in Data and stored as a dated same-origin snapshot. The map reports the separate source year for each measure and does not infer missing values. Electricity mix is not total primary energy; territorial CO₂ excludes land-use change and imported-goods emissions. See `data/map70-source-license.md`.
- **Map 71:** iNaturalist Research Grade and GBIF PRESENT occurrence records, requested anonymously only after explicit user action for a selected point and 5, 10, or 25 kilometre radius. Each source is capped at 30 records and restricted to CC0 or CC BY occurrence licences; media is not displayed because its licence can differ. Public coordinates may be obscured or uncertain, and the records do not prove current presence or absence. See `data/map71-source-license.md`.
- **Map 72:** NHTSA Fatality Analysis Reporting System 2024 national crash-level file, normalized into a dated same-origin snapshot. The map contains 36,127 crashes with usable coordinates and 39,073 fatalities; 170 source rows with unavailable or unknown coordinates are excluded without inference. FARS is a census of qualifying fatal motor-vehicle traffic crashes, not all crashes, a live feed, a future-risk model or an assignment of fault. See `data/map72-source-license.md`.
- **Map 73:** U.S. Census Bureau 2020–2024 ACS 5-year tables B25070 and B25091, joined to the 2024 1:20,000,000 county cartographic boundary file and stored as a dated same-origin snapshot. The map contains 3,222 counties or county equivalents in the 50 states, D.C. and Puerto Rico. It reports derived shares of renter, mortgaged-owner and mortgage-free-owner households with computable ratios whose housing costs are at least 30 percent of income. It is not live market data, parcel-level analysis, a hardship or eligibility determination, a ranking, a forecast or financial advice; margins of error are not displayed. See `data/map73-source-license.md`.
- **Map 74:** U.S. Census Bureau 2020–2024 ACS 5-year table B25040, joined to the 2024 1:20,000,000 county cartographic boundary file and stored as a dated same-origin snapshot. The map contains 3,222 counties or county equivalents in the 50 states, D.C. and Puerto Rico. It reports the share and source count of occupied housing units by primary heating-fuel response. It is not a live fuel-use, availability, price, equipment, energy-consumption, emissions, parcel, eligibility or household-recommendation product; margins of error are not displayed. See `data/map74-source-license.md`.
- **Map 75:** U.S. Census Bureau 2020–2024 ACS 5-year table B08301, joined to the 2024 1:20,000,000 county cartographic boundary file and stored as a dated same-origin snapshot. The map contains 3,222 counties or county equivalents in the 50 states, D.C. and Puerto Rico. It reports mutually exclusive usual commute-mode counts and shares for workers age 16 or older. It is not live traffic, congestion, travel-time, emissions, employment, transit-quality, service-availability or individual-trip data; margins of error are not displayed. See `data/map75-source-license.md`.
- **Map 76:** U.S. Census Bureau 2020–2024 ACS 5-year table B27001, joined to the 2024 1:20,000,000 county cartographic boundary file and stored as a dated same-origin snapshot. The map contains 3,222 counties or county equivalents in the 50 states, D.C. and Puerto Rico. It reports uninsured counts and shares for the civilian noninstitutionalized population across eight age bands and all ages. It is not current enrollment, care access, affordability, adequacy, eligibility, health-status or individual-coverage data; margins of error are not displayed. See `data/map76-source-license.md`.
- **Map 77:** U.S. Census Bureau 2020–2024 ACS 5-year table B28002, joined to the 2024 1:20,000,000 county cartographic boundary file and stored as a dated same-origin snapshot. The map contains 3,222 counties or county equivalents in the 50 states, D.C. and Puerto Rico. It reports household internet-subscription and access counts and shares. It is not current service availability, speed, reliability, affordability, provider coverage, outage status, address-level eligibility, device access or digital-skills data; margins of error are not displayed. See `data/map77-source-license.md`.
- **Map 78:** U.S. Census Bureau 2020–2024 ACS 5-year table B08201, joined to the 2024 1:20,000,000 county cartographic boundary file and stored as a dated same-origin snapshot. The map contains 3,222 counties or county equivalents in the 50 states, D.C. and Puerto Rico. It reports household counts and shares by number of vehicles available. It is not vehicle-registration, ownership, condition, affordability, transit-quality or individual-household data; margins of error are not displayed. See `data/map78-source-license.md`.
- **Map 79:** U.S. Census Bureau 2020–2024 ACS 5-year table B25014, joined to the 2024 1:20,000,000 county cartographic boundary file and stored as a dated same-origin snapshot. The map contains 3,222 counties or county equivalents in the 50 states, D.C. and Puerto Rico. It reports occupied-unit crowding shares overall and by tenure. Its crowding labels are analytical thresholds, not building-code or legal findings; margins of error are not displayed. See `data/map79-source-license.md`.
- **Map 80:** U.S. Census Bureau 2020–2024 ACS 5-year tables B25002 and B25004, joined to the 2024 1:20,000,000 county cartographic boundary file and stored as a dated same-origin snapshot. The map contains 3,222 counties or county equivalents in the 50 states, D.C. and Puerto Rico. It reports the overall housing-vacancy rate and the distribution of Census vacancy-status categories. It is not a live listing, availability, habitability, price, affordability, code-status or abandonment source; margins of error are not displayed. See `data/map80-source-license.md`.
- **Map 81:** U.S. Census Bureau 2020–2024 ACS 5-year table B25034, joined to the 2024 1:20,000,000 county cartographic boundary file and stored as a dated same-origin snapshot. The map contains 3,222 counties or county equivalents in the 50 states, D.C. and Puerto Rico. It reports housing-unit shares by year-built period. It is not a building inspection, condition or safety rating, renovation history, code-compliance finding, hazardous-material assessment or individual-property source; margins of error are not displayed. See `data/map81-source-license.md`.
- **Map 82:** U.S. Census Bureau 2020–2024 ACS 5-year table B25049, joined to the 2024 1:20,000,000 county cartographic boundary file and stored as a dated same-origin snapshot. The map contains 3,222 counties or county equivalents in the 50 states, D.C. and Puerto Rico. It reports shares of occupied housing units lacking complete plumbing facilities overall and by tenure. It is not a property inspection or measure of water quality, pressure, reliability, sewer or septic service, needed repairs, habitability, code compliance or individual eligibility; margins of error are not displayed. See `data/map82-source-license.md`.
- **Map 83:** U.S. Census Bureau 2020–2024 ACS 5-year table B25053, joined to the 2024 1:20,000,000 county cartographic boundary file and stored as a dated same-origin snapshot. The map contains 3,222 counties or county equivalents in the 50 states, D.C. and Puerto Rico. It reports shares of occupied housing units lacking complete kitchen facilities overall and by tenure. It is not a property inspection or measure of food access, nutrition, appliance condition, affordability, needed repairs, habitability, code compliance or individual eligibility; margins of error are not displayed. See `data/map83-source-license.md`.
- **Map 84:** U.S. Census Bureau 2020–2024 ACS 5-year table B23025, joined to the 2024 1:20,000,000 county cartographic boundary file and stored as a dated same-origin snapshot. The map contains 3,222 counties or county equivalents in the 50 states, D.C. and Puerto Rico. It reports labor-force participation, employment-to-population and unemployment estimates. It is not current monthly labor-market data, a job-opening or wage source, an underemployment measure, a benefit-eligibility determination or an individual employment record; margins of error are not displayed. See `data/map84-source-license.md`.
- **Map 85:** U.S. Census Bureau 2020–2024 ACS 5-year table B17001, joined to the 2024 1:20,000,000 county cartographic boundary file and stored as a dated same-origin snapshot. The map contains 3,222 counties or county equivalents in the 50 states, D.C. and Puerto Rico. It reports poverty-status estimates overall and for people under age 18, ages 18–64, and age 65 or older. It is not current economic data, an individual income record, a benefit-eligibility determination, a geographic cost-of-living adjustment or a complete measure of hardship; margins of error are not displayed. See `data/map85-source-license.md`.
- **Map 86:** U.S. Census Bureau 2020–2024 ACS 5-year table B18101, joined to the 2024 1:20,000,000 county cartographic boundary file and stored as a dated same-origin snapshot. The map contains 3,222 counties or county equivalents in the 50 states, D.C. and Puerto Rico. It reports disability-prevalence estimates overall and for people under age 18, ages 18–34, ages 35–64, and age 65 or older. It is not diagnostic or medical-record data, a benefit-eligibility or service-availability determination, a measure of accommodation need or severity, or an individual disability record; margins of error are not displayed. See `data/map86-source-license.md`.
- **Map 87:** U.S. Census Bureau 2020–2024 ACS 5-year table B15003, joined to the 2024 1:20,000,000 county cartographic boundary file and stored as a dated same-origin snapshot. The map contains 3,222 counties or county equivalents in the 50 states, D.C. and Puerto Rico. It reports mutually exclusive attainment categories for adults age 25 and older: no high school diploma, high school diploma or equivalent, some college or associate degree, and bachelor's degree or higher. It is not school-performance, education-quality, literacy, enrollment, workforce-skill, credential-validity, individual-record or eligibility data; margins of error are not displayed. See `data/map87-source-license.md`.
- **Map 88:** U.S. Census Bureau 2020–2024 ACS 5-year table C16001, joined to the 2024 1:20,000,000 county cartographic boundary file and stored as a dated same-origin snapshot. The map contains 3,222 counties or county equivalents in the 50 states, D.C. and Puerto Rico. It reports language spoken at home and the Census “less than very well” English-response category for people age 5 and older. It is not immigration-status, citizenship, literacy, disability, translation-need, individual-ability or eligibility data; margins of error are not displayed. See `data/map88-source-license.md`.
- **Map 89:** U.S. Census Bureau 2020–2024 ACS 5-year table B19013, joined to the 2024 1:20,000,000 county cartographic boundary file and stored as a dated same-origin snapshot. The map contains 3,222 counties or county equivalents in the 50 states, D.C. and Puerto Rico. It reports median household income in 2024 inflation-adjusted dollars, the published 90% margin of error, and relative margin of error. It is not individual or current income, wages, wealth, purchasing power, cost of living, eligibility or financial advice. See `data/map89-source-license.md`.
- **Map 90:** U.S. Census Bureau 2020–2024 ACS 5-year table B25064, joined to the 2024 1:20,000,000 county cartographic boundary file and stored as a dated same-origin snapshot. The map contains 3,222 counties or county equivalents in the 50 states, D.C. and Puerto Rico. It reports median gross rent in 2024 inflation-adjusted dollars, the published 90% margin of error, and relative margin of error. It is not current asking rent, a unit listing, affordability, lease terms, housing quality, availability or eligibility. See `data/map90-source-license.md`.
- **Map 91:** U.S. Census Bureau 2020–2024 ACS 5-year table B25077, joined to the 2024 1:20,000,000 county cartographic boundary file and stored as a dated same-origin snapshot. The map contains 3,222 counties or county equivalents in the 50 states, D.C. and Puerto Rico. It reports median owner-occupied home value, the published 90% margin of error, and relative margin of error. It is not an appraisal, current asking or sale price, tax assessment, equity estimate, affordability measure, individual-property record or financial advice. See `data/map91-source-license.md`.
- **Map 92:** U.S. Census Bureau 2020–2024 ACS 5-year table B19083, joined to the 2024 1:20,000,000 county cartographic boundary file and stored as a dated same-origin snapshot. The map contains 3,222 counties or county equivalents in the 50 states, D.C. and Puerto Rico. It reports the household-income Gini index, the published 90% margin of error, and relative margin of error. It does not measure wealth, poverty, median income, purchasing power, cost of living, mobility, quality of life or any individual household. See `data/map92-source-license.md`.
- **Map 93:** U.S. Census Bureau 2020–2024 ACS 5-year table B21001, joined to the 2024 1:20,000,000 county cartographic boundary file and stored as a dated same-origin snapshot. The map contains 3,222 counties or county equivalents in the 50 states, D.C. and Puerto Rico. It reports civilian veterans age 18 and over, veteran share of the civilian adult population, the published 90% count margin of error, and relative count margin of error. It is not VA enrollment, benefit eligibility, active-duty or reserve status, disability status, an individual record or a current headcount. See `data/map93-source-license.md`.
- **Map 94:** U.S. Census Bureau 2020–2024 ACS 5-year table B01001, joined to the 2024 1:20,000,000 county cartographic boundary file and stored as a dated same-origin snapshot. The map contains 3,222 counties or county equivalents in the 50 states, D.C. and Puerto Rico. It reports age-65-and-over and age-85-and-over counts and their derived shares of total population. It is not a current headcount, forecast, retirement, disability, health, care-need, eligibility or individual-status dataset; margins of error are not displayed. See `data/map94-source-license.md`.
- **Map 95:** U.S. Census Bureau 2020–2024 ACS 5-year table B05002, joined to the 2024 1:20,000,000 county cartographic boundary file and stored as a dated same-origin snapshot. The map contains 3,222 counties or county equivalents in the 50 states, D.C. and Puerto Rico. It reports foreign-born counts and shares plus naturalized-citizen and not-a-U.S.-citizen shares within the foreign-born population. The citizenship response categories do not determine immigration status, lawful presence or eligibility; the map is not a current headcount or individual record, and margins of error are not displayed. See `data/map95-source-license.md`.
- **Map 96:** U.S. Census Bureau 2020–2024 ACS 5-year table B03002, joined to the 2024 1:20,000,000 county cartographic boundary file and stored as a dated same-origin snapshot. The map contains 3,222 counties or county equivalents in the 50 states, D.C. and Puerto Rico. It compares Hispanic or Latino population share and selected non-Hispanic race-alone or multiracial population shares. Race and Hispanic origin are separate self-identification concepts, the five displayed groups are not every published category, and the map is not a current headcount or individual record; margins of error are not displayed. See `data/map96-source-license.md`.
- **Map 97:** U.S. Census Bureau 2020–2024 ACS 5-year table B07003, joined to the 2024 1:20,000,000 county cartographic boundary file and stored as a dated same-origin snapshot. The map contains 3,222 counties or county equivalents in the 50 states, D.C. and Puerto Rico. It reports residence-one-year-ago categories and a derived total mover share for the population age 1 and over. It is not live moving activity, a displacement or migration-cause dataset, citizenship or immigration status, or an individual record; margins of error are not displayed. See `data/map97-source-license.md`.
- **Map 98:** U.S. Census Bureau 2020–2024 ACS 5-year table B11001, joined to the 2024 1:20,000,000 county cartographic boundary file and stored as a dated same-origin snapshot. The map contains 3,222 counties or county equivalents in the 50 states, D.C. and Puerto Rico. It reports family, nonfamily, married-couple, no-spouse-present and living-alone household shares. The labels do not establish parenting or partnership status, and living alone is not a measure of loneliness, social isolation or need for assistance; margins of error are not displayed. See `data/map98-source-license.md`.

## Site/search files

`index.html` is the crawlable collection directory. `sitemap.xml` lists the index and every numbered map. `robots.txt` points to the sitemap. `_config.yml` defines the `/maps` base URL. `scripts/check_publication.py` is the read-only integrity checker and `scripts/build_sitemap.py` deterministically builds the sitemap.

## Design goals

- Browser-first standalone HTML where practical
- Authoritative or explicitly approved public sources
- Same-origin snapshots for static/slow/rate-limited data
- No credentials in public runtime code
- Zero prohibited proprietary GIS platform dependencies
- Clear attribution and source semantics
- GA4 `G-8SVEH8WD1R`
- GitHub Pages friendly and crawlable

## License

See [LICENSE](LICENSE).


## Migration and deployed verification

The old `christophermitchell012/maps` repository preserves legacy URLs with immediate redirects and new canonical URLs. New maps must be published only in this repository's `maps/` directory. The root Jekyll sitemap retains blog discovery and includes the static map HTML; `maps/sitemap.xml` is deterministic and generated before committing.

Run `python3 scripts/check_publication.py`, `python3 maps/scripts/build_sitemap.py --check`, and `python3 maps/scripts/check_publication.py` before publication. Read-only CI additionally runs `python3 maps/scripts/check_deployment.py` after pushes to main, verifying all numbered maps, support pages, local assets/data, and both sitemaps against the published site. External runtime APIs and browser rendering require separate checks.
