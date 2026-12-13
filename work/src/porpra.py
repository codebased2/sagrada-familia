"""Reconcile the two ray paths at the pond. The extra area lights are
diffuse stand-ins for local bounce on the trees and people. Direct sight of
the panels in a glossy path hides the architecture reflected behind them.
The real street bulbs and visible incandescent trails stay in reflections.
"""
import sys,os
sys.path.insert(0,os.path.dirname(__file__))
import common
from rodar import openfile
openfile(common.option('from','FestaD'))
from stage import *
def trim(ob,factor):
    if ob.data.animation_data:
        for a in channels(ob.data):
            if a.data_path=='energy':
                for k in a.keyframe_points:k.co.y*=factor
                a.update()
    else:ob.data.energy*=factor
def match_water():
    for ob in sc.objects:
        if ob.type!='LIGHT':continue
        d=ob.data;n=ob.name
        if n.startswith(('Llum a la pell','Llum reflectida','Alzina','Ponent • contorn','Reflexos de la festa','Traca • llum indirecta')):
            ob.visible_glossy=False
            ob.visible_transmission=False
            if hasattr(d,'specular_factor'):d.specular_factor=.0
        if n.startswith('Ponent • contorn'):
            trim(ob,.391)
            d.color=srgb('f9d1a2')[:3]
        elif n.startswith('Llum a la pell'):
            trim(ob,.76 if ob.location.y<.0 else .491)
            d.color=srgb('ffdfbc')[:3]
        elif n.startswith('Llum reflectida'):
            trim(ob,.481)
            d.color=srgb('d8ddf3')[:3]
        elif n.startswith('Punt de llum'):
            # Small, bright evolving cores. Their apparent size tracks the
            # source as it breaks into many short trails.
            d.shadow_soft_size=.41+.091*sin(ob.location.y*.741)
            trim(ob,.66 if ob.location.y<12.53 else .358)
        elif n.startswith('Traca • llum indirecta'):
            trim(ob,.474 if ob.location.y<9.6 else .273)
        elif n.startswith('Reflexos de la festa'):
            trim(ob,.917)
    note('Water witnesses',[(ob.name,ob.visible_glossy) for ob in sc.objects if ob.name.startswith('Llum a la pell')])
    # More short, wind-driven capillaries in the neighbourhood of the eye.
    ob=next(o for o in sc.objects if o.name.startswith('Làmina • garbí'))
    m=ob.data.materials[0];nt=m.node_tree
    for n in nt.nodes:
        if n.type=='BUMP':
            n.inputs['Strength'].default_value=.144
            n.inputs['Distance'].default_value=.035
    keys=ob.data.shape_keys.key_blocks
    data=np.empty((len(keys[0].data),3),'f')
    keys[0].data.foreach_get('co',data.ravel())
    for j,k in enumerate(list(keys)[1:]):
        p=np.empty_like(data);k.data.foreach_get('co',p.ravel())
        p[:,2]=data[:,2]+(1.33 if j//2 in (2,5) else 1.176)*(p[:,2]-data[:,2])
        k.data.foreach_set('co',p.ravel())
    # The protected side of the street remains blue. Keep near faces animated
    # and reduce the reach of the large secondary sources across the trees.
    if 'range' in args:
        for ob in sc.objects:
            if ob.type!='LIGHT':continue
            if not ob.name.startswith(('Traca • llum indirecta','Punt de llum')):continue
            ob.data.use_custom_distance=True
            ob.data.cutoff_distance=81.71 if ob.location.y>8. else 113.49
    if 'ombra' in args:
        # Rough, weathered jib steel. Reduce reflectivity of the upperworks
        # so the jib separates from the luminous diagonal trails behind it.
        con={}
        for ob in sc.objects:
            if ob.type!='MESH' or not ob.name.startswith(('Ploma de gelosia','Capsal i limitador','Torreta, cabina','Fust • 24 HC')):continue
            hot=ob.name.startswith(('Ploma','Capsal'))
            for slot in ob.material_slots:
                p=slot.material
                if not p or not p.name.startswith('710 •'):continue
                k=(p,hot)
                if k not in con:
                    m=con[k]=p.copy();m.name=p.name+' • ombra'
                    bs=m.node_tree.nodes.get('Principled BSDF')
                    if not bs:continue
                    c=bs.inputs['Base Color'].default_value
                    fact=(.137,.163,.269) if hot else (.362,.436,.511)
                    bs.inputs['Base Color'].default_value=tuple(v*t for v,t in zip(c,fact))+(1.,)
                    bs.inputs['Roughness'].default_value=.653
                    bs.inputs['Specular IOR Level'].default_value=.141 if hot else .276
                    bs.inputs['Metallic'].default_value=.43
                slot.material=con[k]
        note('Jib materials',[(p.name,h) for p,h in con])
    sc.frame_set(1281)
match_water()
finish(option('take','FestaE'),'1281,1288,1297,1303,1308',1306)
