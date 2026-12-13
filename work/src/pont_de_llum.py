"""Carry the same lens and physical camera path through the stone forest.
Record a second exposure of the new glazing and light before the dedication.
This camera overlaps the final view through the shoring towers in shot 08.
"""
import os,sys
sys.path.insert(0,os.path.dirname(__file__))
from rodar import openfile
openfile('09_Dedicacio')
from common import *
from stage import save
import json
first=211
sc.frame_set(844)
cam=sc.camera
# Hold 844's dress, inclusive of the lower steel stays of the crossing.
# The centre spokes are still present at this point.
F=844
for act in list(D.actions):
    for layer in act.layers:
        for strip in layer.strips:
            for bag in strip.channelbags:
                for fc in bag.fcurves:
                    if len(fc.keyframe_points)==0:continue
                    points=fc.keyframe_points
                    x=fc.evaluate(F);points.clear()
                    points.insert(F,x).interpolation='CONSTANT';fc.update()
sc.frame_start=822
sc.frame_end=846
loc0=cam.matrix_world.translation.copy();q0=cam.matrix_world.to_quaternion()
lens=cam.data.lens;focus=cam.data.dof.focus_distance
cam.animation_data_clear();cam.data.animation_data_clear()
cam.rotation_mode='QUATERNION'; prev=None
tab={}
# Earlier moments align exactly. In the clear range the carriage accelerates
# slightly to meet the first sample of the next shot, avoiding a long step.
for n in range(first-1,230):
    if n<=228:
        z=json.loads((BASE/'finish/z2880/DN08'/f'{n}.json').read_bytes())
        m=Matrix(z['view'])
        a=m.translation;b=m.to_quaternion()
        k=0. if n<=224 else .49*((n-224.)/4.)**2.34
        a=a.lerp(loc0,k);b=b.slerp(q0,k)
        l=blend(z['lens'],lens,k)
        fc=blend(z['focus'],focus,k)
    else:
        a=loc0;b=q0;l=lens;fc=focus
    if prev is not None and b.dot(prev)<0:b.negate()
    prev=b
    t=n+615
    if first<=n<=228:tab[str(n)]=[t,.361]
    anim(cam,'location',[(t,a)])
    anim(cam,'rotation_quaternion',[(t,b)])
    anim(cam.data,'lens',[(t,l)])
    anim(cam.data.dof,'focus_distance',[(t,fc)])
    if n in [first,218,224,226,228,229]:note('Path',n,t,a,l)
(BASE/'farm/EJ08.json').write_text(json.dumps(tab))
save('DauratG',839)
