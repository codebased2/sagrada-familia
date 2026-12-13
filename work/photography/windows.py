"""Extract reusable geometric registration data for the two photographed bays.
All coordinates are measurements from the photos, not surveyed dimensions.
The matched 6-column, 3-tier group excludes flanking strips and parapets.
"""
from segmentation import *
from scipy.optimize import least_squares
import math,csv
from report import tabulate
data={
 '197452338':dict(face='Nativity',height=562,
   lancets=[(511.7,[109,129,148,186,205,224],12.9,41.5),
            (439.8,[113,132,150,186,204,222],12.0,42),
            (368,[116,133,150,185,202,219],12,43)],
   dots=[(478,[111,130,150,186,204,223],11.3,11),
         (406,[115,133,151,186,203,221],11.3,11),
         (335,[118,135,152,185,202,219],10,9.4)],
   tri=[(123,310),(148,310),(137,291),(189,313),(214,314),(201,295)],
   tri_dim=(18.6,16.2),
   rose=(169,245,29.6,26.6,12,11)),
 '197452848':dict(face='Passion',height=535,
   lancets=[(476.5,[234,249,264,294,310,325],10,32.2),
            (418.7,[236,251,266,294,309,324],9.8,34),
            (360,[239,253,267,295,309,323],9.6,36)],
   dots=[(449.5,[235,250,265,294,309,325],9.2,9.0),
         (391.8,[237,251,266,294,309,324],9.0,8.9),
         (332.6,[240,254,268,295,308,323],8.7,8.4)],
   tri=[(244,313),(264,313),(255,297),(299,313),(319,312),(308,296)],
   tri_dim=(15.3,14.5),
   rose=(282,254,25.6,23.6,10.8,10.2))}
def measure(k,source='thumb'):
    f=data[k]
    p=ImageOps.exif_transpose(Image.open(f'{source}/{k}.jpg'))
    width,height=p.size
    s=width/500.
    assert abs(height/s-f['height'])<2
    segments=segment(k,source)
    rows=[]
    def sample(idx,kind,x,y,w,h):
        delta=segments[:,:2]-[x,y]
        dims=segments[:,2:4]
        score=(np.linalg.norm(delta,axis=1)/3)**2+np.sum(((dims-[w,h])/[w*.3,h*.3])**2,axis=1)
        j=score.argmin()
        fitted=score[j]<3.6 and not kind.startswith('rose')
        if fitted:x,y,w,h=segments[j,:4]
        rows.append(dict(id=k,face=f['face'],feature=idx,shape=kind,
            x_px=round(x*s,2),y_px=round(y*s,2),width_px=round(w*s,2),height_px=round(h*s,2),
            u=round(x*s/width,6),v=round(1-y*s/height,6),width_uv=round(w*s/width,6),height_uv=round(h*s/height,6),
            method='bright-region fit' if fitted else 'visual estimate'))
    for level,(y,xs,w,h) in enumerate(f['lancets']):
        for i,x in enumerate(xs):sample(f'L{level+1}{i+1}','round-headed light',x,y,w,h)
    for level,(y,xs,w,h) in enumerate(f['dots']):
        for i,x in enumerate(xs):sample(f'D{level+1}{i+1}','small roundel',x,y,w,h)
    for i,(x,y) in enumerate(f['tri']):sample(f'T{i+1}','large roundel',x,y,*f['tri_dim'])
    x,y,rx,ry,w,h=f['rose']
    sample('R0','rose centre',x,y,w*1.5,h*1.5)
    for i in range(12):
        t=i*math.pi/6
        sample(f'R{i+1}','rose petal',x+rx*math.sin(t),y-ry*math.cos(t),w,h)
        rows[-1]['axis_cw_from_up_deg']=i*30
    return rows
def fit(rows):
    # Matched internal coordinates relative to cell pitch.
    known=[];pts=[]
    for r in rows:
        c=r['feature']
        if c[0] not in 'LD':continue
        x=[-3,-2,-1,1,2,3][int(c[2])-1]
        z=1.08+3.80*(int(c[1])-1)+(1.77 if c[0]=='D' else 0)
        known.append([x,z,1])
        pts.append([r['u'],r['v']])
    geom=np.array(known)
    uv=np.array(pts)
    def residual(v):
        h=np.r_[v,[1]].reshape(3,3)
        X=geom@h.T
        return ((X[:,:2]/X[:,2:])-uv).ravel()
    v=least_squares(residual,[.03,0,.5,0,.03,.1,0,0],loss='soft_l1',f_scale=.002).x
    H=np.r_[v,[1]].reshape(3,3)
    inv=np.linalg.inv(H)
    err=np.max(np.abs(residual(v)))
    print('Max UV residual',err)
    for r in rows:
        q=inv@np.array([r['u'],r['v'],1])
        r['x_pitch']=round(q[0]/q[-1],4);r['z_pitch']=round(q[1]/q[-1],4)
    guide=[]
    for i,(x,z) in enumerate([(-3.6,-.2),(3.6,-.2),(3.6,18),(-3.6,18)]):
        q=H@np.array([x,z,1])
        guide.append(dict(id=rows[0]['id'],face=rows[0]['face'],corner=['BL','BR','TR','TL'][i],x_pitch=x,z_pitch=z,u=round(q[0]/q[-1],6),v=round(q[1]/q[-1],6)))
    return guide
if __name__=='__main__':
    rows=[];corners=[]
    for k in data:
        rec=measure(k,'raw' if len(sys.argv)>1 else 'thumb')
        corners.extend(fit(rec));rows.extend(rec)
        print(k,len(rec),sum(r['method']=='bright-region fit' for r in rec))
        print('Rose centre',rec[-13])
    root='cache/' if len(sys.argv)==1 else ''
    tabulate(rows,root+'glass_features.csv',list(rows[0])+['axis_cw_from_up_deg'])
    tabulate(corners,root+'glass_corners.csv')
