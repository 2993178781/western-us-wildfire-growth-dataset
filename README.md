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
