# Western US Wildfire Growth Dataset

Daily wildfire footprints and environmental observations for **64 events** in Oregon, Washington and California. The archive contains **1,824 daily NetCDF files**, each on a 100 × 100 grid with 375 m cells.

## Download

| Region | Years | Events | Daily files | Archive |
|---|---|---:|---:|---|
| Oregon and Washington | 2012–2024 | 52 | 1,520 | [PNW.zip](https://github.com/2993178781/western-us-wildfire-growth-dataset/releases/download/v1.0.0/PNW.zip) |
| California | 2023–2025 | 12 | 304 | [CA.zip](https://github.com/2993178781/western-us-wildfire-growth-dataset/releases/download/v1.0.0/CA.zip) |

[Event index (CSV)](events.csv) · [Interactive catalog](https://2993178781.github.io/western-us-wildfire-growth-dataset/)

The event index lists the state, year, ID, name, date range, number of daily files and final footprint pixel count. Where a fire name was unavailable, the event ID is used. Each archive groups files by year and event ID.

## Daily variables

| Variable | Description | Unit |
|---|---|---|
| fire | Cumulative fire footprint | Binary |
| prcp | Daily precipitation | mm/day |
| u10, v10 | Daily mean 10 m wind components | m/s |
| sm | Volumetric soil moisture, 0–7 cm | m³/m³ |
| ndvi | Normalized difference vegetation index | Unitless |
| dem | Surface elevation | m |

## Next-day growth

Use ten consecutive days as inputs. Label cells that first enter the cumulative footprint on day 11. Exclude cells already inside the day-10 footprint from evaluation. Keep all windows from one event in the same split.

This archive yields 1,184 possible windows before additional selection. The study *Effects of perimeter guidance on the detection and localization of next-day wildfire footprint growth in the western United States* reports 63 events and 1,182 windows. Verify the event selection before reproducing the study.

## Data sources

Fire boundaries come from the [FEDS CONUS Archive v1](https://zenodo.org/records/22921773). Consult each NetCDF variable's metadata for source and processing details. The PNW archive includes the original event and daily file indexes.
## License and data attribution

The MIT License in [LICENSE](LICENSE) applies only to `build_samples.py`.
The dataset and its source materials are subject to their respective terms.

Fire perimeters were obtained from Becker et al. (2026), [Fire Events Data
Suite CONUS Archive (2012–2025), version 1](https://doi.org/10.5281/zenodo.22921773),
licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
We rasterized the perimeters on 375 m grids and combined them over time
to produce daily cumulative fire footprints.

For Oregon and Washington, the 10 m wind components were derived from
Copernicus ECMWF ERA5 data accessed through [Open-Meteo](https://open-meteo.com/en/docs/historical-weather-api)
under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
We converted hourly wind speed and direction to eastward and northward
components, calculated daily means, and mapped them to the event grids.
