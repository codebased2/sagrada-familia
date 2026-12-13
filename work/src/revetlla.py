"""Replace the original 17 exposures with 57 independent plume simulations and filament exposures."""
import sys,os,json
sys.path.insert(0,os.path.dirname(__file__))
from rodar import openfile
import common
openfile(common.option('from','13d_Estany'))
from stage import *
import bengala as b
timing=json.loads((BASE/'farm'/'DE13.json').read_text())
dels=[]
for o in list(sc.objects):
    if o.type=='VOLUME' or o.name.startswith('Foc • reflexos i filaments'):dels.append(o)
D.batch_remove(dels)
for g in list(D.volumes):
    if not g.users:D.volumes.remove(g)
def flash(o,j):
    t=timing[str(j)][0]
    t0=(t+timing[str(j-1)][0])*.5
    t1=(t+timing[str(j+1)][0])*.5 if j<len(timing) else t+1
    o.animation_data_clear()
    for path in ['hide_render','hide_viewport']:
        anim(o,path,[(1276.,True),(t0,False),(t1,True)],'CONSTANT')
def draw(j,t):
    v=D.volumes.new('Partícules • %03d'%j)
    v.filepath='//../geometry/llum4/guia_%04d.vdb'%j
    assert Path(bpy.path.abspath(v.filepath)).is_file()
    v.materials.append(b.vapor())
    if hasattr(v,'render'):v.render.step_size=.317
    ob=obj('Fum de festa %04d'%j,v,b.PART)
    flash(ob,j);ob.display_type='WIRE'
    before={o.as_pointer() for o in D.objects if o.name.startswith('Foc • reflexos i filaments')}
    b.jets(t)
    for o in list(D.objects):
        if o.name.startswith('Foc • reflexos i filaments') and o.as_pointer() not in before:
            o.name='Festa • llum %04d'%j
            flash(o,j)
    print('EXPOSURE',j,t,flush=True)
for j,(t,angle) in timing.items():
    if t>=1292.31:draw(int(j),t)
finish(option('take','EstanyR'),'1278,1295,1306,1309',1307)
