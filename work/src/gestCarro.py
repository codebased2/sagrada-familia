"""Fit waistcoat, collar and head to the push. Hands stay bolted to the rail."""
import os,sys
sys.path.insert(0,os.path.dirname(__file__))
from rodar import openfile
openfile('CarroU')
from common import *
from stage import save
actor=next(o for o in sc.objects if o.name.startswith("Ofici • cpush"))
hat=next(o for o in actor.children if o.name.startswith('Roba'))
height=actor.scale.z
assert abs(height-1.781)<.001
for c in channels(hat):
    if c.data_path!='location':continue
    adjust=[0.,.103,-.014][c.array_index]/height
    for k in c.keyframe_points:k.co_ui=(k.co.x,k.co.y+adjust)
    c.update()
# Continue the folded kerchief down into the collar on the trailing edge.
for u in hat.data.vertices:
    x,y,z=u.co
    if z<-.056:
        q=min(1.,max(0.,(-z-.059)/.044))
        u.co=(x*(1.+q*.086),y+q*.006,z-q*(.016+.004*cos(102*x)))
hat.data.update()
def fall(v):
    u=np.clip(v,0.,1.)
    return u*u*(3.-2.*u)
sk=actor.data.shape_keys
for i,k in enumerate(sk.key_blocks):
    a=np.empty((len(k.data),3),dtype='f')
    k.data.foreach_get('co',a.ravel());a*=height
    q=a[:-3744]
    x,y,z=q.T.copy()
    weight=fall((z-.867)/.247)*fall((1.387-z)/.166)
    medial=fall((.224-np.abs(x))/.071)
    # Add cloth below the shoulder and keep the breast from collapsing on the forward lean.
    center=-.124-.41*(z-.89)
    back=fall((y-center+.11)/.207)
    q[:,1]+=weight*medial*(.028*back-.073*(1.-back))
    q[:,0]+=weight*medial*x*.065
    # Remove the high, thin edge of the original open collar.
    drape=fall((z-1.19)/.142)*fall((.262-np.abs(x))/.098)
    q[:,2]-=drape*(.065*back+.021*(1.-back))
    q[:,1]+=(.063-.078*back)*drape
    # Round the underarm and ease the cap. Preserve all elbow and wrist contacts.
    out=fall((abs(x)-.107)/.111)*fall((z-.96)/.173)
    q[:,0]-=.064*out*x
    q[:,1]-=.034*out*back
    q[:,2]-=.012*out
    a/=height
    k.data.foreach_set('co',a.ravel())
    if i==0:actor.data.vertices.foreach_set('co',a.ravel())
actor.data.update()
sc.frame_set(287)
print('Posture',actor.name,hat.name,sc.camera.name,'lens',sc.camera.data.lens,'stop',sc.camera.data.dof.aperture_fstop)
cam=sc.camera.data
if cam.dof.use_dof and cam.dof.aperture_fstop>3.89 and not any(c.data_path=='dof.aperture_fstop' for c in channels(cam)):
    # Depth falls away behind the rail as the camera clears the man.
    f=cam.dof.aperture_fstop
    anim(cam.dof,'aperture_fstop',[(278,f),(284,min(3.846,f)),(291,min(3.44,f)),(298,f)],'BEZIER')
save('BogieU',287)
