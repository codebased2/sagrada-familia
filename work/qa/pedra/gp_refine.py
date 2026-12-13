from fit_gp import *
def truth():
 d=np.load(gp)
 # 2010 panorama resampled to 3840 × 4274 for initial ties, refined by quarter-scale native crop.
 p=d['params'];X=d['X'];Y=(d['Y']+.5)*[W/d['w'],H/d['h']]-.5
 k=(d['error']<2.75)
 return p,X[k],Y[k]
def solve_slice(p,xy0=(2048,3552),size=(3432,3120)):
 import subprocess
 x0,y0=xy0;w,h=size
 if not Path('tmp/gp-sample.pgm').exists():
  subprocess.run(['djpeg','-crop',f'{w}x{h}+{x0}+{y0}','-grayscale','-scale','1/4','-outfile','tmp/gp-sample.pgm','sources/Sf_gp.jpg'],check=True)
 img=cv2.imread('tmp/gp-sample.pgm',0)
 # downsample once to just above the measured Nyquist frequency of the survey map
 s=2.;w=int(w/s);h=int(h/s)
 img=cv2.resize(img,(w,h),interpolation=cv2.INTER_AREA)
 q=project(v,p,W,H);q[:,:2]=((q[:,:2]+.5)/4.-[x0,y0])/s-.5
 idx,z,bary=raster(q,w,h)
 ref=sample_atlas(idx,bary)
 X,Y,t,delta=matches(img,ref,idx,z,bary,16.,.9,13500)
 Y=((Y+.5)*s+[x0,y0])*4.-.5
 return X,Y
def preview(p,plotname):
 im=cv2.imread('previews/sfgp-lg.jpg')
 h,w=im.shape[:2]
 src=np.load('../../guests/survey.npy')
 a=src[(src[:,0]>30.)&(src[:,0]<42.)&(abs(src[:,1])<20)&(src[:,2]>31.)&(src[:,2]<108)]
 q=project(a,p,w,h)
 sel=(q[:,0]>0)&(q[:,0]<w-1)&(q[:,1]>0)&(q[:,1]<h-1)
 px=np.rint(q[sel,:2]).astype('i')
 mask=np.zeros_like(im[:,:,0]);mask[px[:,1],px[:,0]]=255;mask=cv2.dilate(mask,np.ones((4,4),'B'));im[mask>0]=(255,210,0)
 for j,tip in enumerate(tips):
  pathx=project(np.array([[tip[0],tip[1],zz] for zz in np.linspace(34.,tip[2],120)]),p,w,h)[:,:2]
  cv2.polylines(im,[pathx.round().astype('i')],False,(20,40,220),3)
  cv2.circle(im,tuple(pathx[-1].round().astype('i')),15,(10,200,20),3)
 cv2.imwrite(plotname,cv2.resize(im[80:2550,1250:3010],None,fx=.63,fy=.63,interpolation=cv2.INTER_AREA))
def opt(p,X,Y):
 # Three approaches, differing relative weights of resighted oblique tower ends versus surface.
 prior=np.r_[ray(151,-2.7,1.6,38,-.2,47.5),lens(41,.058,-.08,-.32,.1)]
 sigma=np.array([12,3,.95,.07,.07,.07,.13,.045,.088,.1,.1])
 def fn(q):
  m=(project(X,q,W,H)[:,:2]-Y)
  hi=(project(tips,q,W,H)[:,:2]-Ytip)
  soft=np.r_[m.ravel(),(np.tile(hi,(9,1))*.096).ravel(),(q-prior)/sigma*7.5]
  return soft
 return least_squares(fn,p,loss='cauchy',f_scale=10.,max_nfev=85,x_scale=sigma).x
def show(p,X,Y):
 errors=np.linalg.norm(project(X,p,W,H)[:,:2]-Y,axis=1)
 print('count',len(errors),'valid',np.mean(errors<24.),'med,p90',np.percentile(errors,[50,90]))
 print('tips error native',np.round(project(tips,p,W,H)[:,:2]-Ytip,1))
 print('params',p)
if __name__=='__main__':
 p,X,Y=truth();p=opt(p,X,Y);show(p,X,Y)
 for it in range(2):
  X1,Y1=solve_slice(p)
  p=opt(p,X1,Y1);show(p,X1,Y1)
 np.savez('calibration/Sf_gp-stone.npz',params=p,X=X1,Y=Y1,error=np.linalg.norm(project(X1,p,W,H)[:,:2]-Y1,axis=1),w=W,h=H)
 preview(p,'projections/gp-precise.jpg')
