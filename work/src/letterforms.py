"""Sectioned Roman capitals for carved and inset masonry."""
from pathlib import Path
import numpy as np,string,json,shapely as shp
from shapely.geometry import Polygon
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.basePen import BasePen
root=Path(__file__).resolve().parent.parent/'type'
f=TTFont(root/'Cinzel.ttf')
f=instantiateVariableFont(f,dict(wght=816))
gl=f.getGlyphSet()
class Reader(BasePen):
    def __init__(self):super().__init__(gl);self.contours=[]
    def _moveTo(self,p):self.contours+=[[p]]
    def _lineTo(self,p):self.contours[-1].append(p)
    def _qCurveToOne(self,p1,p2):
        p0=np.array(self.contours[-1][-1])
        for t in [.25,.5,.75,1.]:
            self.contours[-1].append(p0*(1-t)**2+np.array(p1)*(2*t*(1-t))+np.array(p2)*(t*t))
    def _curveToOne(self,p1,p2,p3):
        p0=np.array(self.contours[-1][-1])
        for t in [.2,.4,.6,.8,1.]:
            self.contours[-1].append(p0*(1-t)**3+np.array(p1)*(3*t*(1-t)**2)+np.array(p2)*(3*t*t*(1-t))+np.array(p3)*(t**3))
    def _closePath(self):pass
out={}
for letter in string.ascii_uppercase+string.digits+'ÁÈÉÍÀÓÚÇ·':
    if ord(letter) not in f.getBestCmap():continue
    g=gl[f.getBestCmap()[ord(letter)]];p=Reader();g.draw(p)
    poly=Polygon()
    for contour in p.contours:
        if len(contour)<3:continue
        poly=poly.symmetric_difference(Polygon(contour).buffer(0))
    poly=poly.simplify(2.).buffer(0)
    w=g.width;h=f['OS/2'].sCapHeight
    def convert(pts):return [[round((x-w*.5)/h,5),round(y/h-.5,5)] for x,y in pts]
    edges=[]
    for q in shp.get_parts(poly):
        q=shp.orient_polygons(q,exterior_cw=False)
        edges+=[convert(q.exterior.coords[:-1])]+[convert(i.coords[:-1]) for i in q.interiors]
    tr=[convert(shp.orient_polygons(q).exterior.coords[:3]) for q in shp.get_parts(shp.constrained_delaunay_triangles(poly))]
    out[letter]=[round(w/h,5),tr,edges]
(root/'capital.json').write_text(json.dumps(out,separators=(',',':')))
print(len(out),h)

