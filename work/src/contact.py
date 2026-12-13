"""Reproducible preview contact sheets with retries for unavailable Metal kernel archives."""
from pathlib import Path
import os,subprocess as sp,time,sys
os.chdir(Path(__file__).resolve().parents[1])
def shoot(scene,batch,frames,width=1056,spp=9,fmt='jpg',compute='',limit=3):
    if compute:os.environ['CASA_COMPUTE']=compute
    for trial in range(limit):
        env={**os.environ}
        if trial>=1:env['CYCLES_METAL_DISABLE_BINARY_ARCHIVES']='1'
        if trial==2:env['CYCLES_METAL_ASYNC_PSO_CREATION']='0'
        with open('logs/'+batch+'_'+str(trial),'w') as log:
            r=sp.run(['./src/bl','render',scene,batch,str(frames),str(width),str(spp),fmt],env=env,stdout=log,stderr=sp.STDOUT)
        if r.returncode==0:break
        print('Attempt failed',trial,r.returncode,batch,flush=True)
    if r.returncode!=0:raise ValueError('Could not render '+str(batch))
    files=sorted(Path('render',batch).glob('[0-9]*.'+fmt))
    print(batch,len(files),'frames',flush=True)
    if fmt=='jpg':sp.run(['env/bin/python','src/pre.py','qa/'+batch+'.jpg','565','318','2',*files],check=True)
if __name__=='__main__':shoot(*sys.argv[1:])

