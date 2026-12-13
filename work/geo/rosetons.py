"""Carve crystalline splays from the measured perimeter of each of the 55 openings.
Retain the bronze rebates, glazing and UVs from the original bundles.
The extra low ridges mark the junctions of the concave ruled surfaces."""
import numpy as np
import shapely as sh
from scipy.spatial import cKDTree
from pathlib import Path
base=Path(__file__).resolve().parents[1]/'photography'
for stem in ['passion','nativity']:
    d=np.load(base/(stem+'_lights.npz'))
    v,uv,f,m=[d[k] for k in ('v','uv','f','m')]
    mask=~((m==0)&(v[f][:,:,1]==0).all(axis=1))
    f=f[mask].tolist();m=m[mask].tolist()
    ids=np.where(v[:,1]==0)[0]
    outer=v[ids[:4]][:,[0,2]].astype(float)
    ext=sh.Polygon(outer)
    aims=ids[4:].reshape(-1,48)
    q=v[aims][:,:,[0,2]].astype(float)
    pad=[];rels={};rings=[]
    xyz=list(v.astype(float))
    for j in range(len(q)):
        r=q[j]
        o=r.mean(axis=0)
        traj=np.roll(r,-1,0)-np.roll(r,1,0)
        n=np.column_stack([-traj[:,1],traj[:,0]])
        n/=np.linalg.norm(n,axis=1,keepdims=True)
        if ((r-o)*n).sum()<0:n=-n
        # Pointed geometry between the arches, and a gentler flare in the rose.
        angles=np.arctan2((r[:,1]-o[1])/np.ptp(r[:,1]), (r[:,0]-o[0])/np.ptp(r[:,0]))
        l=6 if j>=18 else 4
        star=1.-np.arccos(.99995*np.cos(angles*l))/np.pi
        if j<18:star=np.maximum(star,np.clip(n[:,1]*.938,0,1))
        rest=sh.multilinestrings(np.concatenate([np.delete(q,j,axis=0),np.delete(q,j,axis=0)[:,:1]],axis=1))
        ds=sh.distance(sh.points(r),rest)
        dw=sh.distance(sh.points(r),ext.boundary)
        dist=np.minimum(np.minimum(.459*ds,.891*dw),(.097+.086*star)*(.653 if j>=42 else 1.0))
        for k in range(4):
            # Avoid folding the lip at the foot of a narrow rectangular light.
            dist=np.minimum(dist,np.minimum(np.roll(dist,1),np.roll(dist,-1))+.023)
        edge=r+dist[:,None]*n
        if not sh.Polygon(edge).is_valid:raise RuntimeError(('unclosed',stem,j))
        pad.append(edge)
        previous=aims[j]
        for h,lo,high in [(.113,-.021,-.045),(.532,-.064,-.118),(.983,-.092,-.159),(1.,-.086,-.148)]:
            z=(lo+(high-lo)*star**1.36)*np.clip(dist/.087,.53,1.32)
            p=r+(edge-r)*h
            idx=np.arange(48)+len(xyz)
            extra=np.column_stack([p[:,0],z,p[:,1]])
            xyz.extend(extra)
            for i,a in enumerate(idx):
                b=idx[i-1]
                f.extend([[previous[i-1],previous[i],a],[a,b,previous[i-1]]])
                m.extend([0,0])
            previous=idx
        for i,pt in zip(idx,edge):rels[tuple(pt)]=int(i)
    for i,pt in zip(ids[:4],outer):rels[tuple(pt)]=int(i)
    line=[]
    for i,a in enumerate(outer):
        b=outer[(i+1)%4];n=int(np.linalg.norm(b-a)*8.24)
        line.append(a)
        for j in range(1,n):
            pt=a+(b-a)*j/n
            # Chamfered bedding at the edges. Avoid the fan from a long frame edge.
            rels[tuple(pt)]=len(xyz)
            xyz.append((pt[0],-.106+.009*np.sin(pt[1]*2.262),pt[1]))
            line.append(pt)
    polygon=sh.Polygon(line,pad)
    assert polygon.is_valid,sh.is_valid_reason(polygon)
    flats=sh.constrained_delaunay_triangles(polygon)
    def pt(x,y,depth):
        k=len(xyz);xyz.append([x,depth,y]);return k
    for tri in flats.geoms:
        coords=np.array(tri.exterior.coords[:-1])
        a,b,c=[rels[tuple(w)] for w in coords]
        p,q,r=[np.array(xyz[h]) for h in (a,b,c)]
        if np.cross(q-p,r-p)[1]>0:p,q,a,b=q,p,b,a
        if tri.area>.037 and max(np.abs(p-q))<1. and max(np.abs(p-r))<1.:
            w=(p+q+r)/3;mid=pt(w[0],w[2],w[1]-.039)
            f.extend([[a,b,mid],[b,c,mid],[c,a,mid]]);m.extend([0,0,0])
        else:f.append([a,b,c]);m.append(0)
    uv=np.pad(uv,[(0,len(xyz)-len(v)),(0,0)])
    np.savez_compressed(base/(stem+'_relief.npz'),v=np.array(xyz,dtype='f'),uv=uv,f=np.array(f,dtype='i'),m=np.array(m,dtype='i'))
    print(stem,len(f),len(xyz),sh.area(polygon))

