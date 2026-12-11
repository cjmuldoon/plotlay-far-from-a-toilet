"""Prepare the inputs: mainland Australia and Tasmania (the two largest parts of the ABS ASGS Edition 3 (2021) states
and territories, Plotlay's built-in boundaries simplified at 100 m; offshore islands are left out because the toilet
map lists few or none on most of them, Lord Howe Island among them), and the National Public Toilet Map (data.gov.au, 1 Dec 2026 export) as points, the
facilities listed as currently closed left out. Writes data/area.json and data/toilets.csv."""
import csv, json, sys, os
import geopandas as gpd
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
g = gpd.read_file(f'{B}/raw/abs/ste.fgb')
g = g[g['code'].astype(str).isin([str(i) for i in range(1, 9)])]
# (the states dissolved into one shape first: they share their edges, so the ACT stays part of the mainland)
u = g.geometry.union_all()
parts = list(u.geoms) if u.geom_type == 'MultiPolygon' else [u]
# the mainland and Tasmania: the parts larger than 50,000 km² (the next largest island, Melville, is under 6,000)
ga = gpd.GeoSeries(parts, crs=4326).to_crs(3577)
polys = []
for pg, a in zip(parts, ga.area):
    if a < 5e10: continue
    if True:
        rings = [[[round(y, 6), round(x, 6)] for x, y in pg.exterior.coords]] + [[[round(y, 6), round(x, 6)] for x, y in r.coords] for r in pg.interiors]
        polys.append({'rings': rings})
json.dump({'polys': polys, 'states': list(g['name'])}, open(f'{B}/data/area.json', 'w'))
rows = list(csv.DictReader(open(f'{B}/raw/toiletmap.csv', encoding='utf-8-sig')))
keep = [r for r in rows if r['OpeningHours'].strip() != 'Currently closed' and r['Latitude'] and r['Longitude']]
with open(f'{B}/data/toilets.csv', 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['id', 'name', 'type', 'town', 'state', 'lat', 'lng', 'hours'])
    for r in keep: w.writerow([r['FacilityID'], r['Name'].strip(), r['FacilityType'].strip(), r['Town'].strip(), r['State'], float(r['Latitude']), float(r['Longitude']), r['OpeningHours'].strip()])
print(len(polys), 'polygons', round(sum(a for a in ga.area if a >= 5e10)/1e6), 'km2 (Albers);', len(rows), 'facilities,', len(keep), 'kept (not currently closed)')
