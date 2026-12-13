"""Reeve the timber traveller on the fixed central standards. Take the
scaffold crown down from its highest platform. Bring the first park on by bed."""
import os,sys,re,math
sys.path.insert(0,os.path.dirname(__file__))
from rodar import openfile
openfile("RoserR")
from common import *
from stage import save
def fc(o,p,i=2):
    return next(c for c in channels(o) if c.data_path==p and c.array_index==i)
bridge=sc.objects["Grua de pont • cota del carro"]
z=fc(bridge,'location')
x=np.arange(420,475.05,.025)
old=np.array([z.evaluate(t) for t in x])
u=np.arange(-400,401)
weights=np.exp(-.5*(u/127.)**2)
med=np.convolve(np.pad(old,(400,400),mode='edge'),weights/weights.sum(),mode='valid')
def diff(t):
    # The hoist takes a run-up as it comes free of the first landing.
    # Subdue the up-and-down impression produced by the opposite camera speed.
    if t<=426.31 or t>=466.11:return 0.
    return float(np.interp(t,x,med-old))*.998*ease((t-426.31)/4.)*ease((466.11-t)/4.12)
def add(c):
    for k in c.keyframe_points:
        t,q=k.co
        dx=diff(t)
        if abs(dx)>0.:k.co_ui=(t,q+dx)
    c.update()
for name in ["Carro dels carreus","Extrem suspès","Dues caigudes"]:
    add(fc(sc.objects[name],"location"))
add(fc(sc.objects['Dues caigudes'],'scale'))
add(z)
for o in sc.objects:
    if o.name.startswith("Cota de maniobra"):
        # The crew rests on the work platform. Match the rail exactly at subframes.
        c=fc(o,'location')
        t0,t1=c.range()
        if t1<426 or t0>467:continue
        base0=round((np.interp(.5*(t0+t1),x,old)-c.evaluate(.5*(t0+t1))),4)
        origin=np.median([np.interp(k.co.x,x,old)-k.co.y for k in c.keyframe_points if 421<k.co.x<474])
        for k in c.keyframe_points:
            t,q=k.co
            if not (425.5<t<467.5):continue
            k.co_ui=(t,z.evaluate(t)-origin)
        for k in z.keyframe_points:
            t,h=k.co
            if t0+.01<t<t1-.01 and 426.31<t<466.11:
                c.keyframe_points.insert(t,h-origin,options={'FAST'}).interpolation='LINEAR'
        c.update()
eye=fc(sc.objects['Ganxo sense càrrega'],'location')
rope=fc(sc.objects['Dues caigudes'],'scale')
top=fc(sc.objects['Dues caigudes'],'location')
v=[abs(top.evaluate(t)-rope.evaluate(t)-eye.evaluate(t)) for t in np.arange(427,466,.04)]
print("Block pin maximum deviation",max(v),flush=True)
print('Carriage',[(f,round(z.evaluate(f),2)) for f in range(427,467,2)],flush=True)
# The last five half-lifts stay braced at the masonry while the deck above is removed.
def times(o):
    return [p.co.x for p in fc(o,'hide_render',0).keyframe_points]
def retire(o,end):
    if not o.animation_data:return
    for c in channels(o):
        if c.data_path not in ['hide_render','hide_viewport']:continue
        pts=c.keyframe_points
        if len(pts)!=4 or pts[1].co.x+.3>end:continue
        pts[2].co_ui=(max(pts[1].co.x+.1,end-.18),0)
        pts[3].co_ui=(end,1)
        c.update()
count=0
for obj in sc.objects:
    m=re.match(r'^(Peus drets i encaixos|Muntants|Travessers|Cordes i nusos|Taulons) • (10|11|12)( · [012])?(?:\.(\d+))?$',obj.name)
    if not m:continue
    sh=int(m[4] or '0')
    if sh>1:continue
    level=(int(m[2])-10)*2+sh
    order={'Cordes i nusos':.0,'Taulons':.102+(.108*int(m[3][-1]) if m[3] else 0.),'Muntants':.37,'Travessers':.531,'Peus drets i encaixos':.731}[m[1]]
    when=478.818+(5-level)*.775+order
    if level==0:when+=.41
    retire(obj,when)
    count+=1
print("Timed sections on the apex",count,flush=True)
assert count==42
def remove(o,end):
    retire(o,end)
    for p in o.children_recursive:retire(p,end)
for o in sc.objects:
    if o.name.endswith(('.062','.063')) and o.name.startswith('Ofici • cduckcycle'):remove(o,478.78)
    if o.name=='Galledes i eines.011':retire(o,478.52)
# Rows of workers set the garden from opposite access points. The cycle of
# watering is faster along trench lines than at the centre of each new bed.
grass={}
def sod(m):
    if m.name in grass:return grass[m.name]
    g=m.copy();g.name='Primavera • '+m.name;grass[m.name]=g
    nt=g.node_tree
    out=next(p for p in nt.nodes if p.type=='OUTPUT_MATERIAL')
    out.location.x=1812
    inp=out.inputs['Surface'];s=inp.links[0].from_socket
    nt.links.remove(inp.links[0])
    point=nd(nt,'ShaderNodeNewGeometry',-1280,-841).outputs['Position']
    n=noise(nt,point,.071,-581,-864,3.62,.564,.371)
    thresh=nd(nt,'ShaderNodeMath',-232,-817)
    thresh.operation='SUBTRACT'
    edge(nt,n,thresh.inputs[1])
    for t,w in [(506.13,-.102),(507.21,.307),(510.41,.464),(512.993,.543),(516.562,.709),(517.471,1.111)]:
        thresh.inputs[0].default_value=w
        thresh.inputs[0].keyframe_insert(data_path='default_value',frame=t)
    sharp=nd(nt,'ShaderNodeMath',184,-701)
    sharp.operation='MULTIPLY_ADD';sharp.use_clamp=True
    edge(nt,thresh.outputs[0],sharp.inputs[0])
    sharp.inputs[1].default_value=13.2;sharp.inputs[2].default_value=.5
    trans=nd(nt,'ShaderNodeBsdfTransparent',874,-443)
    mix=nd(nt,'ShaderNodeMixShader',1507,206)
    edge(nt,sharp.outputs[0],mix.inputs[0]);edge(nt,trans.outputs[0],mix.inputs[1]);edge(nt,s,mix.inputs[2]);edge(nt,mix.outputs[0],inp)
    return g
for o in sc.objects:
    if not o.name.startswith('Jardiners • terres i gespa'):continue
    for j,m in enumerate(o.data.materials):o.data.materials[j]=sod(m)
    for c in channels(o):
        if c.data_path not in ['hide_render','hide_viewport']:continue
        pts=c.keyframe_points
        pts[0].co_ui=(505.,1.);pts[1].co_ui=(506.1,0.);c.update()
print('Plant beds',list(grass),flush=True)
# Guard direct sunlight off glass beads and mica during the first unwrapping.
sc.cycles.sample_clamp_direct=5.226
sc.cycles.sample_clamp_indirect=3.271
for n in sc.node_tree.nodes:
    if n.type=='GLARE':
        for p,w in [('Threshold',2.67),('Strength',.461)]:
            if n.inputs.get(p):n.inputs[p].default_value=w
save('RoserU',420)

