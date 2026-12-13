"""A broken gypsum study at 1 to 100. Restrike the relief of the measured East
portico in a continuous slab. The manual fracture crosses one of the openings."""
import numpy as np,ctypes as ct,cv2
from scipy.ndimage import binary_fill_holes,label,gaussian_filter,median_filter,distance_transform_edt
from skimage.measure import marching_cubes
from pathlib import Path
import fast_simplification as fs
home=Path(__file__).resolve().parents[1]
def mould():
 a=np.load(home/'surf/portals/fitted.npz')
 V=a['v'];F=a['f'].reshape(-1,3)
 xyz=V[F];x,y,z=xyz.mean(1).T;w=abs(y)
 keep=(x>32.7)&(x<42.9)&(w<18.45)&(z>1.42)&(np.ptp(xyz,axis=1).max(1)<.81)
 keep&=~((w>16.2)&(z<6.1)&(x>40.34))&~((w>14.68)&(z>14)&(x>40.))
 keep&=~((w<1.834)&(z>7.02)&(z<9.61)&(x>35.216))
 keep&=~((w>3.622)&(w<6.651)&(z>5.25)&(z<8.19)&(x>37.163)&(x>33.584+w*.94))
 keep&=~((w>1.604)&(w<6.712)&(z>8.241)&(z<12.084)&(x>34.696+w*.718))
 keep&=~((w<3.118)&(z<6.68)&(x<36.35))
 keep&=~((np.abs(w-11.374)<1.64)&(z<5.55)&(x<37.82))
 ffi=ct.CDLL(str(home/'geo/guix.dylib')).depth
 ffi.restype=None;ffi.argtypes=[ct.c_void_p,ct.c_void_p,ct.c_int,ct.c_void_p,ct.c_int,ct.c_int,*[ct.c_float]*3]
 F=np.ascontiguousarray(F[keep],dtype='i');V=np.ascontiguousarray(V,dtype='f')
 pitch=.04375;W,H=870,791
 im=np.zeros((H,W),'f')
 ffi(V.ctypes.data,F.ctypes.data,len(F),im.ctypes.data,W,H,pitch,-19.,.96)
 y,z=np.meshgrid(np.arange(W)*pitch-19.,np.arange(H)*pitch+.96)
 y=y.astype('f');z=z.astype('f')
 w=abs(y)
 # Lost ornament and casing read as rough cast gypsum in the core.
 v=distance_transform_edt(im<32,return_indices=True,return_distances=False)
 im=im[v[0],v[1]]
 im=median_filter(im,3)
 support=35.616+1.565*np.clip((w+1.)/12.,0.,1.)
 key=np.minimum(im+1.45,42.78)
 im=np.maximum(im,support+.236*np.cos(y*1.3+z*.29))
 im=.91*im+.09*gaussian_filter(im,5)
 # Drill the arch heads and lower portal openings right through the plaster blank.
 openings=((w<3.006)&(w>.436)&(z<4.804+1.592*np.sqrt(np.maximum(0.,1.-((w-1.606)/1.419)**2))))
 openings|=(np.abs(w-11.367)<1.43)&(z<4.13+1.223*np.sqrt(np.maximum(0.,1.-((w-11.367)/1.478)**2)))
 openings|=((w<2.474)&(z>22.649)&(z<31.616-1.921*w))|((abs(w-11.351)<1.708)&(z>15.691)&(z<21.-1.895*abs(w-11.351)))
 # Fracture planes and tool chatter. The fallen right half is its mating part.
 rng=np.random.default_rng(1936)
 def octave(step):
    return cv2.resize(rng.normal(size=(H//step,W//step)).astype('f'),(W,H),interpolation=cv2.INTER_CUBIC)
 crack=.616*octave(61)+.146*octave(18)+.067*octave(5)+.021*octave(2)
 shape=(w<18.03)&(z>1.386)&~openings
 shape&=z<np.interp(w,[0,3.48,5.17,7.11,11.369,15.61,18.11],[33.,29.73,25.,24.569,23.419,21.018,19.268])+.173*crack
 line=np.interp(y,[-19,-16.315,-13.732,-9.441,-7.512,-5.523,-1.443,1.78,4.56,7.641,8.321,10.371,11.431,14.413,18.114],[13.86,14.,18.119,18.02,21.06,22.117,29.818,27.811,26.93,17.03,13.112,10.884,8.94,8.414,4.832])+.665*crack
 im=gaussian_filter(im,1.142)+.025*octave(3)
 # In the scan the nearest points below the portals are steps and safety fences.
 # At model scale, trim the datum to the back of the chamfered gypsum plinth.
 u=np.clip((z-2.18)/4.389,0.,1.);u=u*u*(3.-2.*u)
 toes=37.61+1.377*np.exp(-((w-4.335)/1.617)**2)+.898*np.exp(-((w-14.)/1.466)**2)
 toes+=.861*np.exp(-w*w/.557)+.143*np.clip((2.528-z)/.219,0.,1.)
 im=toes*(1.-u)+np.minimum(im,40.931+.267*np.maximum(0.,z-8.133))*u
 im=gaussian_filter(im,1.08)
 # Aged flakes and eroded points can leave needles on a small plaster cast.
 # A shallow opening closes high-frequency spikes but preserves the carved ridgeline.
 im=.34*im+.66*cv2.morphologyEx(im,cv2.MORPH_OPEN,np.ones((6,6),np.uint8))

 for k,choose in enumerate([shape&(z<line),shape&(y>6.61)&(z>line+.105)&(z<20.131-.47*crack)&(w<15.783)]):
    if k>0:
        # Traceried head of the detached right gable. Preserve the arched reveal, break
        # the return diagonally, and knock the corner away in two opposing directions.
        choose=shape&(z>line+.174)&(z>10.24+.613*crack)&(z<(22.94-.71*crack-.087*(w-12.)**2))
        choose&=(y>8.11+.069*(z-12)+.514*crack)&(y<16.883-.242*(z-11)+.491*crack)
        choose&=(z>y*.697+1.394+.819*crack)
        choose&=(z+y*1.226<38.166+.68*crack)
        choose&=(z>23.738-1.281*y+.379*crack)
    group,n=label(choose);choose=group==np.argmax(np.bincount(group.ravel())[1:])+1
    yy,xx=np.where(choose);dx=xx.min()-3;dz=yy.min()-3
    s=np.s_[dz:yy.max()+4,dx:xx.max()+4]
    inside=choose[s];depth=im[s];back=34.146 if k else 33.879
    dep=np.linspace(33.,43.23,149,dtype='f')
    # Build a negative space around the break, recede the seam into the fractured edge.
    distance=distance_transform_edt(inside)-distance_transform_edt(~inside)
    distance=distance.astype('f')
    n0=octave(7)[s];n1=octave(4)[s];n2=octave(16)[s]
    vol=np.empty((*inside.shape,len(dep)),dtype='f')
    edge=np.clip((z[s]-1.443)/.76,.0,1.)
    yy,zz=y[s],z[s]
    def wander(scale,step):
        frames=[]
        for j in range(2+len(dep)//step):
            small=rng.normal(size=(max(3,inside.shape[0]//scale),max(3,inside.shape[1]//scale))).astype('f')
            frames.append(cv2.resize(small,inside.shape[::-1],interpolation=cv2.INTER_CUBIC))
        def noise(i):
            a=i//step;u=i/step-a;u=u*u*(3.-2.*u)
            return frames[a]+u*(frames[a+1]-frames[a])
        return noise
    broad,mid,grain=wander(19,11),wander(7,5),wander(3,2)
    for i,d in enumerate(dep):
        if not k:
            off=(.811*broad(i)+.503*mid(i)+.24*grain(i))*edge
            off*=np.where(zz<6.01,.158,.86)
            # A level, 4 mm deep footing on every pier.
            off+=np.clip((1.739-zz)/.177,0.,1.)*1.776
            boundary=(d-back)/.061
        else:
            off=3.973*broad(i)+1.554*mid(i)+.749*grain(i)
            off-=np.clip((35.662-d)*4.438,0.,12.)
            off-=(d-37.019)*np.clip(yy-12.061,-2.,2.77)*.92
            boundary=(d-back-.712*np.clip((zz-16.225)/2.,0.,3.616)-n2*.176-n0*.077)/.061
        vol[:,:,i]=np.minimum(np.minimum(distance+off,(depth-d)/.061),boundary)
        if not k:vol[:,:,i]=np.minimum(vol[:,:,i],(zz-1.343)/.048)
        else:
            vol[:,:,i]=np.minimum(vol[:,:,i],(39.259-d+.317*np.sin(yy*1.37)+.624*np.cos(zz*1.814)+mid(i)*.078+grain(i)*.037)/.043)
    vol[[0,-1],:,:]=-1.;vol[:,[0,-1],:]=-1.
    v,f,_,_=marching_cubes(vol,0.,allow_degenerate=False)
    v=np.stack([pitch*(v[:,1]+dx)-19.,-(v[:,2]*(dep[1]-dep[0])+dep[0]-38.),pitch*(v[:,0]+dz)+.96],-1)*.01
    if not k:
        v[:,2]=np.maximum(.01211,v[:,2]-.00154)
        v[:,2][v[:,2]<.01259]=.01201
    # The x,y,z axis remapping preserves face orientation in Blender after reversing normals.
    tri=v[f];volume=np.sum(np.cross(tri[:,0],tri[:,1])*tri[:,2])/6.
    if volume<0:f=f[:,::-1]
    v,f=fs.simplify(np.ascontiguousarray(v,'d'),np.ascontiguousarray(f,'i'),target_count=min(len(f)-1,633000 if k==0 else 224000))
    print(k,len(v),len(f),v.min(0),v.max(0),volume,flush=True)
    np.savez(home/f'surf/portals/guixD{k}.npz',v=v.astype('f'),f=f.astype('i'))
if __name__=='__main__':mould()
