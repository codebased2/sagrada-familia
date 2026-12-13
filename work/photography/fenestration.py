"""Measure source light shapes in registered bay coordinates without modifying images."""
from pathlib import Path
import csv
import numpy as np
from scipy.ndimage import gaussian_filter, map_coordinates
from PIL import Image, ImageDraw, ImageOps
from registration import fit_uv, tabulate
from math import cos,sin,radians
from collections import Counter

N=48
nominal={
 'Nativity':{
    'origin':[867,1446],'center':[334,294],'matrix':[[300,0],[16,258]],
    'balcony':[(0,60),(84,55),(180,67),(238,80),(286,89),(331,83),(383,78),(428,85),(540,98),(606,110),(660,107)]},
 'Passion':{
    'origin':[1831,1656],'center':[333,296],'matrix':[[274,0],[-6,243]],
    'balcony':[(0,204),(79,218),(143,209),(216,201),(256,191),(296,196),(340,202),(402,212),(464,202),(508,194),(570,184),(636,190),(660,191)]}}
def marks(d):
    """Clockwise in screen space, with 48 equally indexed vertices per light."""
    x,y,w,h=map(lambda a:float(d[a]),('x_px','y_px','width_px','height_px'))
    key=d['feature'];face=d['face']
    if key[0]=='R':
        m=nominal[face]
        o=np.array(m['origin'])+m['center']
        mat=np.array(m['matrix'])
        if key=='R0':
            theta=np.arange(N)*2*np.pi/N
            return o+np.c_[np.sin(theta),-np.cos(theta)]*.241@mat.T
        a=radians(float(d['axis_cw_from_up_deg']))
        out=np.array([sin(a),-cos(a)])
        tang=np.array([cos(a),sin(a)])
        # A wide rounded outer head, two tapered sides and a short heel.
        t=np.arange(18)*np.pi/18
        top=.865+.135*np.sin(t)
        span=-.137*np.cos(t)
        prop=np.arange(12)/12
        mid=np.arange(6)/6
        z=np.r_[top,.865-.512*prop,.353+mid*0,.353+.512*prop]
        a=np.r_[span,.137-.098*prop,.039-.078*mid,-.039-.098*prop]
        return o+(z[:,None]*out+a[:,None]*tang)@mat.T
    if key[0]=='L':
        nr=int(key[2])-1
        slope=[-.048,-.033,-.018,.006,.022,.034][nr] if face=='Nativity' else [-.042,-.027,-.012,.001,.01,.026][nr]
        w0=(84 if face=='Nativity' else 72)
        w=.47*w+.53*w0
        a=np.arange(16)*np.pi/16
        b=np.arange(12)/12;c=np.arange(8)/8
        radius=.476*w
        xx=np.r_[-np.cos(a),1+0*b,1-2*c,-1+0*b]*w/2
        yy=np.r_[radius*(1-np.sin(a)),radius+(h-radius)*b,h+0*c,h-(h-radius)*b]-h/2
        return np.c_[x+xx+yy*slope,y+yy+xx*.022]
    theta=np.arange(N)*2*np.pi/N
    if face=='Passion' and key=='D13':x+=7;w=67
    return np.c_[x+np.sin(theta)*w/2,y-np.cos(theta)*h/2]
def obstruction(face,points):
    m=nominal[face]
    pt=points-np.array(m['origin'])
    x,y=np.array(m['balcony']).T
    return pt[...,1]<np.interp(pt[...,0],x,y)+4

def normals(points):
    diff=np.roll(points,-1,axis=0)-np.roll(points,1,axis=0)
    return np.c_[diff[:,1],-diff[:,0]]/np.linalg.norm(diff,axis=1)[:,None]
def registration(signal,points,d):
    """Refine an affine contour from luminous edge evidence and a soft shape prior."""
    Q=points.copy()
    origin=points.mean(axis=0)
    basis=points-origin
    basis=np.c_[np.ones(N),basis/np.maximum(np.abs(basis).max(axis=0),1)]
    v=np.zeros(6)
    for radius in [17,14,10,7,5,4]:
        n=normals(Q)
        # Scan along local exterior normals, favoring a lighter interior.
        profile=np.arange(-radius-4,radius+5)
        s=Q[:,None,:]+profile[None,:,None]*n[:,None,:]
        idx=s[...,::-1].transpose(2,0,1)
        samples=map_coordinates(signal,idx,order=1,mode='nearest')
        grad=.36*(samples[:,:-8]-samples[:,8:])+.64*(samples[:,2:-6]-samples[:,6:-2])
        penalty=.075*(profile[4:-4]/radius)**2
        maxima=np.argmax(grad-penalty[None],axis=1)
        strength=grad[np.arange(N),maxima]
        offset=profile[4:-4][maxima]
        visible=~obstruction(d['face'],Q)
        weight=visible*np.clip((strength-.085)*4,0,1)
        B=(basis[:,:,None]*n[:,None,:]).reshape(-1,6)
        M=B*weight[:,None]
        regularization=np.diag([.25,.25,.40,.40,.40,.40])
        v=np.linalg.lstsq(np.vstack((M,regularization)),np.r_[(B@v+offset)*weight,[0]*6],rcond=None)[0]
        Q=points+basis@v.reshape(3,2)
    return Q,strength,visible,np.max(np.linalg.norm(Q-points,axis=1))

def to_local(P,inv,size):
    uv=P/size
    uv[:,1]=1-uv[:,1]
    q=np.c_[uv,np.ones(len(uv))]@inv.T
    q=q[:,:2]/q[:,2:]
    q[:,0]=q[:,0]*7.2-3.6
    q[:,1]=q[:,1]*18.2-.2
    return q,uv
def area(P):
    return .5*float(np.sum(P[:,0]*np.roll(P[:,1],-1)-P[:,1]*np.roll(P[:,0],-1)))
def average(image,P,face):
    C=P.mean(axis=0)
    P=C+.905*(P-C)
    p0=np.floor(P.min(axis=0)).astype(int)
    p1=np.ceil(P.max(axis=0)).astype(int)+1
    mask=Image.new('1',tuple(p1-p0))
    ImageDraw.Draw(mask).polygon(list(map(tuple,P-p0)),fill=1)
    rows,cols=np.where(np.asarray(mask))
    coords=np.c_[cols,rows]+p0
    keep=~obstruction(face,coords)
    coverage=round(float(keep.mean()),4)
    coords=coords[keep]
    if len(coords)<100:
        return [coverage,0,'','','','','']
    pixels=image[coords[:,1],coords[:,0],:3].astype(float)/255
    rgb=np.where(pixels<=.04045,pixels/12.92,((pixels+.055)/1.055)**2.4)
    mean=rgb.mean(axis=0)
    encoded=np.where(mean<=.0031308,12.92*mean,1.055*mean**(1/2.4)-.055)
    swatch='#'+''.join(f'{round(x*255):02X}' for x in encoded)
    clipped=round(float((pixels.max(axis=1)>.991).mean()),4)
    return [coverage,len(pixels),swatch,*np.round(mean,5),clipped]
def build():
    data=list(csv.DictReader(open('glass_features.csv')))
    corners=list(csv.DictReader(open('glass_corners.csv')))
    modes=[]; contours=[]
    for face in nominal:
        group=[d for d in data if d['face']==face]
        k=group[0]['id']
        p=ImageOps.exif_transpose(Image.open('raw/'+k+'.jpg')).convert('RGB')
        image=np.asarray(p)
        # Use a single temporary float field for brightness and saturation.
        mx=image.max(axis=2).astype(np.float32)
        mn=image.min(axis=2).astype(np.float32)
        signal=gaussian_filter((.95*mx-.2*mn)/255,1.05)
        del mx,mn
        C=[[float(d['u']),float(d['v'])] for d in corners if d['face']==face]
        inv=np.linalg.inv(fit_uv(C))
        for d in group:
            feature=d['feature']
            prior=marks(d)
            P,strength,visible,delta=registration(signal,prior,d)
            assert len(P)==N and area(P)>600,(feature,area(P))
            local,UV=to_local(P,inv,p.size)
            assert area(local)<0
            coverage,n,hexcol,r,g,b,clip=average(image,P,face)
            confidence=np.count_nonzero((strength>.11)&visible)/N
            shape='inferred behind balcony' if coverage<.985 else 'edge fit' if confidence>=.50 else 'partial edge fit'
            modes.append(dict(id=k,face=face,feature=feature,shape=shape,
                    area_pitch2=round(-area(local),6),visible_fraction=coverage,fit_fraction=round(confidence,4),
                    sampled_pixels=n,mean_srgb=hexcol,mean_linear_r=r,mean_linear_g=g,mean_linear_b=b,
                    near_clip_fraction=clip,largest_prior_correction_px=round(delta,2)))
            for i,(point,uv) in enumerate(zip(local,UV)):
                contours.append(dict(id=k,face=face,feature=feature,vertex=i,
                    x_pitch=round(point[0],5),z_pitch=round(point[1],5),
                    u=round(uv[0],7),v=round(uv[1],7),behind_balcony=int(not visible[i])))
    assert len(modes)==110 and len(contours)==110*N
    tabulate(modes,'glass_colors.csv')
    tabulate(contours,'glass_outlines.csv')
    print(Counter(d['shape'] for d in modes))
    for d in modes:
        if d['largest_prior_correction_px']>14 or d['fit_fraction']<.60:
            print(d['face'],d['feature'],d['area_pitch2'],d['visible_fraction'],d['fit_fraction'],d['largest_prior_correction_px'])
if __name__=='__main__':build()
