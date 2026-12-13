"""One consecutive path trace per device with parallel verified picture cartridges."""
from roll import *
import subprocess,sys,os,datetime,threading
gpu,name,key,lo,hi,spp,batch,plan=sys.argv[1:9]
lo=int(lo);hi=int(hi);spp=int(spp);batch=int(batch)
folder=ROOT/'render'/key
edit=ROOT/'edit'/key
for d in [folder,edit]:d.mkdir(exist_ok=True,parents=True)
def filehash(f):
    with open(f,'rb') as inp:return hashlib.file_digest(inp,'sha256').hexdigest()
stamp=dict(scene=name,stem=key,first=lo,last=hi,spp=spp,batch=batch,sha256=filehash(ROOT/'3d'/(name+'.blend')),plan=None if plan=='-' else filehash(ROOT/'farm'/plan))
data=edit/'take.json'
if data.exists():assert stamp==json.loads(data.read_text())
data.write_text(json.dumps(stamp,indent=1))
todo=[]
for a in range(lo,hi+1,batch):
    b=min(a+batch-1,hi);stem=edit/('%04d-%04d'%(a,b))
    v=stem.with_suffix('.mp4');j=stem.with_suffix('.json')
    if v.exists() and j.exists() and filehash(v)==json.loads(j.read_bytes())['sha256']:continue
    todo.append((a,b,stem))
if not todo:
    report('FINISHED',key,lo,hi)
    sys.exit(0)
print('START',gpu,name,key,lo,hi,spp,flush=True)
cmd=['./src/bl','projector',name,key,','.join(f'{a}:{b}' for a,b,_ in todo),'3840',str(spp),'png',plan]
with open(ROOT/'logs'/(key+'.log'),'a') as log:
    child=subprocess.Popen(cmd,stdout=log,stderr=subprocess.STDOUT)
    for a,b,stem in todo:
        while not (folder/f'{b:04d}.png').exists():
            if child.poll() is not None:
                if not (folder/f'{b:04d}.png').exists():raise RuntimeError('Terminated before frame '+str(b))
                break
            time.sleep(.5)
        encode(folder,a,b,stem)
        print('PROGRESS',key,b,hi,flush=True)
    assert child.wait()==0
report('FINISHED',key,lo,hi)

