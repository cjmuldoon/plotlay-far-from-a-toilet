# The grid in Power BI

`data/grid_5km.csv` has one row per 5 km cell with its centre (`lat`, `lng`), the distance (`km`), the cell's area (`cell_km2`), its `state` and its `class` (Up to 25 km to Over 400 km).

## Load it

1. **Get data, Text/CSV**, and pick `data/grid_5km.csv` (or **Get data, Web** with `https://raw.githubusercontent.com/cjmuldoon/plotlay-far-from-a-toilet/main/data/grid_5km.csv`). Check that `lat`, `lng`, `km` and `cell_km2` come in as decimal numbers.
2. In the model, set `lat` to the Latitude category and `lng` to Longitude.

## Measures

Shares must be weighted by area, never a count of cells:

```
Land km2 = SUM ( grid_5km[cell_km2] )
Share over 100 km =
    DIVIDE (
        CALCULATE ( [Land km2], grid_5km[km] > 100 ),
        [Land km2]
    )
```

With no filter, `Share over 100 km` reads 28% and `Land km2` reads about 7,656,000. Sliced by `state`, the Northern Territory reads 46.4%.

## A map

An **Azure Maps** visual with `lat` and `lng`, Legend `class`, and the bubble size at its smallest draws the grid. Set the colours of the classes from near to far: #2c115f, #721f81, #b73779, #f1605d, #feb078, #fcfdbf. With 343,000 rows the visual samples them; filter to a state, or use `data/distance_5km.tif` in a GIS for the full picture.
