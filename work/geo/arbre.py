from collet import *
# Inspect the elevations at mapped virtual stations x=38.94 or x=40.51.
# Above the validated lens region the silhouettes are approximations to the model.
def section(tag,x,y0,y1,zmin,zmax,ppm=102,sub=3):
 a=np.array([[x,y0,zmin],[x,y1,zmin],[x,y0,zmax],[x,y1,zmax]])
 p=L.project(a)
 im,origin=crop_region(p.min(0)-42,p.max(0)+42,scale=1)
 y,z=np.meshgrid(np.arange(y0,y1,1/ppm),np.arange(zmax,zmin,-1/ppm))
 v=np.stack(np.broadcast_arrays(x,y,z),axis=2)
 q=L.project(v)
 out=cv2.remap(im,np.float32(q-origin),None,interpolation=cv2.INTER_AREA)
 cv2.imwrite('qa/relief/'+tag+'-ref.jpg',out,[1,97])
 h=out.astype('f')
 h=h**.827;h*=255/h.max();h=h.astype("B")
 for j in range(int(zmin+1),int(zmax)):
    k=round((zmax-j)*ppm)
    for i in np.arange(y0+.5,y1):cv2.circle(h,(round((i-y0)*ppm),k),2,(178,183,67),-1)
    cv2.putText(h,str(j),(1,k+5),0,.59,(51,247,237))
 cv2.imwrite('qa/relief/'+tag+'-small.jpg',cv2.resize(h,None,fx=1./sub,fy=1./sub,interpolation=cv2.INTER_AREA).astype('B'),[1,94])
if __name__=='__main__':
 section('arbre',39.617,-4.5,4.5,36,64,124,2.56)
 section('ull',39.489,8.5,14.5,20.,39.,132,2.)
 section('barca',39.868,-14.5,-8.5,20.,39.,132,2.)

