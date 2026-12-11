# How far to the nearest public toilet

The straight-line distance from every part of mainland Australia and Tasmania to the nearest public toilet listed on the National Public Toilet Map. **Live version, with the video:** [getplotlay.com/showcase/far-from-a-toilet](https://www.getplotlay.com/showcase/far-from-a-toilet/)

![Mainland Australia and Tasmania coloured by distance to the nearest listed public toilet, in Plotlay](visuals/hero_16x9.jpg)

[![Open in Plotlay](https://img.shields.io/badge/Open_in-Plotlay-1d4f91)](https://app.plotlay.io/?example=far-from-a-toilet&as=client)

## The numbers

25,256 public toilets that are open (the export of 1 December 2026, less those marked as currently closed), measured from 343,385 cells of 5 km over 7,656,379 km² of land.

| More than | Share of the land | Area |
|---|---:|---:|
| 25 km | 71.2% | 5,448,000 km² |
| 50 km | 50.4% | 3,858,000 km² |
| 100 km | 28% | 2,144,000 km² |
| 200 km | 11.2% | 859,000 km² |
| 400 km | 0.3% | 19,000 km² |

- Half the land is within **50.6 km** of a listed toilet (the median by area).
- The most remote point, **-22.56024, 124.94175**, in the Great Sandy Desert of Western Australia near the Canning Stock Route, is **439.2 km** from the nearest listed toilet, the rest area on Ripon Hills Road near Marble Bar. It was found to within 50 m.
- Toilets open 24 hours only (11,414 of them): 31.7% of the land is more than 100 km from one, and the most remote point is 562.6 km away.
- On a 2.5 km grid (four times as many cells) every share agrees to the first decimal place.

## By state and territory

| State or territory | Over 100 km | Over 50 km | Median | Furthest cell |
|---|---:|---:|---:|---:|
| Northern Territory | 46.4% | 75% | 93.5 km | 344.6 km |
| Western Australia | 42.7% | 64.1% | 77.9 km | 438.6 km |
| South Australia | 34.3% | 61.6% | 69 km | 368.1 km |
| Queensland | 6.4% | 32.4% | 35.8 km | 196.8 km |
| Australian Capital Territory | 0% | 0% | 2.5 km | 13.1 km |
| New South Wales | 0% | 9.6% | 16.8 km | 110.7 km |
| Tasmania | 0% | 0% | 8.2 km | 46.2 km |
| Victoria | 0% | 0% | 7 km | 38.8 km |

Each cell is counted in the state its centre falls in; the nearest toilet can be over a border.

## How it was made

1. **The toilets.** `scripts/download.py` fetches the National Public Toilet Map export. `scripts/prep.py` drops the toilets marked as currently closed, and makes the area: the ABS states and territories dissolved, keeping mainland Australia and Tasmania. It reads the ABS 2021 State and Territory boundaries (ASGS Edition 3, from the ABS website) saved as `raw/abs/ste.fgb`, with a `name` column.
2. **The distances.** Made in Plotlay with Distance to the nearest (the Analyse tab in the app, `distance_to_nearest` through its connector). A grid of 5 km cells over the area, a cell kept where its centre is on the land, each the geodesic distance on the WGS84 ellipsoid from its centre to the nearest toilet (Vincenty's formulae, the nearest found with a k-d tree). Shares are weighted by each cell's true area on the ellipsoid.
3. **By state.** `scripts/by_state.py` gives each cell its state and class, and works out the table above.
4. **The check.** [`toilets.ipynb`](toilets.ipynb) checks every number from the grid, then measures the whole grid again from the downloaded toilets by brute force with numpy.

## What's here

| File | What |
|---|---|
| [`data/grid_5km.csv`](data/grid_5km.csv) | One row per 5 km cell: lat, lng of its centre, km to the nearest listed toilet, the cell's area in km², the nearest toilet's FacilityID on the National Public Toilet Map, state, class |
| [`data/beyond.csv`](data/beyond.csv) | The share and area of land beyond each distance, all toilets and 24-hour toilets only |
| [`data/by_state.csv`](data/by_state.csv) | The numbers by state and territory |
| [`data/numbers.json`](data/numbers.json) | Every number on the page, with the 2.5 km check |
| [`data/distance_5km.tif`](data/distance_5km.tif) | The distances as a GeoTIFF (EPSG:4326, km, cells off the land empty) |
| [`data/area_mainland_tasmania.geojson`](data/area_mainland_tasmania.geojson) | The area measured, simplified |
| [`powerbi/README.md`](powerbi/README.md) | Using the grid in Power BI |

## Read it carefully

- Distances are straight lines, not by road, and not travel times. In the desert the drive is often much longer.
- Only toilets listed on the National Public Toilet Map count. Remote communities, roadhouses, stations and campgrounds may have toilets it does not list.
- Opening hours other than 24 hours are not taken into account.
- Smaller islands (Lord Howe, Kangaroo Island, the Tiwi Islands, Groote Eylandt and others) are left out.

## Sources

- Public toilets: National Public Toilet Map, Australian Government Department of Health, Disability and Ageing, [data.gov.au](https://data.gov.au/data/dataset/national-public-toilet-map), CC BY 3.0 AU under the map's terms of use. The Commonwealth does not guarantee the accuracy, currency or completeness of the data or of anything made from it. The data itself is not redistributed here; `scripts/download.py` fetches it.
- Area: Australian Bureau of Statistics, ASGS Edition 3 states and territories (2021), CC BY 4.0.
- Base map in the pictures: © OpenStreetMap contributors, ODbL, through Protomaps tiles.
- Idea from a map of distance to hospitals shared on LinkedIn.

Made with [Plotlay](https://www.getplotlay.com). See NOTICE for licences.
