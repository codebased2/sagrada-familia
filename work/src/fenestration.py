"""Aperture register from two calibrated, CC0 colour studies, Triptychon. Store geometry alone."""
import numpy as np,json
from pathlib import Path
base=Path(__file__).resolve().parents[1]/'photography'
for side in ['nativity','passion']:
    pts=[];uv=[];f=[];mi=[]
    for line in (base/f'glass_{side}.obj').read_text().splitlines():
        d=line.split()
        if not d:continue
        if d[0]=='v':pts.append(list(map(float,d[1:4])))
        if d[0]=='vt':uv.append(list(map(float,d[1:3])))
        if d[0]=='usemtl':mat=0 if 'stone' in d[1] else 1 if 'lead' in d[1] else 2 if 'occluded' not in d[1] else 3
        if d[0]=='f':
            ids=[int(q.split('/')[0])-1 for q in d[1:]]
            for j in range(2,len(ids)):
                f.append((ids[0],ids[j-1],ids[j]));mi.append(mat)
    pts=np.array(pts,np.float32);uv=np.array(uv,np.float32)
    # Model faces toward the nave. Horizontal pitch and vertical pitch remain independent.
    p=pts[:,[0,2,1]]*np.float32([.714,1.981,.689])
    np.savez_compressed(base/f'{side}_lights.npz',v=p,uv=uv,f=np.array(f,np.int32),m=np.array(mi,np.int32))
    print(side,p.min(axis=0),p.max(axis=0),len(mi))

