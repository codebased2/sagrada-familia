"""Read the local licensed 3D people sample for casting tests. Coordinates in m, -Y front."""
from pathlib import Path
import numpy as np
from zipfile import ZipFile
import io
import re,sys
base=Path(__file__).resolve().parent
def scan(k):
 p=base/'scans'/str(k)
 ar=ZipFile(p/'remote.zip')
 files=ar.namelist()
 images=ar
 if not any(n.lower().endswith('.obj') for n in files):
    images=ZipFile(io.BytesIO(ar.read(next(n for n in files if n.lower().endswith('tex.zip')))))
    ar=ZipFile(io.BytesIO(ar.read(next(n for n in files if n.lower().endswith('objmtl.zip')))))
 obj=next(n for n in ar.namelist() if n.lower().endswith('.obj'))
 v=[];f=[];t=[];uv=[]
 for line in ar.read(obj).decode(errors='replace').splitlines():
    parts=line.split()
    if not parts:continue
    if parts[0]=='v':
        x,y,z=map(float,parts[1:4]);v.append((x*.01,-z*.01,y*.01))
    elif parts[0]=='vt':t.append(tuple(map(float,parts[1:3])))
    elif parts[0]=='f':
        pairs=[x.split('/') for x in parts[1:]]
        for j in range(1,len(pairs)-1):
            f.append([(int(pairs[n][0])-1 if int(pairs[n][0])>0 else len(v)+int(pairs[n][0])) for n in (0,j,j+1)])
            uv.append([(int(pairs[n][1])-1 if int(pairs[n][1])>0 else len(t)+int(pairs[n][1])) for n in (0,j,j+1)])
 v=np.array(v,'f');f=np.array(f,'i');t=np.array(t,'f');uv=np.array(uv,'i')
 print(k,len(f),v.min(0),v.max(0))
 np.savez_compressed(p/'body.npz',v=v,f=f,uv=t[uv])
 for tag in ['D','R','N']:
    name=next((n for n in images.namelist() if ('_'+tag+'_8k.') in n),None)
    if name:
        dst=p/Path(name).name
        if not dst.exists():dst.write_bytes(images.read(name))
def head(name):
 v,f,uv=[np.load(base/'scans'/str(name)/'body.npz')[n] for n in ('v','f','uv')]
 from PIL import Image
 import cv2
 src=cv2.imread(str(next((base/'scans'/str(name)).glob('*_D_8k.jpg'))))
 if str(name)=='17510':
    f0=v[f].mean(1);keep=(f0[:,0]<.088)&(f0[:,1]>-.17)
    f=f[keep];uv=uv[keep]
 ztop=v[f,2].max()
 col=uv.mean(1)
 col=src[((1-col[:,1])*len(src)).astype(int)%len(src),(col[:,0]*src.shape[1]).astype(int)%src.shape[1]]
 top=(v[:,2]>ztop-.221)&(v[:,2]<=ztop+.001)
 faces=(v[f,2]>ztop-.364).any(axis=1)
 print('upper',v[top].min(0),v[top].max(0))
 center=np.median(v[top],axis=0);print('median',center)
 im=np.full((527,1536,3),185,'B')
 for i in range(3):
    part=im[:,i*512:(i+1)*512]
    pos=v-center;z=(ztop-v[:,2])*1263+20
    a=i*np.pi*.5-np.pi*.5
    x=pos[:,0]*np.cos(a)+pos[:,1]*np.sin(a)
    y=-pos[:,0]*np.sin(a)+pos[:,1]*np.cos(a)
    pt=np.stack([x*1263+256,z],1)
    m=v[f].mean(1)[:,2]>ztop-.408
    idx=np.flatnonzero(m)
    for ix in idx[np.argsort(-y[f[idx]].mean(1))]:
        cv2.fillConvexPoly(part,np.rint(pt[f[ix]]).astype('i'),col[ix].tolist(),cv2.LINE_AA)
    for j in range(0,41,4):
        p=int(20+j*12.63)
        cv2.line(part,(0,p),(69,p),(18,73,114))
        cv2.putText(part,'%.2f'%(ztop-j*.01),(7,p-4),0,.413,(18,73,114),1,16)
 cv2.imwrite(str(base.parent/'qa'/('screen-'+str(name)+'.jpg')),im)
if __name__=='__main__':
 for k in sys.argv[1:]:
    scan(k);head(k)

