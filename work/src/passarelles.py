"""The observed central void. Two differently sized gangways, two actual
tower cranes, independent hoisting trajectories and a positive handoff.
Stage in metres. These motions interpret the available photographs.
"""
import os,sys
sys.path.insert(0,os.path.dirname(__file__))
from rodar import openfile
openfile('NausT')
from common import *
from stage import save
from mathutils import Matrix
sc.frame_set(810)
cat='03 • Obra/Passeres penjades'
def unwrap(q,p):
    return p+((q-p+pi)%T-pi)
def update(ob,prop,index,series):
    fc=next(c for c in channels(ob)if c.data_path==prop and c.array_index==index)
    f0=series[0][0];f1=series[-1][0]
    others=[(float(k.co.x),float(k.co.y))for k in fc.keyframe_points if k.co.x<f0 or k.co.x>f1]
    pts=sorted(others+series)
    fc.keyframe_points.clear()
    fc.keyframe_points.add(len(pts))
    fc.keyframe_points.foreach_set('co',np.array(pts,'f').ravel())
    for k in fc.keyframe_points:k.interpolation='LINEAR'
    fc.update()
def monotone(points,t):
    j=0
    while j<len(points)-2 and t>points[j+1][0]:j+=1
    def delta(i):return (points[i+1][1]-points[i][1])/(points[i+1][0]-points[i][0])
    def deriv(i):
        if i==0 or i==len(points)-1:return 0.
        a=delta(i-1);b=delta(i)
        return 2.*a*b/(a+b) if a*b>0. else .0
    dt=points[j+1][0]-points[j][0];u=clamp((t-points[j][0])/dt)
    return blend(points[j][1],points[j+1][1],ease(u))+dt*(u*(1-u)**2*deriv(j)-u*u*(1-u)*deriv(j+1))
code=mat('Passeres • corretges','f2aa34',.571)
def fly(crane,deck,start,lands,back,z,length,points):
    hook=sc.objects['Pasteca i ganxo.'+crane].parent
    cart=hook.parent
    boom=cart.parent
    x0,y0,h=boom.matrix_world.translation
    wire=sc.objects['Cable • variable height.'+crane]
    o=sc.objects['Passera de ferrallistes.'+deck]
    names=[ob.name for ob in hook.children]
    note('Hook',crane,names,x0,y0,h)
    for ob in list(hook.children):
        if ob.name.startswith(('Materials de l’encofrat.001','Jàssera de repartiment.001','Cubilot i palanca.004')):
            ob.animation_data_clear();ob.hide_render=True;ob.hide_viewport=True
            note('Cleared',ob.name)
    def status(t):
        sc.frame_set(int(t),subframe=t%1)
        return (t,boom.rotation_euler.z,cart.location.x,hook.location.z,hook.rotation_euler.z)
    a=status(start);b=status(back)
    note('Track ends',a,b)
    knots=[a]
    sling=5.124
    for f,x,y,alt,yaw in sorted(points+[(lands-.12,0.,8.873,z+sling,0.),(lands+.49,0.,8.873,z+sling,0.)]):
        q=unwrap(atan2(y-y0,x-x0),knots[-1][1])
        r=hypot(x-x0,y-y0)
        mast=prop(f,[(785.,52.313),(787.,63.195),(790.,76.72),(792.,81.832)]) if crane=='005' else h
        knots.append((f,q,r,alt-mast,unwrap(yaw-q,knots[-1][4])))
    knots=sorted(knots+[b])
    for l,r in zip(knots,knots[1:]):assert max(abs(r[1]-l[1]),abs(r[4]-l[4]))<1.723,(l,r)
    frames=[j*.125 for j in range(start*8,back*8+1)]+[row[0]for row in knots]
    frames=sorted(set(frames))
    for j,(ob,p,ind)in enumerate([(boom,'rotation_euler',2),(cart,'location',0),(hook,'location',2),(hook,'rotation_euler',2)],1):
        data=[(v[0],v[j]) for v in knots]
        poses=[(f,monotone(data,f))for f in frames]
        update(ob,p,ind,poses)
        if ob==hook and p=='location':update(wire,'scale',2,[(f,-v)for f,v in poses])
    # The slings stay with the hook after the load is pinned at each end.
    g=Geo()
    for s in [-1.,1.]:
        g.rod((0.,0.,-.716),(s*2.683,.0,-2.934),.034,'Cable',9)
        g.rod((s*2.61,.0,-2.934),(s*2.799,.0,-2.934),.084,'Steel',12)
        for side in [-1.,1.]:
            g.rod((s*2.70,.0,-2.971),(s*2.69,.622*side,-sling-.123),.036,code,8)
            g.rod((s*2.69,.622*side,-sling-.123),(s*2.57,.622*side,-sling-.123),.078,'Steel',8)
    g.box((0.,0.,-2.97),(5.746,.223,.197),'Yellow')
    coupling=g.make('Eslingues de muntatge '+deck,cat,start,back,parent=hook)
    release=lands+.4
    anim(coupling,'scale',[(start,1.),(release,1.),(release+.802,.91),(release+2.342,.664)],index=2)
    held=o.copy();held.data=o.data.copy()
    held.name='Passera que arriba '+deck
    held.animation_data_clear()
    held.data.transform(Matrix.Translation((0.,-8.873,-z-sling)))
    held.parent=hook;held.matrix_parent_inverse=Matrix.Identity(4)
    held.location=(.0,.0,.0)
    o.users_collection[0].objects.link(held)
    show(held,start,lands)
    # Check the lugs as the animated hoist releases to the static supports.
    sc.frame_set(lands-1,subframe=.95)
    bpy.context.view_layer.update()
    world=hook.matrix_world.copy()
    note('At release',tuple(world.translation),tuple(held.matrix_world.translation))
    error=max((world@v.co-o.matrix_world@w.co).length for v,w in zip(held.data.vertices,o.data.vertices))
    note('Residual at handover',deck,round(error*1000,4),'mm')
    assert error<.001
    for f in range(start,back+1):
        sc.frame_set(f)
        if f in (start,lands-6,lands-4,lands-2,lands,lands+1,back):
            note('Elevation',deck,f,tuple(round(x,2)for x in hook.matrix_world.translation),round(h-wire.scale.z,3))
fly('005','004',785,808,817,32.316,10.792,[
  (787,1.196,62.76,38.479,-.871),(790,-9.824,55.441,51.148,-.721),(793,-16.298,40.263,61.491,-.457),
  (796,-13.416,26.226,57.417,-.311),(799,-9.103,17.591,58.841,-.214),
  (801,-3.64,12.894,56.793,-.106),(803.25,-.794,9.467,50.691,.049),
  (805.75,.0,8.873,40.173,.016),(807.19,.0,8.873,37.672,.002),
  (809.61,1.56,6.442,48.32,.17),(811,9.532,.57,55.72,.565),(814,18.71,1.382,51.56,1.34)])
fly('003','005',802,812,821,40.697,12.258,[
  (805,24.111,26.331,45.622,.716),(807.42,15.191,19.466,62.193,.368),
  (808.89,6.819,12.979,62.408,.195),(809.97,.735,9.429,55.46,.054),
  (810.85,.0,8.873,47.66,.01),(811.5,.0,8.873,45.958,.002),
  (813.94,-1.161,8.571,55.714,.419),(816.17,-6.022,6.871,58.172,1.149),
  (818.7,-7.493,4.71,48.616,1.574)])
# Keep steel already bolted to the lateral staging. Clear the empty carriers
# from the previous hook pass, which has been replaced above.
for ob in list(sc.objects):
    if ob.name.startswith('Retorn buit') and ob.parent and ob.parent==sc.objects['Pasteca i ganxo.003'].parent:
        ob.animation_data_clear();ob.hide_render=True;ob.hide_viewport=True
    if ob.name.startswith('Feix assentat') and ob.location.y>0:
        ob.animation_data_clear();ob.hide_render=True;ob.hide_viewport=True
save('PasseresS',809)
