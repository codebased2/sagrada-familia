from pathlib import Path
import requests, json
ua={'User-Agent': 'BasilicaReference/1.0 (digital architectural reconstruction; one small map extract)'}
url='https://api.openstreetmap.org/api/0.6/map?bbox=2.1697,41.4023,2.1793,41.4055'
r=requests.get(url,headers=ua,timeout=45)
print(r.status_code,r.headers.get('content-type'),len(r.content));print(r.text[:140])
if r.status_code==200:
 Path('sources/area.osm').write_bytes(r.content);Path('data/area_source.txt').write_text(url)
else:
 url='https://overpass-api.de/api/interpreter'
 q='[out:xml][timeout:30];(way["building"](41.4023,2.1697,41.4055,2.1793);way["building:part"](41.4023,2.1697,41.4055,2.1793);way["highway"](41.4023,2.1697,41.4055,2.1793););(._;>;);out body;'
 r=requests.get(url,params={'data':q},headers=ua,timeout=45)
 print(r.status_code,r.headers.get('content-type'),len(r.content));print(r.text[:140])
 if r.status_code==200:Path('sources/area.osm').write_bytes(r.content);Path('data/area_source.txt').write_text(r.url)
