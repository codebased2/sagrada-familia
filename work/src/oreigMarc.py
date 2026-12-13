"""Raking light across the lion of Mark. Vary the texture of the lifting gear independently of the sculpture."""
import os,sys
sys.path.insert(0,os.path.dirname(__file__))
from rodar import openfile
openfile('AlbaMarc')
from common import *
from stage import save
from mathutils import Vector
labels={'lona de taronja':['633326','904224','c8491c','e67e48'],'passador':['713120','ac4f29','d8773a','f19754'],
'pòrtic':['49423d','a2761b','e9b132','f4cd64'],'ferro':['262325','2b2d31','51483d','968c82'],
'politja':['3d3830','55514e','79726a','aea9a1'],'reforç tèxtil':['1f1819','302727','393538','6d646a']}
for tag,palette in labels.items():
    m=D.materials['Marc • '+tag]
    nt=m.node_tree;ps=nt.nodes['Principled BSDF']
    co=nd(nt,'ShaderNodeTexCoord',-1361,-250).outputs['Object']
    large=noise(nt,co,4.74,-1054,181,4.3,.647,.087)
    scuff=noise(nt,co,31.89,-1054,-164,3.,.631,.362)
    fine=noise(nt,co,143.22,-1054,-396,3.,.622,.353)
    pattern=mix(nt,large,scuff,'MIX',.37,-829,143)
    colour=ramp(nt,pattern,list(zip([.244,.341,.512,.741],palette)),-597,256)
    if tag in ('pòrtic','ferro','politja'):
        prop=ramp(nt,scuff,[(.266,'ededed'),(.305,'000000'),(.693,'000000'),(.736,'ffffff')],-638,-49)
        colour=mix(nt,colour,srgb('645147'),'MIX',prop,-291,155)
    nr=nd(nt,'ShaderNodeBump',-283,-209)
    nr.inputs['Distance'].default_value=.00173
    nr.inputs['Strength'].default_value=.712
    edge(nt,fine,nr.inputs['Height'])
    edge(nt,colour,ps.inputs['Base Color']);edge(nt,nr.outputs[0],ps.inputs['Normal'])
m=D.materials['Tassos • lleó de Marc'];nt=m.node_tree;ps=nt.nodes['Principled BSDF']
ps.inputs['Subsurface Weight'].default_value=.0627
ps.inputs['Coat Weight'].default_value=.026
ps.inputs['Subsurface Scale'].default_value=.009
# The sockets and edge of the manubrium remain in shadow. Preserve the original white marble in daylight.
src=ps.inputs['Base Color'].links[0].from_socket
co=nd(nt,'ShaderNodeTexCoord',-1452,-544).outputs['Object']
sand=noise(nt,co,11.51,-1107,-603,5,.63,.311)
flecks=ramp(nt,sand,[(.272,'997d65'),(.35,'d7cdb7'),(.455,'f7f3ec'),(.573,'f2f5fa'),(.706,'ffffff')],-818,-605)
edge(nt,mix(nt,src,flecks,'MULTIPLY',.657,327,-103),ps.inputs['Base Color'])
for node in list(nt.nodes):
    if node.type=='BUMP' and node.inputs['Distance'].default_value>.01:
        node.inputs['Distance'].default_value=.027
# Move the work light around the shoulder so the moving chiselled planes pick up a narrow edge.
sc.frame_set(1116)
leo=sc.objects['Marc • Maniobra del lleó']
ctr=leo.matrix_world @ (sum((Vector(p)for p in leo.bound_box),Vector())/8)
for o in sc.objects:
    if o.type!='LIGHT' or not o.name.startswith('Primera maniobra'):continue
    if '1' in o.name:
        ray=o.location-ctr
        ray.rotate(Quaternion((0.,0.,1.),-.394))
        o.location=ctr+ray
        q=(-ray).to_track_quat('-Z','Y')
        if o.rotation_mode=='QUATERNION':o.rotation_quaternion=q
        else:o.rotation_euler=q.to_euler()
        o.data.size*=.58
    else:
        o.data.size*=.679
    for c in channels(o.data):
        if c.data_path=='energy':
            for p in c.keyframe_points:p.co_ui=(p.co.x,p.co.y*(1.133 if '1' in o.name else 1.294))
            c.update()
print('Checked',len(labels),'surfaces',ctr)
save('MarbreU',1125)
