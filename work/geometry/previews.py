from pathlib import Path
import ctypes as C
import numpy as np,trimesh as t,cv2
from PIL import Image,ImageDraw,ImageFont
Z=C.CDLL('./zbuf.dylib').zbuffer; Z.argtypes=[C.c_int]*3+[C.c_void_p]*4;Z.restype=None
def render(m,theta,phi,N=500):
 a,b=np.radians([theta,phi]); ca,sa=np.cos(a),np.sin(a);cb,sb=np.cos(b),np.sin(b)
 axis=np.array([[ca,sa,0],[sa*sb,-ca*sb,-cb],[sa*cb,-ca*cb,sb]])
 v=m.vertices@axis.T; vmax=v.max(axis=0);vmin=v.min(axis=0);v-=(vmax+vmin)/2;v*=.938*N/np.ptp(v[:,:2],axis=0).max();v[:,:2]+=N/2
 vv=np.ascontiguousarray(v,dtype=np.float32);ff=np.ascontiguousarray(m.faces,dtype=np.int32)
 d=np.full((N,N),-1e6,np.float32); f=np.full((N,N),-1,np.int32)
 Z(N,N,len(ff),vv.ctypes.data,ff.ctypes.data,d.ctypes.data,f.ctypes.data)
 nd=m.face_normals@axis.T
 nd*=np.where(nd[:,2:]<0,-1,1)
 lum=np.clip(0.31+.48*np.maximum(nd@[-.55,-.5,.68],0)+.16*np.maximum(nd@[.75,-.5,.42],0)-.07*nd[:,1],.09,1.0)
 depths=d.copy();depths[f<0]=0
 oc=np.zeros_like(d)
 for r in (.0025,.008,.017,.037):
  dd=cv2.GaussianBlur(depths,(0,0),N*r);oc+=np.clip((dd-d)/N/r-.15,0,1)*.09
 val=np.clip((lum[f]-oc),.032,1)
 im=(val[:,:,None]*[253,239,218]).astype(np.uint8)
 im[f<0]=[54,63,71]
 return Image.fromarray(im)
def load(p):
 if p.suffix.lower()=='.glb':
  sc=t.load_scene(p,process=False,allow_remote=False);m=sc.to_geometry()
  # glTF Y up to Z up
  m.apply_transform(t.transformations.rotation_matrix(np.pi/2,[1,0,0]))
  return m
 return t.load_mesh(p,process=False,allow_remote=False)
def sheet(forms,fname,angles=[(0,0),(90,0),(36,23),(0,90)],N=420):
 out=Image.new('RGB',(len(angles)*N,(N+30)*len(forms)),(34,43,51));draw=ImageDraw.Draw(out)
 for j,(name,src) in enumerate(forms):
  m=src if isinstance(src,t.Trimesh) else load(src)
  print(name,len(m.faces),m.bounds.tolist(),flush=True)
  draw.text((12,j*(N+30)+7),name+' | '+str(len(m.faces))+' triangles | extents '+str(np.round(m.extents,2)),fill=(255,255,255))
  for i,(theta,phi) in enumerate(angles):
   im=render(m,theta,phi,N*2);out.paste(im.resize((N,N),Image.Resampling.LANCZOS),(i*N,j*(N+30)+30))
 out.save(fname,quality=93)
if __name__=='__main__':
 forms=[(a,next((Path('models')/a).glob('*.stl'))) for a in ['2320260','505726','3143672','3619249']]
 sheet(forms,'refs/mesh_review.jpg',N=375)
 sheet([('Offlined',Path('models/Offlined/model.glb')),('3dmodelsosm',Path('models/ES_CAT_BCN_sagrada_familia.glb'))],'refs/glb_review.jpg',N=380)
