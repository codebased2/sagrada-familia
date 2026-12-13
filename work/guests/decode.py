"""Extract public, CC-licensed triangle meshes and maps, retaining unmodified source texture bytes."""
import numpy as np
import struct,io,json,sys
from pathlib import Path
from PIL import Image
from scipy.spatial.transform import Rotation
home=Path(__file__).resolve().parent
def decode(name):
 p=home/(name+'.glb')
 folder=home/name;folder.mkdir(exist_ok=True)
 data=p.read_bytes()
 n,=struct.unpack_from('<I',data,12);gl=json.loads(data[20:20+n])
 start=28+n
 def view(j):
    x=gl['bufferViews'][j]
    return x.get('byteOffset',0)+start,x['byteLength'],x.get('byteStride')
 def acc(k):
    a=gl['accessors'][k];o,l,s=view(a['bufferView'])
    d={5120:'int8',5121:'uint8',5122:'int16',5123:'uint16',5125:'uint32',5126:'float32'}[a['componentType']]
    b={'VEC3':3,'SCALAR':1,'VEC2':2,'VEC4':4}[a['type']]
    return np.ndarray((a['count'],b),dtype=d,buffer=data,offset=o+a.get('byteOffset',0),strides=(s,np.dtype(d).itemsize) if s else None)
 images=[]
 for m in gl['materials']:
    xid=m['pbrMetallicRoughness']['baseColorTexture']['index']
    im=gl['images'][gl['textures'][xid]['source']];o,l,s=view(im['bufferView'])
    bb=data[o:o+l]
    raw=Image.open(io.BytesIO(bb))
    file='m%02d.'%len(images)+('jpg' if raw.format=='JPEG' else 'png')
    (folder/file).write_bytes(bb)
    images.append(file)
 print(name,len(images),'sheets',raw.size)
 regions=[]
 def parse(j,tx):
    item=gl['nodes'][j]
    local=np.eye(4)
    if 'matrix' in item:local=np.array(item['matrix']).reshape(4,4).T
    else:
        local[:3,3]=item.get('translation',[0,0,0])
        rot=Rotation.from_quat(item.get('rotation',[0,0,0,1])).as_matrix()
        local[:3,:3]=rot@np.diag(item.get('scale',[1.,1.,1.]))
    T=tx@local
    if 'mesh' in item:
        m=gl['meshes'][item['mesh']]
        for el in m['primitives']:
            prm=el['attributes']
            v=acc(prm['POSITION']);uv=acc(prm['TEXCOORD_0']).copy();uv[:,1]=1.-uv[:,1]
            f=acc(el['indices']).reshape(-1,3)
            world=v@T[:3,:3].T+T[:3,3]
            regions.append((v,uv,f,el['material'],world))
    for child in item.get('children',[]):parse(child,T)
 for j in gl['scenes'][0]['nodes']:
    parse(j,np.array([[1.,0,0,0],[0,0,-1.,0],[0,1.,0,0],[0,0,0,1.]]))
 offset=0;allfaces=[]
 for v,uv,f,m,w in regions:
    allfaces.append(np.int32(f)+offset);offset+=len(v)
 v=np.vstack([k[0] for k in regions]);uv=np.vstack([k[1] for k in regions]);m=np.concatenate([np.full(len(k[2]),k[3],np.uint8) for k in regions]);w=np.vstack([k[4] for k in regions])
 def bounds(title,v):
    print(title, np.round(v.min(0),3),np.round(v.max(0),3),np.round(np.median(v,axis=0),2))
 bounds('local',v);bounds('world',w)
 print('bounds inner',np.round(np.percentile(w,[2,98],axis=0),2))
 print('vertical modes')
 for i in range(3):
    cnt,hist=np.histogram(w[:,i],bins=650);modes=np.argpartition(-cnt,5)[:5]
    print(np.round(hist[modes],2),cnt[modes])
 np.savez(folder/'survey.npz',local=v,v=w.astype('f'),uv=uv,f=np.vstack(allfaces),m=m,images=images)
if __name__=='__main__':
 for name in sys.argv[1:]:decode(name)
