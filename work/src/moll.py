"""Haul the last sling to a projecting stage alongside the bridge at the cut."""
from assembly import *
from envellit import oak
from performance import play,move
from random import Random

def balance(cat,axis,lines,x,y,z,L,H,a,b,az,span,period,lo,hi):
    landing=2.386
    startangle=3.645
    def pos(t,h):return (x+L*cos(t),y+L*sin(t),h)
    p=V(pos(landing,.397));q=V(pos(startangle,.132))
    levels=[(134,3.584),(139,1.101),(141,.914),(143,.914),(146,2.555),(148,3.872),(150,4.013),(153,2.336),(155,1.218),(156,1.156),(157,1.156),(158,1.097),(160,1.592),(164,4.331),(168,3.96),(175,1.456),(178,.989),(184,1.794)]
    theta=[(129,az+span*cos(T*58/period)),(133,3.168),(138,startangle),(144,startangle),(146,3.579),(148,3.23),(150,2.789),(152,2.468),(154,landing),(161,landing),(164,2.467),(167,2.824),(171,3.487),(175,startangle),(189,startangle)]
    times=list(range(69,192))
    def ang(f):return az+span*cos((f-a)/period*T) if f<=129 else prop(f,theta)
    def h(f):return blend(lo,hi,.5-.5*cos(T*((f-a)/period+.14))) if f<=129 else (blend(blend(lo,hi,.5-.5*cos(T*((129-a)/period+.14))),3.584,ease((f-129)/5.)) if f<134 else prop(f,levels))
    anim(axis,'rotation_euler',[(f,ang(f)) for f in times],index=2)
    anim(lines,'scale',[(f,H*.69-h(f)+z) for f in times],index=2)
    g=Geo();g.cyl(0,0,-.081,.09,.101,'Wrought',9,.084)
    g.rod((0,-.081,.039),(0,.081,.039),.083,'Wrought',11)
    g.pipe([(0.,0.,0.),(0,0,-.129),(.027,0,-.171),(.103,0,-.162),(.088,0,-.123)],.017,'Steel',7)
    ob=g.make('Ganxo · descàrrega',cat,a,b,parent=axis)
    anim(ob,'location',[(f,(L,0,h(f)-z)) for f in times])
    # The unloading deck supported down to the excavation floor.
    c=Course('Replà de càrrega',cat,finish=186)
    for i in (-1,1):
        for j in (-1,1):
            g=c(135+(i>0),p,drop=0)
            g.rod((i*1.342,j*.922,-10.661),(i*1.312,j*.889,.081),.127,'Timber',8)
            for k in range(3):
                z0=-9.967+k*3.268
                g.rod((i*1.312,j*.914,z0),(-i*1.314,j*.927,z0+3.298),.089,'Timber',7)
                g.rod((i*1.31,j*.915,z0),(-i*1.31,j*.914,z0),.117,'Timber',7)
            g=c(138,p,drop=0)
            g.rod((i*1.312,j*.934,-3.614),(i*1.324,-j*.914,-.121),.072,'Timber',6)
        g.beam((-2.301,.881*i,-.211),(1.641,.881*i,-.211),.237,.219,'Timber')
    for i in range(9):
        g=c(139+i//3,p,drop=.081)
        g.box((-.632,(i-4)*.259,-.051),(4.663,.251,.104),oak(0))
    c.build()
    g=Geo(q,startangle)
    for j in (-1.,1.):
        g.box((j*.351,0,-.058),(.271,1.391,.121),'Timber')
    g.make('Dos portadors · tall del pati',cat,114,b)
    g=Geo()
    for j in (-1.,1.):
        g.box((j*.349,0,-.719),(.137,1.087,.083),oak(1))
        for s in (-1.,1.):
            g.rod((j*.012,0,-.112),(j*.365,.481*s,-.716),.017,'Rope',8)
    g.roughblock(0,0,-.421,1.174,.856,.496,.016,EARLY,.006)
    # The carrier waits on two sleepers. The empty falls swing in, hook on,
    # hoist clear, slew, then set down on the scaffold at the landing.
    for pickup,s,e,t in [(141,114,186,156)]:
        load=g.make('Safata · maons i pedra',cat,s,e)
        path=[]
        for f in range(s-2,e+1):
            f0=min(t,max(pickup,f))
            path.append((f,pos(ang(f0),h(f0))))
        anim(load,'location',path)
        anim(load,'rotation_euler',[(f,ang(min(t,max(pickup,f)))) for f,xyz in path],index=2)
        if pickup:
            load.shape_key_add(name='Caiguda',from_mix=False)
            cloth=load.shape_key_add(name='Cordes damunt del carretó')
            v=np.array(g.v,'f');alpha=np.clip((v[:,2]+.197)/.061,0.,1.)
            v[:,2]-=.062*alpha;v[:,1]+=.194*alpha
            cloth.data.foreach_set('co',v.ravel())
            anim(cloth,'value',[(114,1.),(138,1.),(140,.397),(141,0.),(155,0),(157,.149),(159,.839),(161,1.)])
    play(cat,(p.x-.963,p.y+.361,p.z+.004),1.098,'cguide',1.698,145,165,147,14,False,'695741',costume=3)
    play(cat,(p.x+.914,p.y+.429,p.z+.004),-1.151,'cduckcycle',1.744,153,176,152,17,True,'514231',costume=2)

def travesses(cat):
    # At the end of the shot the foot lattices of the next derricks are being set.
    from performance import play,move
    rng=Random(3864)
    for j in [-1.,1.]:
        center=(j*7.19,26.45,0.)
        for k in range(5):
            g=Geo()
            col=oak(0,int(k%2))
            g.roughblock(0.,0.,0.,5.33,.646,.341,.023,col,.006)
            for x in [-2.521,2.511]:
                g.box((x,0,.153),(.107,.647,.051),'Wrought')
                for t in (-1.,1.):g.cyl(x,.241*t,.159,.193,.041,'Wrought',10)
            o=g.make('Travesses per a la grua',cat,172+(j+1)+k*2,220)
            f=174+(j+1)+2*k
            p=V((center[0],26.45+(k-2)*.68,1.678))
            anim(o,'location',[(f-2,p+V((-.161*j,.39,.576))),(f-1,p+V((.038*j,.149,.084))),(f,p)])
            anim(o,'rotation_euler',[(f-2,(.13,.21*j,.103*j)),(f-1,(.024,.039*j,-.09*j)),(f,(0.,0.,0.))])
        x0=center[0]-j*3.118
        actor,_=play(cat,(x0,25.149,1.517),j*pi*.488,'cduckcycle',1.64+j*.059,171+(j+1),190,171,8,True,'695e52',costume=1)
        anim(actor,'location',[(171,(x0,25.149,1.517)),(183,(x0,27.698,1.516)),(188,(x0,27.698,1.516))])

