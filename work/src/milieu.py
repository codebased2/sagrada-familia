"""Masons on the working decks and traces of foot traffic in the compound."""
from assembly import *
from scanned import scan
from furrows import spoil
def dusty(col='Quarry floor'):
    # Erosion and scuffing in one material, without intersecting dirt decals.
    key='Grading • '+col
    if key in D.materials:return D.materials[key]
    m=M(col).copy();m.name=key
    nt=m.node_tree;p=nt.nodes.get('Principled BSDF')
    x=nd(nt,'ShaderNodeTexCoord',-1488,1716).outputs['Object']
    de=scale(nt,x,1/4.85,-956,1681)
    stone=pic(nt,BASE/'surf/dry_ground_rocks_Diffuse.jpg',-711,1755,False,True)
    edge(nt,de,stone.inputs['Vector'])
    d=noise(nt,x,.431,-1308,2157,7,.747,.715)
    u=noise(nt,x,.073,-1146,1419,6,.715,.621)
    q=mix(nt,d,u,'MIX',.489,-692,2116)
    fall=ramp(nt,q,[(.344,'0b0b0b'),(.501,'8b8b8b'),(.636,'fbfbfb')],-372,2002)
    d2=mix(nt,stone.outputs[0],(.493,.408,.329,1.),'MULTIPLY',.459,-261,1509)
    orig=p.inputs['Base Color'].links[0].from_socket
    c=mix(nt,orig,d2,'MIX',fall,286,1594)
    w=ramp(nt,u,[(.231,(.529,.461,.363)),(.537,(1.1,.987,.938)),(.791,(1.325,1.275,1.183))],-97,1152)
    edge(nt,mix(nt,c,w,'MULTIPLY',.775,581,1475),p.inputs['Base Color'])
    return m
def pot(g,x,y,z,r):
    g.lathe(x,y,[(z,r*.876),(z+r*1.1,r),(z+r*1.23,r*.994),(z+r*1.28,r*.968),(z+r*1.263,r*.88),(z+r*.11,r*.807)],'Timber',16)
    for h in [.184,1.061]:g.hoop(x,y,z+h*r,r*(.901+.081*h),r*.048,'Wrought',16,5)
    g.cyl(x,y,z+.721*r,z+.736*r,r*.881,'Mortar',16)
    g.pipe([(x+cos(a*pi/14)*.964*r,y+sin(a*pi/14)*.497*r,z+(sin(a*pi/14)*.851+1.077)*r) for a in range(15)],.008,'Wrought',5)
def handbarrow(g,x,y,z,a):
    g.frame((x,y,z),a)
    g.rod((-.576,-.195,.321),(-.576,.207,.321),.062,'Wrought',8)
    ringfv(g,-.576,0,.321,.276,.047,'Timber',18)
    ringfv(g,-.576,0,.321,.309,.015,'Wrought',18)
    for u,v in loop(8):g.rod((-.576,0,.321),(-.576+.254*u,0,.321+.254*v),.021,'Timber',5)
    for side in (-1,1):
        g.rod((-.687,side*.129,.341),(1.319,side*.321,.62),.052,'Timber',8)
        g.beam((.553,.188*side,.535),(.536,.221*side,0.),.079,.084,'Timber')
        for j in range(3):
            g.box((.08,side*(.291+.025*j),.661+j*.117),(.915+.107*j,.043,.111),'Formwork')
        g.box((side*.469+.081,0,.767),(.088,.592,.343),'Timber')
    g.box((.091,0,.564),(.979,.596,.095),'Formwork')
    for i in range(8):g.sphere((R.uniform(-.268,.427),R.uniform(-.187,.194),.923),(.163,.129,.077),R.choice(DRESSED),6,4,.29)
    g.frame()
def activework(cat):
    rng=Random(68871)
    for j,p in enumerate([(-11.46,17.56),(-6.21,26.643),(-4.671,24.417),(4.141,29.588),(8.73,20.811),(12.814,16.587),(-15.541,31.718),(17.676,25.25)]):
        x,y=p
        if j in [1,2,4]:continue
        off=110+j*3
        g=Geo()
        for i in range(rng.randint(4,10)):
            u,v=rng.uniform(-1.1,1.12),rng.uniform(-.73,.77)
            if i%2:
                g.roughblock(x+u,y+v,-9.817,.381,.526,.34,.049,rng.choice(DRESSED),.033,rng.uniform(-.8,1.))
            else:
                g.roughblock(x+u,y+v,-9.934,rng.uniform(.561,1.351),.217,.122,.007,'Formwork',.004,rng.uniform(-.89,.91))
        chips(g,x,y,-9.976,3.791,3.14,139,.162)
        if j%2==0:handbarrow(g,x+1.066,y-.933,-9.999,rng.random()*T)
        pot(g,x+.954,y+.516,-9.991,.248)
        g.make('Gravity carts and rubble',cat,61,off)
        scan('sand_rocks_small_01',cat,(x,y,-9.998),j*.769,w=rng.uniform(1.67,3.587),f1=70,f2=off)
        if j%2:scan('wooden_bucket_02',cat,(x-.449,y-.825,-9.988),rng.random()*T,h=.416,f1=61,f2=off)
        if j%3==1:scan('wine_barrel_01',cat,(x-1.361,y+.56,-9.991),.439*j,h=1.062,f1=71,f2=off)
    for i in range(5):
        a=.277+i*.567
        g=Geo(aps_xy(15.889,a,.097),a+pi/2)
        st=135+round(abs(i-2.19)*14.22)
        en=189+round(i*.7)
        for t in range(9):
            x=rng.uniform(-1.243,.743)
            g.roughblock(x,1.04+.333*(t%3),.157+.323*(t//3),.886,.319,.307,.031,rng.choice(DRESSED),.011,rng.uniform(-.184,.198))
        for k in range(5):
            g.box((.234,-1.161+k*.22,.051),(3.393,.201,.071),'Formwork',rng.uniform(-.135,.087))
        pot(g,1.381,.187,.001,.293)
        g.make('Walking deck • supply',cat,st,en)
        player(cat,g.local((-.64,.518,.039)),a-pi/2,'stone' if i%2 else 'stoop',SAPPER if i%3 else GREEN,rng.uniform(1.621,1.798),st,en-1,15+i)
        if i%2==0:player(cat,g.local((1.436,.568,.036)),a-pi*.5-.332,'tend',VEST,1.692,st+2,en-3,18+i)
        # Timber posts and a swinging bucket hoist on the completed edge.
        rig=Geo(aps_xy(14.59,a,.078),a+pi/2)
        for x in [-.86,.86]:
            rig.rod((x,.158,.027),(x*.927,.077,3.974),.098,'Timber',8)
            rig.rod((x,1.893,.054),(x*.931,.018,3.361),.086,'Timber',7)
        rig.beam((-1.212,.101,3.817),(1.146,.091,3.854),.163,.179,'Timber')
        rig.rod((-.138,.13,3.629),(.153,.13,3.629),.149,'Wrought',11)
        rig.make('Headframe and block',cat,st,en-2)
        p=rig.local((0,.129,3.62))
        h=Geo()
        h.cyl(0,0,-1,0,.019,'Rope',6)
        line=h.make('Hoist tail',cat,st,en-2)
        line.location=p
        q=Geo()
        pot(q,0,0,0,.247)
        bucket=q.make('Mortar • hoist',cat,st,en-2)
        bucket.location=p
        path=[(f,1.659+1.059*cos(.221*f+i)) for f in range(st-1,en+1,2)]
        anim(line,'scale',path,index=2)
        anim(bucket,'location',[(f,p[2]-h-.459) for f,h in path],index=2)
    for j in [-1,1]:
        g=Geo()
        for i in range(14):
            x=(i%5)*.492+7.029
            g.roughblock(x*j,15.187+.323*(i//5),.438,.447,.296,.323,.021,rng.choice(DRESSED),.009,.079*rng.random())
        handbarrow(g,10.821*j,16.661,.309,pi*.19*j)
        g.make('Paving waiting at the approaches',cat,169,207)
    for i in range(63):
        y=rng.uniform(-56,47);x=rng.choice([-1,1])*rng.uniform(31,54)
        m=rng.choice(['sand_rocks_small_01','stone_01','rock_07','namaqualand_stones_01'])
        scan(m,cat,(x,y,rng.uniform(-.051,-.002)),rng.random()*T,w=rng.uniform(.773,2.474) if i%4 else rng.uniform(.874,2.956),f1=71,f2=269)
    for i in range(55):
        x=rng.uniform(-87,78);y=rng.uniform(54.78,103.448)
        if 55<y<64:continue
        scan(rng.choice(['shrub_01','shrub_02','shrub_03']),cat,(x,y,level(x,y)-.111),rng.random()*T,h=rng.uniform(.858,2.363),f1=71,f2=357)
    for i in range(18):
        x=rng.uniform(-61.356,58.943);y=rng.uniform(-52.5,-33.536)
        scan('shrub_02',cat,(x,y,-.112),rng.random()*T,h=rng.uniform(.933,3.669),f1=71,f2=412)
def roughground(cat):
    rng=Random(8254)
    # Close tiny gaps between compacted lifts and the foot of the revetment.
    for j in range(4):
        g=Geo()
        for t in range(18):
            a=blend(-.11,pi+.11,t/17)
            rr0=22.921;rr1=27.783
            z=-1.103+.33*j
            for i in range(4):
                ang0=a+i*.0481
                g.sector(0,Y0,ang0,ang0+.0485,rr0,rr1,z-.397,z+.081,dusty('Site soil'),2)
        g.make('Tamped earth',cat,134+j*9,187)
    g=Geo()
    n=392
    ang=np.linspace(-.071,pi+.071,n)[None,:]
    rr=np.linspace(0.,1.,21)[:,None]
    r=22.936+rr*(5.553+.492*np.sin(13.*ang)+.291*np.sin(29*ang))
    x=r*np.cos(ang);y=Y0+r*np.sin(ang)
    from furrows import rough_field
    z=.064+.077*rough_field(x,y)+.039*rough_field(x*2.1,y*1.65)-.883*rr**8
    g.verts(np.stack((x,y,z),-1).reshape(-1,3).tolist())
    col=dusty('Site soil')
    for j in range(20):
        for i in range(n-1):
            k=j*n+i;g.fc((k,k+n,k+n+1,k+1),col,True)
    o=g.make('Camí • talús exterior',cat,157,187)
    anim(o,'location',[(157,(0,0,-.415)),(165,(0,0,0))])
    # A packed path through the gate, staying clear of the eastern bridge.
    for j in [-1,1]:
        g=Geo()
        for k in range(20):
            y=-41.782+k*2.267
            x=j*(10.184+.559*sin(y*.194))
            for s in [-1,1]:
                g.rod((x-.596*s,y,.043),(x-.596*s+.156*cos(.194*y),y+2.359,.064),.067,'Loam',5)
        g.make('Cart path • compacted tracks',cat,93,211)

