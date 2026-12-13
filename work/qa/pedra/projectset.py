from align import *
import hashlib,subprocess
Image.MAX_IMAGE_PIXELS=900000000
GPUSED='Sf_gp'
direct={
'Sf_gp':(1.00,'Lower half of mosaic. Remove tree and scaffold. Do not extrapolate to tower tips.'),
'175879185':(.95,'Open centre, high axis, CC0. Strongest diffuse front.'),
'69767855':(.88,'Warm east face, steep upwards angle.'),
'69767803':(.83,'Similar angle to 69767855, near-axis.'),
'76779066':(.66,'Morning sun. Mask people and foreground.'),
'76779194':(.66,'Warm side lighting.'),
'24232361':(.72,'Steep view of central gable.'),
'69767854':(.88,'Close upper middle.'),
'86475177':(.68,'Left side, bright upper sky.'),
'175879200':(.86,'Near the Holy Family group.'),
'24321952':(.94,'Faith from below.'),
'24321953':(.95,'Hope from below.'),
'69767770':(.98,'Faith close.'),
'69767852':(.98,'Hope close.'),
'69767796':(.83,'Faith close, secondary.'),
}
study={
'27381079':(.4,'Official straight-on elevated view. Wide lens and low tie count. Study only.'),
'34664289':(.8,'Long lens, straight across the pond. Study only.'),
'45791971':(.8,'Oblique from left. Study only.'),
'151714573':(.76,'Mid-level oblique. Study only.'),
'64012681':(.85,'Faith portal, nearly normal. Study only.'),
}
def source(n):
 if str(n)==GPUSED:return ROOT/'sources/Sf_gp.jpg'
 return photo(n)
def fitfile(n):
 if str(n)==GPUSED:return ROOT/'calibration/Sf_gp-stone.npz'
 return ROOT/f'calibration/{n}-ties.npz'
def spec(n):
 n=str(n);path=source(n);w,h=Image.open(path).size
 data=np.load(fitfile(n));params=data['params']
 C,R,K,D=camera(params,w,h)
 t=-R@C;RT=np.column_stack((R,t))
 path=str(Path(os.path.relpath(path,ROOT)))
 return dict(n=n,path=path,w=w,h=h,params=params,C=C,R=R,t=t,K=K,D=D,P=K@RT,quality=(direct|study)[n][0],description=(direct|study)[n][1],adapt=n in direct)
def worksize(s):
 # full coordinates re-centred after half-size JPEG decompression for mosaic.
 if s['n']==GPUSED: return np.array([3456,8064]),.5,7440,5632
 return np.array([0,0]),1.,s['w'],s['h']
def workimg(s):
 if s['n']==GPUSED:
  o,sc,w,h=worksize(s);tmp=ROOT/'tmp/gp-region.pgm'
  if not tmp.exists():
   subprocess.run(['djpeg','-crop',f'{w}x{h}+{o[0]}+{o[1]}','-grayscale','-scale','1/2','-outfile',str(tmp),str(source(s['n']))],check=True)
  a=cv2.imread(str(tmp),0);assert a.shape==(h,w),a.shape
  return a
 return cv2.imread(str(source(s['n'])),0)
def mask(n,h,w,sx,sy,ox,oy):
 # points in native normalized frame, x right y down. Margin against overhanging trees and people.
 a=np.full((h,w),255,'B')
 polys={
 GPUSED:[(0,835),(379,842),(469,854),(482,841),(500,793),(546,782),(571,743),(594,705),(752,697),(820,766),(962,767),(962,1070),(0,1070)],
 '34664289':[(0,310),(110,310),(119,280),(138,275),(151,230),(175,218),(241,223),(243,390),(0,390)],
 '76779066':[(0,342),(88,342),(98,327),(167,327),(175,338),(199,343),(262,330),(262,391),(0,391)],
 '45791971':[(0,362),(145,368),(182,366),(303,347),(303,391),(0,391)],
 '175879200':[(0,245),(76,224),(111,229),(121,265),(0,266)],
 '64012681':[(0,368),(45,335),(102,353),(155,390),(0,390)]
 }
 sizes={GPUSED:(960,1069),'34664289':(237,390),'76779066':(260,390),'45791971':(300,390),'175879200':(390,265),'64012681':(260,390)}
 if n in polys:
  p=np.rint(np.array(polys[n])/[sizes[n][0],sizes[n][1]]*[sx,sy]-[ox,oy]).astype('i')
  cv2.fillPoly(a,[p],0)
 if n=='175879200':
  p=np.array([(390,240),(330,222),(274,229),(270,265),(390,265)],float)
  cv2.fillPoly(a,[np.rint(p/[390,265]*[sx,sy]-[ox,oy]).astype('i')],0)
 # Soften manual cut only, natural occlusion handled by depth.
 if n in polys:
  a=cv2.GaussianBlur(a,(0,0),max(1.,min(w,h)*.0013))
 margin=min(int(min(w,h)*.023),65)
 for j in range(margin):
  val=round(255*(j/margin)**1.25)
  for cut in (a[j],a[h-1-j],a[:,j],a[:,w-1-j]):np.minimum(cut,val,out=cut)
 return a
def setup(s,sc=.5,limit=3570):
 # Scaled rasterisation crop only. K and XYZ remain expressed in original frame/scene.
 o,s0,W,H=worksize(s)
 if sc is None:
  w,h=W,H;scale=1.
 else:
  scale=min(sc,limit/max(W,H));w=round(W*scale);h=round(H*scale)
 q=project(v,s['params'],s['w'],s['h'])
 q[:,:2]=((q[:,:2]+.5)*s0-o)*scale-.5
 a=mask(s['n'],h,w,s['w']*scale*s0,s['h']*scale*s0,*o*scale)
 return w,h,np.ascontiguousarray(q,'f'),a
def sha(path,algo='sha1'):
 a=hashlib.new(algo)
 with open(path,'rb') as src:
  while chunk:=src.read(1<<20):a.update(chunk)
 return a.hexdigest()
def xyz_cam(s,sc=1.):
 C,R,K=s['C'],s['R'],s['K']
 o,s0,W,H=worksize(s);p=(v-C)@R.T
 focus=K[0,0]*s0*sc
 fine=np.r_[focus,((K[:2,2]+.5)*s0-o)*sc-.5,s['D'][:2]]
 return np.ascontiguousarray(p,'f'),np.ascontiguousarray(fine,'f')
def geom():
 p=v[f];xyz=p.mean(axis=1);n=np.cross(p[:,1]-p[:,0],p[:,2]-p[:,0]);area=np.linalg.norm(n,axis=1)
 unit=n/np.maximum(1.e-8,area[:,None]);return xyz,unit,area/2.
def incidence(xyz,unit,s):
 delta=s['C']-xyz
 d=np.linalg.norm(delta,axis=1)
 theta=np.clip((delta*unit).sum(axis=1)/d,0.,1.)
 # Apply a strict preference against grazing rays. Acuity proportional to effective pixel density.
 den=s['K'][0,0]*worksize(s)[1]/d
 base=s['quality']*np.clip(den/112.,.28,1.)**.755 *np.clip((theta-.075)/.925,0.,1.)**1.42
 return np.ascontiguousarray(base,'f')
direct.update({'69767856':(.96,'Telephoto view of Coronation group. Shadow and crown edges need care.')})
lib.visibility.argtypes=[ct.c_int]*4+[ct.c_void_p]*9
lib.visibility.restype=None
lib.bake.argtypes=[ct.c_int]*4+[ct.c_void_p]*11
lib.bake.restype=None
