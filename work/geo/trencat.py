"""Broken tesserae. Individual shapes inset into the crimson MC of the book."""
from pathlib import Path
from shapely.geometry import LineString,MultiPoint,Polygon
from shapely.ops import unary_union
from shapely import voronoi_polygons,constrained_delaunay_triangles
import numpy as np,json
root=Path(__file__).resolve().parents[1]
tmp={'__name__':'foo'}
text=(root/'src/tetramorf.py').read_text()
exec(text[text.index('def scripture'):text.index('def book')],tmp)
data={}
for i,letter in enumerate('MC'):
    rng=np.random.default_rng(1517+i)
    geom=unary_union([LineString(path).buffer(.097,quad_segs=9) for path in tmp['scripture'](letter)])
    top=[]
    vertices=rng.uniform(-.061,1.062,(277,2))
    for n,g in enumerate(voronoi_polygons(MultiPoint(vertices.tolist())).geoms):
        for tri in constrained_delaunay_triangles(g).geoms:
            if not tri.intersects(geom):continue
            item=tri.intersection(geom).buffer(-.00231,join_style='mitre')
            if item.is_empty or item.area<.000083:continue
            v=constrained_delaunay_triangles(item).geoms
            if len(v):
                top.append([int(rng.integers(0,8)),float(rng.uniform(.0171,.0223)),[list(p.exterior.coords)[:-1] for p in v]])
    bg=[list(p.exterior.coords)[:-1] for p in constrained_delaunay_triangles(geom).geoms]
    data[letter]=dict(top=top,base=bg)
    print(letter,len(bg),len(top))
(root/'type/marc.json').write_text(json.dumps(data))

