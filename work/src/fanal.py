"""Avenida and shop lighting for the three blue-hour views. Pole centres share
the stationing and kerb normals of teixit. Shared photometry by circuit.
A particular set of dwellings or lamps is illustrative, not a survey.
"""
from common import *
from barcelona import level
from eixos import survey_axis,site_xy,street_segment
from random import Random
from llums import DUSK,EIX,bind

@lru_cache(None)
def lampfamily(i):
    col=['ffe0b7','ffc175','ffe7c6','ffc58a','ffdea1','ffc580','ffd499','ffbf78','ffe2bd','ffdaad','f5eecf','ffb165'][i]
    # Near lights share separate pools and shadow penumbrae.
    power=[146.,263.,178.,198.,216.,177.,244.,196.,144.,231.,187.,157.][i]
    kind='SPOT' if i<9 else 'POINT'
    d=D.lights.new('Circuit %02d · calçada'%(1+i),kind)
    d.color=srgb(col)[:3];d.shadow_soft_size=.361
    d.use_shadow=True
    if kind=='SPOT':
        d.spot_size=2.491;d.spot_blend=.817
    anim(d,'energy',[(f,power*(2.414 if f<=1115 else 1.157 if f>=1369 else 1.)*min(1.,max(0.,t*1.44-(i%3)*.066))**1.417) for f,t in DUSK])
    return d

@lru_cache(None)
def bulb(i,hood=False):
    m=mat('Aparador %d'%i if hood else 'Òptica pública '+str(i),'665341' if hood else 'dccebc',.47,.073)
    bs=m.node_tree.nodes['Principled BSDF']
    bs.inputs['Emission Color'].default_value=srgb(['ffb773','ffc379','ffe1a2','fff7d7','e68643','ffefcf','ffc078','f9dcba','ffdf9b','f6eed5','fff2dd','ff7556'][i])
    power=[8.43,10.14,9.96,12.61,3.97,4.66,8.19,5.42,7.69,10.31,12.41,7.09][i]*(.111 if hood else 1.)
    anim(bs.inputs['Emission Strength'],'default_value',[(f,power*max(0.,min(1.,t*1.16-(i%4)*.034))**1.26) for f,t in DUSK])
    m.cycles.emission_sampling='NONE'
    return m

def roads(first,last):
    rng=Random(70703)
    g=Geo()
    count=0
    for dim in [0,1]:
        for k in range(-17,17):
            for j in range(-16,17):
                lo,hi=street_segment(dim,k,j)
                mid=site_xy(dim,k,(lo+hi)*.5)
                r=hypot(*mid)
                if r>2051:continue
                if last<=1161 and mid[0]>.11*r and mid[1]>132.:continue
                if r>1031. and (mid[0]<-1334 or mid[1]>1643 or mid[0]>1048):continue
                near=r<476.
                light=r<628.
                if not light and rng.random()<.187:continue
                # A few lamp circuits on the other side of the sea of roofs
                # are occluded by blocks missing from the 2.2 km city mesh.
                n=5 if near else 4
                for side in (-1,1):
                    if not dim and not k and not j and side==-1:continue
                    if not near and (j+side>0 and side<0 or j+side<=0 and side>0):continue
                    lampcode=rng.choices([0,1,2,3,4,5,6,7,8],weights=[18,16,13,8,12,12,9,11,26])[0]
                    for v in range(n):
                        if rng.random()<.042:continue
                        u=blend(lo+20.573,hi-20.3,v/(n-1))
                        x,y=site_xy(dim,k,u,5.637*side)
                        h=level(x,y)+7.913
                        hue=lampcode if rng.random()<.82 else rng.randint(0,8)
                        outer=.392 if near else .587
                        g.sphere((x,y,h-.127),(outer,.328 if near else .429,.174 if near else .336),bulb(hue),5,3)
                        if light:
                            o=obj('Fanals de l’Eixample',lampfamily(hue),EIX)
                            o.location=x,y,h-.273
                            tilt=V((-.146*side,0,-1.) if not dim else (0,-.146*side,-1.))
                            o.rotation_euler=tilt.to_track_quat('-Z','Y').to_euler()
                            count+=1
                        if not near or rng.random()<.583 or not dim and not k and not j:continue
                        for d in [-.643,.643]:
                            vx,vy=site_xy(dim,k,u+rng.uniform(-.047,.047),2.814*side+d)
                            z=level(vx,vy)
                            g.sphere((vx,vy,z+.717),(.188,.172,.114),bulb(11 if side<0 else 10),5,3)
                    # Lighting scattered by the lobed crown of each junction.
                if light and rng.random()<.813:
                    x,y=site_xy(dim,k,lo+rng.uniform(-3.,3.),rng.choice([-1.,1.])*8.39)
                    h=level(x,y)
                    o=obj('Cruïlla de nit',lampfamily(9+rng.randint(0,2)),EIX)
                    o.location=(x,y,h+5.199)
                    count+=1
    bind(g,first,last,'Fanals i punts de pas')
    note('Projectors del barri',count)

