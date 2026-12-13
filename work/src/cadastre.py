from pathlib import Path
import re,zipfile,numpy as np, math,statistics,collections,json,cv2,sys,random
from pyproj import Transformer
from shapely.geometry import Polygon
from shapely.geometry.polygon import orient
from shapely import make_valid
p=Path("city")
ct=Transformer.from_crs(4326,25831,always_xy=True)
ox,oy=ct.transform(2.1743496,41.4035891)
# Unit X points towards Nativity. Site rotated by grid convergence.
a=math.radians(43.5); ca=math.cos(a);sa=math.sin(a)
basis=np.array(((ca,-sa),(sa,ca)))
def local(points):return (points-[ox,oy]) @ basis
def elements(z,m):
    buffer=b''
    while True:
        block=z.read(1<<20)
        if not block:break
        arr=(buffer+block).split(m)
        buffer=arr.pop()
        yield from arr
def get(b,name):
    found=re.search(b'<[^ <>]+:'+name+b'[^>]*>([^<]+)',b)
    return found[1].strip() if found else b''
z=zipfile.ZipFile(p/'bcn.zip')
years={}
for line in elements(z.open(next(n for n in z.namelist() if n.endswith('building.gml'))),b'</bu-ext2d:Building>'):
    ref=get(line,b'localId'); y=get(line,b'beginning')[:4]
    if ref:years[ref]=int(y) if y.isdigit() else 0
print('Catalogue years',len(years),sum(bool(y) for y in years.values()),(ox,oy),flush=True)
records=[];hits=collections.Counter();R=random.Random(78)
tiles=list(p.glob('blanc_i_negre_1945*jpg'))
gray=cv2.imread(str(tiles[0]),0)
for line in elements(z.open(next(n for n in z.namelist() if n.endswith('buildingpart.gml'))),b'</bu-ext2d:BuildingPart>'):
    ref=get(line,b'localId').split(b'_')[0]
    floor=get(line,b'numberOfFloorsAboveGround')
    if not floor or not floor.isdigit():continue
    floor=int(floor)
    if floor<1:continue
    y=years.get(ref,0)
    for s in re.findall(rb'<gml:PolygonPatch[^>]*>(.*?)</gml:PolygonPatch>',line,re.S):
        pts=np.fromstring(get(s,b'posList'),sep=' ')
        if len(pts)<8:continue
        if abs(pts[0]-ox)>2290 or abs(pts[1]-oy)>2290:continue
        xy=pts.reshape((-1,2))
        coords=local(xy);x0,y0=coords[0]
        dist=math.hypot(x0,y0)
        if dist>2250:continue
        if dist>1300 and floor<3:continue
        shape=Polygon(coords)
        if not shape.is_valid:shape=shape.buffer(0)
        if shape.is_empty or shape.geom_type!='Polygon' or shape.area<(3 if dist<350 else (22 if dist<900 else 50)):continue
        if dist>400:shape=shape.simplify(.54 if dist<950 else 1.28)
        cx,cy=shape.centroid.coords[0]
        if abs(cx)<55 and -65<cy<46:continue
        if abs(cx)<56 and (-65<cy<50) and dist<86:continue
        if max(abs(cx),abs(cy))<15:continue
        xs=orient(shape,sign=1.0).exterior.coords[:-1]
        if len(xs)<3:continue
        idx=ref.decode('latin1')
        if not y or y<1200 or y>2026:y=random.Random(idx).randint(1915,1985)
        hits[round(dist/250)*250]+=1
        records.append([idx,y,floor,[[round(x,2),round(yy,2)] for x,yy in xs]])
print('Building parts',len(records),hits)
if not records:sys.exit(1)
print('dated',collections.Counter(a[1]//20*20 for a in records))
(p/'parts.json').write_text(json.dumps(dict(basis=basis.tolist(),origin=(ox,oy),parts=records),separators=(',',':')))
image=cv2.imread(str(p/'color_2025_512.jpg'))
for idx,y,n,coords in records:
    pts=(np.array(coords)@basis.T+np.array([ox-430987,oy-4583894]))*[4,-4]+2048
    cv2.polylines(image,[pts.astype('int32')],True,(0,208,255) if y>1940 else (255,230,30),1,cv2.LINE_AA)
cv2.imwrite('qa/cadastre.jpg',cv2.resize(image[1248:2848,1248:2848],(960,960),interpolation=cv2.INTER_AREA))

