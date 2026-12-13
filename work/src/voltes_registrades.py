"""Measured high vaults. Newly calibrated photographic views over a registered
3-D ceiling scan, in object coordinates. Independent placement by bay, rib and
working height. No camera projection, billboard or retained actors."""
from vidre import *
from registre import Survey
from instants import volta,altell
from functools import lru_cache
from pathlib import Path
import numpy as np
@lru_cache(1)
def survey():
    return Survey('interiors')
REG={
 'Naus':[('62232348',.888,1.103),('62125746',.345,2.314)],
 'Creuer':[('62232348',.802,.887),('175879188',.912,.873),('175879204',.991,.931)],
 'Presbiteri':[('175879189',.693,1.376),('175879204',.413,.981),('197452340',.736,1.461)]}
@lru_cache(None)
def attributes(key):
    return np.load(BASE/'surf/interior'/(str(key)+'.npy'))
def scalar(nt,mode,a,b,x,y,clamp=True):
    n=nd(nt,'ShaderNodeMath',x,y);n.operation=mode;n.use_clamp=clamp
    for i,t in enumerate((a,b)):
        if type(t)==float:n.inputs[i].default_value=t
        else:edge(nt,t,n.inputs[i])
    return n.outputs[0]
def hsv(nt,inp,sat,val,x,y):
    h=nd(nt,'ShaderNodeHueSaturation',x,y)
    h.inputs['Saturation'].default_value=sat
    h.inputs['Value'].default_value=val;edge(nt,inp,h.inputs['Color'])
    return h.outputs[0]
def intrinsic(nt,key,base,late=True):
    raw=hsv(nt,base,.621,.947,-1523,321)
    raw=mix(nt,raw,(.859,1.098,1.322,1.),'MULTIPLY',1.,-1181,339)
    # Multi-view sampling in the metric survey. Each UVW includes its
    # independent three-dimensional occlusion confidence.
    for j,(ident,amount,power) in enumerate(REG[key]):
        k=532+j*357
        attr=nd(nt,'ShaderNodeAttribute',-2669,k);attr.attribute_name='Pla • '+ident
        conf=nd(nt,'ShaderNodeSeparateXYZ',-2416,k-51);edge(nt,attr.outputs['Vector'],conf.inputs['Vector'])
        col=pic(nt,BASE/'photography/raw'/(ident+'.jpg'),-2113,k+117)
        col.extension='EXTEND';col.interpolation='Linear'
        edge(nt,attr.outputs['Vector'],col.inputs['Vector'])
        lifted=hsv(nt,col.outputs[0],1.07,power,-1747,k+193)
        fac=scalar(nt,'MULTIPLY',conf.outputs['Z'],float(amount),-1358,k+137)
        raw=mix(nt,raw,lifted,'MIX',fac,-872+252*j,k-112)
    # Sublinear reflectance response separates mottling in the stone from
    # the residual cast of the colour surveys, especially at the piers.
    gamma=nd(nt,'ShaderNodeGamma',96,469)
    gamma.inputs[1].default_value=.875;edge(nt,raw,gamma.inputs[0])
    low=hsv(nt,gamma.outputs[0],.912,.972,355,561)
    albedo=mix(nt,low,(.396,.351,.288,1.),'MIX',.044 if not late else .038,595,673)
    # A mask for the world-facing portions of the glazing and actual fixtures.
    # Changes at consecration. The sun and area lights remain independent.
    br=nd(nt,'ShaderNodeRGBToBW',69,33);edge(nt,raw,br.inputs[0])
    bulb=ramp(nt,br.outputs[0],[(.006,(.038,.038,.038)),(.204,(.223,.223,.223)),(.513,(.387,.387,.387)),(.817,(.876,.876,.876)),(1.,(1.837,1.837,1.837))],341,48)
    shade=mix(nt,raw,bulb,'MULTIPLY',1.,625,119)
    return albedo,shade
@lru_cache(None)
def surfaces(key,late=True):
    s=survey()
    ma=[]
    for j,tex in enumerate(s.images):
        name='Voltes · '+key+' '+str(j)+' / 9of9'
        m=mat(name,'b4a694',.713,.016)
        nt=m.node_tree
        bs=nt.nodes['Principled BSDF'];bs.location=(1322,534)
        nt.nodes['Material Output'].location=(1751,531)
        original=pic(nt,s.folder/tex,-2193,143)
        original.interpolation='Linear'
        stone,light=intrinsic(nt,key,original.outputs[0],late)
        edge(nt,stone,bs.inputs['Base Color']);edge(nt,light,bs.inputs['Emission Color'])
        strength=bs.inputs['Emission Strength']
        if late:anim(strength,'default_value',[(844,.42),(849,.446),(854,.566),(859,.812),(865,.974)])
        else:anim(strength,'default_value',[(704,.093),(767,.154),(780,.181),(806,.123),(830,.184),(839,.238),(843,.416),(844,.967)])
        m.cycles.emission_sampling='NONE'
        co=nd(nt,'ShaderNodeTexCoord',-662,-173).outputs['Object']
        rough=noise(nt,co,15.532,-386,-512,4.7,.758,.275)
        pore=noise(nt,co,83.76,-382,-807,3.44,.636,.334)
        uneven=mix(nt,rough,pore,'MIX',.641,-80,-313)
        b=nd(nt,'ShaderNodeBump',748,-387)
        b.inputs['Strength'].default_value=.418;b.inputs['Distance'].default_value=.0043
        edge(nt,uneven,b.inputs['Height']);edge(nt,b.outputs[0],bs.inputs['Normal'])
        edge(nt,ramp(nt,rough,[(.161,(.336,.336,.336)),(.807,(.853,.853,.853))],1073,-272),bs.inputs['Roughness'])
        ma.append(m)
    return ma
def place(pick,label,cat,key,begin,at=0,late=False,v=None,shift=(0,0,0),end=None):
    if not np.any(pick):return
    s=survey();s.channels={k:attributes(k) for k,_,_ in REG[key]}
    a=begin if begin>at else 1
    return s.make(pick,label,cat,a,end,materials=surfaces(key,late),start=a+2 if a>1 else None,amount=.093,offset=shift,v=v)
def stages(at=704,late=False,include_walls=False):
    s=survey()
    zyx=s.centre()
    x,y,z=zyx.T;X=np.abs(x);Y=np.abs(y);ss=np.sign(x)
    # The vault assembly closes from supports to the key openings.
    # Bay boundaries use the nave axis, not the world grid.
    sinuous=np.sin(x*2.831+y*1.916+z*.311)
    bn=np.clip(np.floor((y+52.5)/7.5),0.,4.)
    bu=np.clip(np.floor((X-7.5)/7.5),0.,3.)
    dx=np.abs((X+3.75)%7.5-3.75);dy=np.abs((y+3.75)%7.5-3.75)
    iskey=(dx>2.519)&(dy>2.417)
    vertical=np.maximum(0.,z-27.)/15.
    roof=np.where(X<7.6,43.,28.)
    thrust=np.clip((z-roof+2.213)/3.77,0.,1.)
    # The original scanner occasionally spans opposite piers. Keep all small
    # connecting faces. Roof, walls and fittings form separate assemblies.
    gap=s.range()
    accepted=(np.linalg.norm(gap,axis=1)<8.74)&(z>=.03)
    # The horizontal ledges are 45 m/30 m, while the vertical rises and their
    # sloping ties continue below them. Lower shafts are analytical stone.
    gt=(z>26.813)&((X>5.)|(z>35.211)|(y>14.3))
    from nervis import replace
    gt&=~replace(X,Y,z)
    nave=(y< -14.782)&gt&accepted
    north=(y>14.535)&gt&accepted
    middle=gt&accepted&~(nave|north)
    timing=np.where(X>7.564,volta(bn,ss,0)-.75*np.minimum(1.,bu),volta(bn,ss,2))
    timing=timing+2.07*(thrust-.573)+.607*iskey+.19*sinuous
    timing=np.where((z<38.)&(X<7.899)&(X>5.063),np.maximum(771+1.416*bn+ss*.82, timing-5.103),timing)
    over=np.where(X<14.792,827.176+np.clip((z-32.)/27.,0.,1.)*11.146 +.061*(15.-abs(x))+.57*ss, 811.298+.26*(X-14.664)+np.clip((z-27.)/18.,0.,1.)*4.76+.763*ss)
    timing=np.where(middle,over+.576*iskey+.953*np.sign(y)+.264*sinuous,timing)
    r=np.hypot(x,y-23.5)
    timing=np.where(north,807.146+np.clip((z-27.)/45.,0.,1.)*35.76+1.648*ss+1.196*np.cos(r*1.353),timing)
    from petxines import coursing
    timing=coursing(x,y,z,middle,north,nave,timing)
    timeline=np.round(timing).astype(int)
    for key,region,caption in [('Naus',nave,'Naixement de les voltes'),('Creuer',middle,'Creuer i transsepte'),('Presbiteri',north,'Llum de l’absis')]:
        idx=np.flatnonzero(region)
        if late:place(idx,caption,VAULTS,key,1,at,True)
        else:
            for f0 in np.unique(timeline[idx]):
                pick=idx[timeline[idx]==f0]
                place(pick,caption+'   '+str(f0),VAULTS,key,int(f0),at)
    note('Voltes •',int(nave.sum()),int(middle.sum()),int(north.sum()))
    if not include_walls:return
    # End walls, organ loft and apse. No captured congregation is carried over.
    around=(~gt)&accepted&(z>4.963)&(y>17.829)&(r>6.817)&(X<17.947)
    if late:
        # The pipe fronts and wooden console are rebuilt separately at full resolution.
        cases=(X>1.399)&(X<5.268)&(y>28.641)&(y<32.825)&(z<9.505)
        around&=~cases
        around&=~((X<1.454)&(y>40.672)&(z>5.481)&(z<13.331))
    northcorner=(X>9.625)&(y>9.493)
    lowwall=(z>2.426)|((X>17.634)&(y>17.826)&(z>.821))
    transept=(~gt)&accepted&lowwall&(y>=-15.417)&((X>21.674)|northcorner)&~around
    transept&=~((np.hypot(x-.072-15.061*ss,y-15.175)<1.136)&(z<13.163))
    sides=(~gt)&accepted&(z>11.14)&(y< -15.417)&(X>15.654)
    if late:
        # Underside of the pitched cantoria and window trim rebuilt from sections.
        sides&=~((X>15.921)&(z<16.847))
        newdrum=(X>12.086)&(X<24.311)&(y>11.19)&(y<23.216)&(z<26.211)
        around&=~newdrum;transept&=~newdrum
    place(around,'Camí de ronda i cor',CHANCEL,'Presbiteri',1,at,late)
    place(transept,'Murs del transsepte',CHANCEL,'Creuer',1,at,late)
    place(sides,'Tribunes del cant',CHANCEL,'Naus',1,at,late)

