"""Romanesque lettering at the belfry imposts, redrawn in local units from Sf_gp.
Design paths in centimetres. The counters remain open through the extrusion."""
from pathlib import Path
import json, numpy as np,shapely as sh
from shapely.geometry import LineString,Polygon
from shapely.geometry.polygon import orient
def interp(*ps):
    a=np.asarray(ps[0],float);out=[a]
    for p in ps[1:]:
        b=np.asarray(p,float)
        if b.shape==(2,):out.append(b);a=b;continue
        for t in np.linspace(0,1,10)[1:]:
            if b.shape==(4,):
                out.append((1-t)**2*a+2*t*(1-t)*b[:2]+t*t*b[2:])
            elif b.shape==(6,):
                out.append((1-t)**3*a+3*t*(1-t)**2*b[:2]+3*t*t*(1-t)*b[2:4]+t**3*b[4:])
        a=b[-2:]
    return [[float(x) for x in p] for p in out]
def stroke(ps,r=5.,cap='square'):
    return LineString(ps).buffer(r,quad_segs=3,cap_style=cap,join_style='round')
def fill(*ps):return Polygon(interp(*ps)).buffer(0)
def group(*ps):return sh.union_all(ps).buffer(.86,quad_segs=2).buffer(-.86,quad_segs=2).simplify(.31)
letters=[]
# The S has a wide rounded head, a second splayed stroke and square terminals.
letters.append((49,group(fill((43,66),(43,48),(37,47),(33,57,29,59,21,59),(11,59,9,55,9,50),(9,43,15,40,26,39),(45,37,47,28,47,21),(47,6,37,-1,22,-1),(15,-1,10,1,5,3),(1,0),(0,20),(5.6,20),(10,9,12,7,22,7),(32,7,35,12,35,17),(35,25,29,27,17,29),(3,32,0,38,0,46),(0,61,15,67,25,67),(33,67,39,63),(43,66)))))
letters.append((40,group(stroke(interp((3,40),(29,40),(29,12),(30,2,37,7)),5.5,'flat'),stroke(interp((28,33),(13,34,4,26,5,15),(7,3,14,0,24,10),(29,14)),5.3),fill((0,46),(37,46),(30,38),(5,32)))))
letters.append((42,group(stroke(interp((7,42),(6,5)),5.9),stroke(interp((7,38),(13,43,28,47,31,38),(31,9),(31,4,39,6)),5.1,'flat'),fill((0,44),(15,48),(9,27),(2,22)),fill((1,8),(13,9),(17,3),(1,0)))))
letters.append((34,group(fill((34,46),(34,29),(29,29),(26,36,23,40,17,38),(8,36,6,15,17,9),(20,6,31,8,34,12),(34,5),(27,0,22,-1,18,0),(0,0,-5,23,6,36),(11,44,23,49,34,46)))))
letters.append((29,group(fill((1,45),(8,49),(14,61),(18,61),(18,46),(28,46),(28,38),(18,38),(18,12),(18,6,24,6,29,9),(29,4),(25,0,17,-1,13,1),(8,3,7,8,7,14),(7,37),(0,37)))))
letters.append((43,group(stroke(interp((6,45),(6,13),(6,1,23,4,30,15),(31,41)),5.55,'flat'),stroke(interp((31,45),(31,13),(31,2,35,5,41,7)),5.6,'flat'),fill((26,46),(38,46),(32,33),(22,36)))))
letters.append((34,group(fill((32,45),(32,33),(26,33),(19,41,11,39,10,33),(10,28,17,27,20,27),(39,24,37,0,18,0),(11,0,7,1,1,3),(1,15),(7,15),(14,4,24,7,24,13),(25,17,20,18,12,19),(-3,21,-5,46,18,46),(24,46,28,44,32,45)))))
def mesh():
    x=-.005*(sum(u for u,l in letters)+2.9*(len(letters)-1))
    coords=[];ids=[];faces=[];wires=[]
    for j,(w,l) in enumerate(letters):
        if not l.is_valid:raise ValueError(j)
        l=orient(l,sign=1.)
        index={}
        def idx(p):
            if p not in index:
                index[p]=len(coords)
                coords.append((x+p[0]*.01,p[1]*.01-.298));ids.append(j)
            return index[p]
        for piece in sh.constrained_delaunay_triangles(l).geoms:
            a,b,c=[idx(p) for p in orient(piece,sign=1.).exterior.coords[:3]]
            faces.append((a,b,c))
        for ring in [l.exterior,*l.interiors]:
            edges=[idx(p) for p in ring.coords[:-1]]
            wires.append(edges)
        x+=.01*(w+2.9)
    return dict(coords=coords,letter=ids,faces=faces,wires=wires)
if __name__=='__main__':
 a=mesh();print(len(a['coords']),len(a['faces']),len(a['wires']))
 (Path(__file__).resolve().parents[1]/'type/sanctus.json').write_text(json.dumps(a))
