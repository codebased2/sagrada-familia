from micra import *
a=Frustum(64)
print('camera',a.C)
x=np.load('guests/natal/world.npy')
print(np.c_[x.min(0),x.max(0)])
p=np.array([[38,-11.,z] for z in [20,25,30,36,40,45]]+[[38,11.,z]for z in [20,25,30,36,40,45]]+[[40,0.,z]for z in [25,30,36,40,45]])
print('survey->world',np.round(np.c_[p,place_vertices(p)],2))
# depth across original after global correction
v=np.load('surf/portals/fitted.npz')['v']
pp=np.arange(-16.,.01,.5)
xx,y,z=v.T
print('      y  ',' '.join('%5.1f'%p for p in pp))
for zz in [11,14,16,18,20,22,24,26,28,30,32,34,36]:
 i=(abs(z-zz)<.497)&(y<.21)
 Y=y[i];X=xx[i]
 def val(p):
    d=X[abs(p-Y)<.25]
    return '%5.2f'%np.percentile(d,91)if len(d)>3 else '    -'
 print(' z=%5.2f '%zz,' '.join(val(p) for p in pp))
ref=cv2.imread('qa/relief/s64-elevation.jpg',0)
print(ref.shape)
ph=cv2.imread('qa/relief/s64-three.jpg')
comb=np.hstack([cv2.resize(cv2.cvtColor(ref,cv2.COLOR_GRAY2BGR),(a.w,a.h)),cv2.resize(ph,(a.w,a.h))])
for label,y0,y1,z0,z1 in [('branca',-17,-4,40,21),('clau',-5,5,46.7,28),('ponent',5,16,40,23)]:
 x0=int(round((y0-a.y0)*64))
 x1=int(round((y1-a.y0)*64))
 i=int(round((a.z0-z0)*64));j=int(round((a.z0-z1)*64))
 im=np.hstack([comb[i:j,x0:x1],comb[i:j,x0+a.w:x1+a.w]])
 for z in np.arange(int(z0),int(z1),-1):
    t=round((z0-z)*64)
    cv2.putText(im,str(z),(2,t+12),0,.51,(0,245,241))
    for v in np.arange(y0+1,y1):
        u=round((v-y0)*64)
        for offset in (0,x1-x0):
           cv2.circle(im,(u+offset,t),2,(237,144,69),-1)
        if z in [int(z0)-1,31]:cv2.putText(im,str(v),(u-7,t+16),0,.401,(16,239,241))
 cv2.imwrite('qa/relief/'+label+'.jpg',cv2.resize(im,None,fx=.6875,fy=.6875,interpolation=cv2.INTER_AREA))
