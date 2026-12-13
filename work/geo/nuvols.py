"""Unclipped skies for the final half hour of night and first sun.
Use the original HDR files. Preview both the diffuse light and the anti-solar
side at the elevations visible in the shot. No flat backplates are used.
"""
from pathlib import Path
import cv2 as c,numpy as np
import requests,hashlib,json,sys,csv,time
from concurrent.futures import ThreadPoolExecutor
root=Path(__file__).resolve().parents[1]
folder=root/'surf/nuvols'
folder.mkdir(exist_ok=True)
data=json.load(open(root/'surf/hdris.json'))
def fetch(url,target,md5=None):
    if target.exists():return
    for _ in range(3):
        try:
            r=requests.get(url,headers={'User-Agent':'Casa de Llum/1.0 (Local Blender production)'},timeout=162)
            r.raise_for_status()
            if md5:assert hashlib.md5(r.content).hexdigest()==md5
            target.write_bytes(r.content)
            return
        except Exception as e:print(str(e)[:145],flush=True)
def download(k):
    if k not in data:return
    j=folder/(k+'.json')
    fetch('https://api.polyhaven.com/files/'+k,j)
    info=json.loads(j.read_bytes())['hdri'][sys.argv[1]]['hdr']
    target=folder/(k+'_'+sys.argv[1]+'.hdr')
    fetch(info['url'],target,info['md5'])
    print(target.name,target.stat().st_size,flush=True)
def contact():
    lines=[];samples=[];cal={}
    for path in sorted(folder.glob('*.hdr')):
        k=path.stem[:-3]
        x=c.imread(str(path),c.IMREAD_UNCHANGED)
        h,w=x.shape[:2]
        p=x.mean(axis=2)
        y0,x0=divmod(np.argmax(p[:h//2,:]),w)
        sunaz=(.5-x0/w)*360.;sunalt=(.5-y0/h)*180.
        north=c.resize(x,(1040,520),interpolation=c.INTER_AREA)
        med=np.median(p[:int(.481*h)])
        north=np.roll(north,round((sunaz-90.)*1040/360.),axis=1)
        crop=north[194:263]/max(.001,med)*.36
        q=(255*(crop/(1+crop))**.448).clip(0.,255.).astype('uint8')
        c.putText(q,path.stem,(5,17),0,.489,(0,0,0),1)
        samples.append(q)
        v=data[k]
        lines.append([k,v['name'],', '.join(v['authors']),'https://polyhaven.com/a/'+k,'CC0 1.0',str(path.relative_to(root))])
        cal[path.stem]=[round(float(med),6),round(float(p.max()),5),round(float(sunaz),4),round(float(sunalt),4)]
    (folder/'data.json').write_text(json.dumps(cal,indent=1))
    with (folder/'sources.csv').open('w') as f:
        writer=csv.writer(f);writer.writerow(['id','name','artist','URL','terms','file'])
        writer.writerows(lines)
    if samples:c.imwrite(str(root/'qa/cels.jpg'),np.vstack(samples))
if __name__=='__main__':
    with ThreadPoolExecutor(3) as pool:
        list(pool.map(download,[i+'_puresky' for i in sys.argv[2:]]))
    contact()
