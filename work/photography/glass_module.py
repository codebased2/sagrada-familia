"""Generate two UV-registered relief studies. Requires numpy and shapely 2.1 or later."""
import csv
from pathlib import Path
from collections import Counter,defaultdict
from shapely import Polygon, constrained_delaunay_triangles
import numpy as np
from registration import fit_uv,sample
from itertools import pairwise
import sys

def loop_offset(a,dist):
    # Input winding is clockwise in the XZ elevation.
    dif=np.roll(a,-1,axis=0)-a
    tangent=dif/np.linalg.norm(dif,axis=1)[:,None]
    normal=np.c_[-tangent[:,1],tangent[:,0]]
    bisector=normal+np.roll(normal,1,axis=0)
    return a+dist*bisector/(normal*bisector).sum(axis=1)[:,None]

def scene(face,proxy=False):
    read=lambda file: [d for d in csv.DictReader(open(file)) if d['face']==face]
    apertures=read('glass_outlines.csv')
    k=apertures[0]['id']
    features=list(dict.fromkeys(d['feature'] for d in apertures))
    shape=np.array([[float(d['x_pitch']),float(d['z_pitch'])] for d in apertures]).reshape(-1,48,2)
    uv=np.array([[float(d['u']),float(d['v'])] for d in apertures]).reshape(-1,48,2)
    guide=read('glass_corners.csv')
    H=fit_uv([[float(r['u']),float(r['v'])] for r in guide])
    occluded={d['feature'] for d in read('glass_colors.csv') if float(d['visible_fraction'])<.985}
    def project(x,z):return sample(H,(x+3.6)/7.2,(z+.2)/18.2)
    meshes=defaultdict(list)
    vertices=[]; maps=[]
    def point(x,y,z,tex=None):
        if tex is None:tex=project(x,z)
        vertices.append((x,y,z));maps.append(tex)
        return len(vertices)
    def connect(top,bottom,mat):
        assert len(top)==len(bottom)
        for a,b,c,d in zip(top,np.roll(top,-1),np.roll(bottom,-1),bottom):
            meshes[mat].append((a,b,c,d))
    # The visible ring diameters come from the photographs. Depth and reveal profile are schematic.
    bounds=np.array([[-3.62,-.2],[3.62,-.2],[3.62,18.22],[-3.62,18.22]])
    layers=[(.092,0),(.079,-.008),(.022,-.131),(.013,-.145),(.008,-.156),(0,-.163),(0,-.282)]
    fronts=[]; backs=[]
    exterior=[[point(x,y,z) for x,z in bounds] for y in [0.,-.282]]
    connect(*exterior,'stone')
    for j,p in enumerate(shape):
        bands=[loop_offset(p,delta) for delta,_ in layers]
        indices=[[point(x,y,z) for x,z in band] for band,(_,y) in zip(bands,layers)]
        fronts.append((bands[0],indices[0]));backs.append((bands[-1],indices[-1]))
        for step,(a,b) in enumerate(pairwise(indices)):
            connect(a,b,'stone' if step<3 else 'lead')
    for boundary,rings,front in [(exterior[0],fronts,True),(exterior[1],backs,False)]:
        polygon=Polygon(bounds,holes=[a for a,_ in rings])
        assert polygon.is_valid
        identifiers={tuple(p):idx for a,ix in [(bounds,boundary),*rings] for p,idx in zip(a,ix)}
        for tri in constrained_delaunay_triangles(polygon).geoms:
            indices=[identifiers[x] for x in list(tri.exterior.coords)[:3]]
            if bool(tri.exterior.is_ccw)==front:indices.reverse()
            meshes['stone'].append(tuple(indices))
    # Check every stone and metal edge for paired winding and a closed wall.
    directed=Counter((u,v) for mat in ('stone','lead') for f in meshes[mat] for u,v in zip(f,(*f[1:],f[0])))
    assert all(directed[b,a]==1 and n==1 for (a,b),n in directed.items())
    euler=len(vertices)-len(directed)//2+len(meshes['stone'])+len(meshes['lead'])
    assert euler==2-2*len(shape)
    # Fan each light from its centroid. Keep UVs on the source glass side of the metal rim.
    for j,p in enumerate(shape):
        ref=features[j];blocked=ref in occluded
        source=j
        if blocked and proxy:
            source=features.index('R'+str((int(ref[1:])+5)%12+1))
            assert features[source] not in occluded
        centroid=p.mean(axis=0)
        center_texture=uv[source].mean(axis=0)
        coords=center_texture+.982*(uv[source]-center_texture)
        ring=[point(x,-.19,z,tex) for (x,z),tex in zip(p,coords)]
        center=point(centroid[0],-.19,centroid[1],center_texture)
        mat=('glass_proxy' if proxy else 'glass_occluded') if blocked else 'glass'
        for a,b in zip(ring,np.roll(ring,-1)):
            meshes[mat].append((a,b,center))
    assert all(0<u<1 and 0<v<1 for u,v in maps)
    V=np.array(vertices)
    tris=np.array([f[:3] for ff in meshes.values() for f in ff])-1
    n=np.cross(V[tris[:,1]]-V[tris[:,0]],V[tris[:,2]]-V[tris[:,0]])
    assert np.linalg.norm(n,axis=1).min()>1e-9
    print(face,len(vertices),'vertices',sum(len(f) for f in meshes.values()),'faces',len(features),'openings',euler,'wall Euler characteristic',len(occluded),'partly obscured')
    return k,vertices,maps,meshes

def write(face,proxy=False):
    k,vertices,maps,meshes=scene(face,proxy)
    root='glass_'+face.lower()+('_proxy' if proxy else '')
    with open(root+'.obj','w') as obj:
        obj.write('# Relative pitch units. Y up. Front toward -Z. See registration.md for occlusion and depth notes.\n')
        obj.write('mtllib '+root+'.mtl\no '+root+'\n')
        for x,y,z in vertices:obj.write(f'v {x:.6f} {z:.6f} {-y:.6f}\n')
        for u,v in maps:obj.write(f'vt {u:.7f} {v:.7f}\n')
        for material,F in meshes.items():
            obj.write(f'usemtl {face}_{material}\ns off\n')
            for f in F:obj.write('f '+' '.join(f'{i}/{i}' for i in f)+'\n')
    with open(root+'.mtl','w') as m:
        for mat in meshes:
            m.write(f'newmtl {face}_{mat}\n')
            if mat=='stone':m.write('Kd 0.44 0.35 0.26\nKs 0.022 0.022 0.022\nNs 12\n')
            elif mat=='lead':m.write('Kd 0.038 0.034 0.028\nKs 0.14 0.14 0.14\nNs 40\n')
            else:m.write(f'Kd 1 1 1\nmap_Kd raw/{k}.jpg\nKs 0.03 0.03 0.03\nNs 48\n')
            m.write('\n')
if __name__=='__main__':
    for face in ['Nativity','Passion']:write(face,'--proxy' in sys.argv)
