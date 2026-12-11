"""By state: each 5 km cell of data/grid_5km.csv (the engine's grid) given the state or territory its centre is in
(ABS ASGS Edition 3 states, raw/abs/ste.fgb), then the share of each state's area beyond 100 km of a listed toilet,
weighted by the cells' ellipsoid areas, and the median distance. Writes data/by_state.csv and data/grid_5km_states.csv (the grid with each cell's state and class).
  python3 -I scripts/by_state.py"""
import os, csv
import numpy as np, pandas as pd, geopandas as gpd
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
g = pd.read_csv(f'{B}/data/grid_5km.csv')
ste = gpd.read_file(f'{B}/raw/abs/ste.fgb').to_crs(4326)
ste = ste[ste.code != '9']; name_col = 'name'
pts = gpd.GeoDataFrame(g, geometry=gpd.points_from_xy(g.lng, g.lat), crs=4326)
j = gpd.sjoin(pts, ste[[name_col, 'geometry']], how='left', predicate='within')
j = j[~j.index.duplicated()]
# cells whose centre falls just off a state's simplified coast go to the nearest state
miss = j[name_col].isna()
if miss.any():
    near = gpd.sjoin_nearest(pts[miss].to_crs(3577), ste[[name_col, 'geometry']].to_crs(3577), how='left')
    near = near[~near.index.duplicated()]
    j.loc[miss, name_col] = near[name_col].values
def wmedian(v, w):
    o = np.argsort(v); c = np.cumsum(w[o]); return float(v[o][np.searchsorted(c, c[-1] / 2)])
# the grid for Power BI and Python: each cell with its state and its class
CL = [(25, 'Up to 25 km'), (50, '25 to 50 km'), (100, '50 to 100 km'), (200, '100 to 200 km'), (400, '200 to 400 km')]
def cls(v):
    for top, name in CL:
        if v <= top: return name
    return 'Over 400 km'
out = j[['lat', 'lng', 'km', 'cell_km2', 'nearest_id', name_col]].rename(columns={name_col: 'state'})
out['class'] = [cls(v) for v in out.km.values]
out.to_csv(f'{B}/data/grid_5km_states.csv', index=False, lineterminator='\n')
rows = []
for s, d in j.groupby(name_col):
    w = d.cell_km2.values; v = d.km.values
    rows.append({'state': s, 'land_km2': round(w.sum()), 'beyond_100km_pct': round(100 * w[v > 100].sum() / w.sum(), 1), 'beyond_50km_pct': round(100 * w[v > 50].sum() / w.sum(), 1), 'median_km': round(wmedian(v, w), 1), 'max_km': round(float(v.max()), 1)})
rows.sort(key=lambda r: -r['beyond_100km_pct'])
with open(f'{B}/data/by_state.csv', 'w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator='\n'); w.writeheader(); w.writerows(rows)
for r in rows: print(r)
print('unassigned', int(miss.sum()))
