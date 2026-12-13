"""Individual tesserae for the upper tower. Letter shapes redrawn at their own
scale, from the rounded geometric capitals on the actual upper panels.
The small diagonal tiles in the knees have distinct ceramic and glass inserts."""
import json,math,random
import shapely as sh
from shapely import Polygon,LineString,box
from shapely.affinity import rotate,scale,translate
from shapely.geometry.polygon import orient
from pathlib import Path
def bar(*ps,r=.119):
    return LineString(ps).buffer(r,cap_style='flat',join_style='bevel',quad_segs=2)
def chamfer(x0,y0,x1,y1):
    return Polygon([(x0+.13,y0),(x1-.13,y0),(x1,y0+.13),(x1,y1-.13),(x1-.13,y1),(x0+.13,y1),(x0,y1-.13),(x0,y0+.13)])
def fill(*parts):return sh.union_all(parts).buffer(.017,quad_segs=1).buffer(-.017,quad_segs=1)
U=bar((.121,1),(.121,.232),(.235,.116),(.749,.116),(.875,.243),(.875,1))
O=chamfer(.013,.001,.984,.999).difference(chamfer(.246,.196,.751,.804))
X=bar((.156,.557),(.842,.557),r=.089)
paths={
 'T':fill(bar((.041,.883),(.959,.883)),bar((.5,.911),(.5,.003))),
 'U':U,'S':bar((.865,.669),(.866,.781),(.754,.889),(.253,.889),(.115,.74),(.115,.598),(.25,.507),(.762,.507),(.884,.409),(.884,.233),(.75,.111),(.237,.111),(.117,.221),(.117,.334),r=.104),
 'O':O,'L':bar((.179,.996),(.179,.21),(.276,.115),(.91,.115)),
 'A':fill(bar((.104,.029),(.401,.873),(.602,.873),(.899,.029),r=.113),bar((.185,.347),(.817,.347),r=.095)),
 'N':bar((.137,.014),(.137,.875),(.208,.875),(.768,.128),(.86,.128),(.86,.996),r=.113),
 'D':fill(bar((.097,.888),(.544,.888),(.88,.634),(.88,.368),(.551,.115),(.105,.115),(.105,.992),r=.113),box(.009,.004,.22,.982)),
 'M':bar((.109,.0),(.109,.792),(.225,.894),(.376,.894),(.502,.762),(.502,.0),(.502,.765),(.608,.894),(.778,.894),(.895,.793),(.895,.0),r=.101),
 'I':fill(bar((.501,.94),(.501,.078)),bar((.264,.896),(.728,.896),r=.1),bar((.264,.106),(.728,.106),r=.1)),
 'C':bar((.866,.632),(.866,.792),(.756,.885),(.325,.885),(.12,.692),(.12,.314),(.33,.124),(.75,.124),(.864,.241),(.864,.368)),
 'E':fill(bar((.867,.891),(.128,.891),(.128,.111),(.867,.111)),X)
}
rng=random.Random(754)
def digit(n,p):
    w=.151+rng.uniform(-.009,.011)
    poly=p.buffer(.018,quad_segs=1).buffer(-.018,quad_segs=1).simplify(.004)
    out=[]
    def serialize(q):
        if q.area<.00018:return
        if q.geom_type!='Polygon':
            if hasattr(q,'geoms'):
                for part in q.geoms:serialize(part)
            return
        q=orient(q,sign=1.)
        out.append([(round(x-.5,5),round(y-.5,5)) for x,y in list(q.exterior.coords)[:-1]])
    for i in range(-1,9):
        for j in range(-1,9):
            A=box(i*w+.006,j*w+.006,(i+1)*w-.006,(j+1)*w-.006)
            if (i*2+j*3+len(out))%7 in (0,1):
                z=i*w;y=j*w;u=w*.966
                A=Polygon([(z+.006,y+.006),(z+u-.007,y+.006),(z+.006,y+u-.007)])
                B=Polygon([(z+u,y+.016),(z+u,y+u),(z+.016,y+u)])
                serialize(B.intersection(poly))
            serialize(A.intersection(poly))
    return out
result={n:digit(n,p) for n,p in paths.items()}
(Path(__file__).resolve().parents[1]/'type/laudes.json').write_text(json.dumps(result,ensure_ascii=False))
print({n:len(p) for n,p in result.items()})
