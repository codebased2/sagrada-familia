"""Calculate projection grid UVs for known four-point chart anchors."""
import csv
import numpy as np
from report import tabulate
from pathlib import Path
def fit_uv(corners):
    # coordinates given as extracted 0..1 U,V, BL BR TR TL
    M=[];Y=[]
    for (x,y),(u,v) in zip(((0,0),(1,0),(1,1),(0,1)),corners):
        M+=[[x,y,1,0,0,0,-x*u,-y*u],[0,0,0,x,y,1,-x*v,-y*v]]
        Y+=[u,v]
    H=np.append(np.linalg.solve(M,Y),[1]).reshape(3,3)
    return H
def sample(H,x,y):
    v=H@np.asarray([x,y,1.]);return v[:2]/v[2]
def grid(name,root='',divx=12,divy=18):
    src=Path(root+name+'_corners.csv')
    groups={}
    for d in csv.DictReader(src.open()):
        ref=(d['id'],d['face'])
        groups.setdefault(ref,{})[d['corner']]=(float(d['u']),float(d['v']))
    out=[]
    for (k,face),points in groups.items():
        corners=[points[n] for n in ['BL','BR','TR','TL']]
        H=fit_uv(corners)
        for (x,y),point in zip([(0,0),(1,0),(1,1),(0,1)],corners):
            assert np.max(abs(sample(H,x,y)-point))<.00001
        for j in range(divy+1):
            for i in range(divx+1):
                u,v=sample(H,i/divx,j/divy)
                if not(0<=u<=1 and 0<=v<=1):raise ValueError((face,u,v))
                out.append(dict(id=k,face=face,ix=i,iy=j,fx=round(i/divx,6),fy=round(j/divy,6),u=round(u,7),v=round(v,7)))
    tabulate(out,root+name+'_grid.csv')
    print(src,len(groups),'surfaces',len(out),'samples with exact corner registration')
if __name__=='__main__':
    import sys
    grid(sys.argv[1],sys.argv[2] if len(sys.argv)>2 else '')
