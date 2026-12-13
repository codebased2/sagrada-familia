from xml.etree import ElementTree as E
import math
import numpy as np
from pathlib import Path
import json
root=E.parse('sources/area.osm').getroot()
tags=lambda n:{t.get('k'):t.get('v') for t in n.findall('tag')}
pts={n.get('id'):(float(n.get('lon')),float(n.get('lat'))) for n in root.findall('node')}
center=np.array([2.174385,41.40363])
s=np.array([83400,111060])
W=[]
for n in root.findall('way'):
 d=tags(n)
 if not ('building' in d or 'building:part' in d or 'man_made' in d or 'tower:type' in d):continue
 coords=np.array([pts[tag.get('ref')] for tag in n.findall('nd')]);p=(coords-center)*s
 if np.linalg.norm(p.mean(axis=0))>76:continue
 W.append([n.get('id'),coords.tolist(),d])
 print(n.get('id'), len(coords), np.round(p.mean(axis=0),2),np.round(np.ptp(p,axis=0),2),str(d)[:200])
Path('data/ways.json').write_text(json.dumps(W,ensure_ascii=False,indent=1))
