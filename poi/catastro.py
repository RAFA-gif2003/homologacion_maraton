import geopandas as gpd, glob, json, sys, numpy as np
from shapely.geometry import LineString
from shapely.ops import unary_union
R = json.load(open('poi/ruta.json'))
ruta = LineString(R).buffer(700)
out = []
for f in glob.glob('cat/*/*building*part*.gml') + glob.glob('cat/*/*BU.buildingpart.gml') + glob.glob('cat/*/*buildingpart*.gml'):
    print('leyendo', f, flush=True)
    g = gpd.read_file(f)
    print(len(g), g.crs, list(g.columns)[:20], flush=True)
    g = g.to_crs(25830)
    g = g[g.intersects(ruta)]
    cols = [c for c in g.columns if 'floor' in c.lower() or 'height' in c.lower() or c in ('localId', 'gml_id', 'geometry')]
    out.append(g[cols]); print('en corredor', len(g), cols, flush=True)
if out:
    import pandas as pd
    a = gpd.GeoDataFrame(pd.concat(out, ignore_index=True), crs=25830)
    a.to_file('mapas/catastro_buildingpart_corredor.gpkg', driver='GPKG'); print('total', len(a))
