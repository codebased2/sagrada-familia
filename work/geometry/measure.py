from xml.etree import ElementTree as E
import numpy as np, json
from pathlib import Path
from pyproj import Geod
from shapely import Polygon
from shapely.ops import linemerge
g=Geod(ellps='WGS84')
root=E.parse('sources/area.osm').getroot()
origin=(2.1743496,41.4035891)
pts={n.get('id'):(float(n.get('lon')),float(n.get('lat'))) for n in root.findall('node')}
def local(p):
 a,b,dist=g.inv(*origin,*p)
 phi=np.radians(a-44.)
 return (np.cos(phi)*dist,-np.sin(phi)*dist)
tags=lambda n:{t.get('k'):t.get('v') for t in n.findall('tag')}
ways={n.get('id'):[local(pts[tag.get('ref')]) for tag in n.findall('nd')] for n in root.findall('way')if n.get('id')}
rows={}
extra={'16329178':'Cloister wing','359084987':'Crossing lower stage','359084975':'Crossing middle stage','359084993':'Jesus stage A','359084990':'Jesus stage B','359084991':'Jesus stage C','359084980':'Jesus stage D','359084983':'Jesus stage E'}
def record(name,xy,tag):
 p=Polygon(xy)
 assert p.is_valid and p.area>0,name
 c=p.centroid;dim=np.ptp(np.array(xy),axis=0)
 rows[name]=dict(osm=tag.tag+'/'+tag.get('id'),centroid=np.round([c.x,c.y],3).tolist(),bbox=np.round(dim,3).tolist(),area=round(p.area,2),boundary=np.round(xy,3).tolist())
 print(name,rows[name]['centroid'],rows[name]['bbox'])
for tag in root.findall('way')+root.findall('relation'):
 if tag.get('id') not in ['9194723','16329170','16329171','16329172','16329173','16329174','16329175','359084982','1207779418','1207779425','1207779426','1207779427','1207779428','1207779434','1207779435','1207779436','1207779437','1207779447','1207779448','1207779469','661321474','132513667'] and tag.get('id') not in extra:continue
 name=tags(tag).get('name',extra.get(tag.get('id'),'crossing'))
 if tag.tag=='way':points=ways[tag.get('id')]
 else:
  lines=[ways[t.get('ref')]for t in tag.findall('member') if t.get('role')=='outer' and t.get('ref')in ways]
  curve=linemerge(lines)
  if curve.geom_type=='MultiLineString':
   assert all(v.is_closed for v in curve.geoms)
   curves=sorted(curve.geoms,key=lambda l: -Polygon(l.coords).area)
   curve=curves.pop(0)
   for i,l in enumerate(sorted(curves,key=lambda l:Polygon(l.coords).centroid.y)):
    label='Passion' if Polygon(l.coords).centroid.x<0 else 'Nativity'
    record(f'{label} detached pier {i+1}',list(l.coords),tag)
  points=list(curve.coords)
 record(name,points,tag)
Path('data/plan.json').write_text(json.dumps({'author':'OpenStreetMap contributors','license':'Open Database Licence v1.0','attribution':'https://www.openstreetmap.org/copyright','origin':origin,'clockwise_bearing_of_x':44,'clockwise_bearing_of_y':314,'units':'metres','origin_order':'longitude,latitude','measurement_note':'Centroids and outer plan rings in church axes. Excludes internal holes. OSM parts may depict intermediate stages or a proposal. Use official publications for vertical dimensions.','shapes':rows},ensure_ascii=False,indent=1))
