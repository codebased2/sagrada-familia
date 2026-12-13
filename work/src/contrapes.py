"""Re-seat the feet farther back. Keep both hands on the same bar across the
29 CMU poses and let the shoulder line and neck carry more of the effort."""
import sys,os
sys.path.insert(0,os.path.dirname(__file__))
from rodar import openfile
openfile('RoserR')
from common import *
from stage import save
import rostres
height=1.781
actor=next(o for o in sc.objects if o.name.startswith("Ofici • cpush"))
hat=next(o for o in actor.children if o.name.startswith('Roba'))
sk=actor.data.shape_keys
A=np.load(BASE/'guests/poses/cpushD.npz')
B=np.load(BASE/'guests/empotrar.npz')
C=np.load(BASE/'guests/empeny.npz')
assert np.array_equal(B['f'],C['f']) and len(sk.key_blocks)==29
co=B['co']
assert co.shape==(29,len(sk.key_blocks[0].data),3)
# Anatomical mesh is in local height units. Solve the first point on
# the bar and carry the cart centre independently through every step.
for j,k in enumerate(sk.key_blocks):
    k.data.foreach_set('co',np.ascontiguousarray(co[j],dtype='f').ravel())
actor.data.vertices.foreach_set('co',np.ascontiguousarray(co[0],dtype='f').ravel())
actor.data.update()
locy=next(c for c in channels(actor) if c.data_path=='location' and c.array_index==1)
for k in locy.keyframe_points:
    k.co_ui=(k.co.x,k.co.y-.217)
locy.update()
# Keep each orientation in the same hemisphere across the stride wrap.
quats=[];pos=[]
for j,pt in enumerate(A['head']):
    before=Matrix(A['headrot'][j]).to_quaternion()
    q=rostres.aim('cpush',j,29,before)@Quaternion((1,0,0),.073)
    if quats and q.dot(quats[-1])<0:q.negate()
    pivot=V((-.0015,-.003,-.063))
    pos.append(V(pt)+(before@pivot)-(q@pivot))
    quats.append(q)
seq=next(c for c in channels(sk) if c.data_path=='eval_time')
for c in channels(hat):
    if c.data_path not in ('rotation_quaternion','location'):continue
    vals=(quats if c.data_path=='rotation_quaternion' else pos)
    samples=np.asarray(vals)[:,c.array_index]
    for k in c.keyframe_points:
        t=k.co.x
        frame=seq.evaluate(t)
        k.co_ui=(t,float(np.interp(frame,[sk0.frame for sk0 in sk.key_blocks],samples)))
    c.update()
# In the first cut the old grip was centred at -2.238 + .698 = -1.54 m.
# Check the vorticity of each grip in the moving frame against the previous load.
a=co[:,-3744:,:].astype(float)-C['co'][:,-3744:,:]
gap=abs(a[:,:,1]*height+.217)
print('Grip residual mm',np.percentile(gap*1000,[10,30,50,75,90,96]),flush=True)
assert np.median(gap)<.00001
assert actor.scale.z>1.78
tr=next(o for o in sc.objects if o.name.startswith('Bogie • 1890s'))
curve=next(c for c in channels(tr) if c.data_path=='location' and c.array_index==1)
err=max(abs(locy.evaluate(t)-curve.evaluate(t)+2.455) for t in np.arange(270.,324.,.25))
print('Relative offset along the rails',err,flush=True)
assert err<.001
save('CarroU',287)
