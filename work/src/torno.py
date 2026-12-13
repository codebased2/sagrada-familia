"""Rigging the high staging of the apse. Stiff masts turn about shoes,
and the stays pay out between two tracked points. Local +X is outreach."""
from assembly import *
def fixed_line(cat,tag,root,anchors,start,end,r=.027,col='Rope'):
    g=Geo();g.cyl(0,0,0,1,r,col,7)
    rope=g.make(tag,cat,start,end,parent=root)
    rope.rotation_mode='QUATERNION'
    u=[];v=[];s=[];prev=None
    for f,a,b in anchors:
        delta=V(b)-V(a)
        q=delta.to_track_quat('Z','Y')
        if prev and prev.dot(q)<0:q.negate()
        u.append((f,tuple(a)));v.append((f,q.copy()));s.append((f,max(.013,delta.length)))
        prev=q.copy()
    anim(rope,'location',u);anim(rope,'rotation_quaternion',v);anim(rope,'scale',s,index=2)
    return rope
def contrapes(cat,pt,theta,start,end,height,out,low,high,op=1):
    from performance import play
    H=height;L=out
    foot=empty('Sabata del pal',cat,pt)
    foot.rotation_euler.z=theta
    g=Geo()
    for i in (-1,1):
        g.box((0,i*.873,.088),(3.71,.298,.176),'Timber')
        g.box((i*.748,.017,.249),(.43,3.643,.175),'Formwork')
        g.box((0,.298*i,.512),(.808,.103,.65),'Wrought')
        for u in (-1,1):
            g.cyl(.76*u,i*.873,.312,.47,.054,'Wrought',6)
    g.rod((0,-.469,.374),(0,.469,.374),.104,'Wrought',10)
    g.make('Travesses i galtes',cat,start-7,end+5,parent=foot)
    # The new mast arrives on a staging, secured by a timber foot and a hauling stay.
    g=Geo()
    g.cyl(0,0,0,H,.213,'Timber',14,.161)
    for z,r in [(0.,.242),(1.426,.224),(H*.32,.214),(H*.64,.219),(H-.24,.203)]:
        g.cyl(0,0,z,z+.184,r,'Wrought',12,r+.007)
        for i in range(3):g.hoop(0,0,z+.205+i*.026,r*.975,.021,'Rope',13,5)
    g.cyl(0,0,H-.187,H+.423,.102,'Wrought',9)
    g.rod((0,-.234,H),(0,.234,H),.138,'Wrought',10)
    pole=g.make('Pal del torn',cat,start-6,end+5,parent=foot)
    pivot=V((0,0,.374));pole.location=pivot
    def incline(f):
        return -.996*(1-ease((f-start+6)/4.))-.931*ease((f-end+.12)/4.083)
    anim(pole,'rotation_euler',[(ff,incline(ff))for ff in range(start-6,end+5)],index=1)
    # Stays initially pull the mast up out of the near horizontal.
    for k,t in enumerate([.68,-.74,pi]):
        dst=polar(0,0,.045,2.513 if k<2 else 2.038,t)
        lines=[]
        for f in range(start-6,end+6):
            upper=Quaternion((0,1,0),incline(f))@V((0,0,H-.154))+pivot
            lines.append((f,dst,upper))
        fixed_line(cat,'Obenc del pal',foot,lines,start-6+(k==2)*4,end+5-(k==2)*4,.028)
        g=Geo();g.box(dst,(.611,.821,.433),DARK,t)
        g.hoop(dst[0],dst[1],dst[2]+.213,.167,.034,'Wrought',8,5)
        g.make('Contrapès • obenc',cat,start-7,end+5,parent=foot)
    for s in (-1,1):
        g=Geo()
        for u in (-1,1):
            g.beam((1.34*s,1.08*u,.213),(0.,0.,3.73),.166,.191,'Timber')
            g.rod((1.34*s,1.08*u,.22),(0,s*.292,.35),.074,'Timber',7)
        g.make('Tornapunta',cat,start-3+(s==1),end+1+(s==-1),parent=foot)
    drum=empty('Pivot del braç',cat);drum.parent=foot
    # Pick at the perimeter, hoist to clear the wall, then slew. Lower only above the work deck.
    anchor=V((0.,0.,1.27))
    length=hypot(L,H*.751-anchor.z)
    base=atan2(L,H*.751-anchor.z)
    frames=range(start-3,end+4)
    def pose(f):
        dt=f-start
        cyc=(dt%17)/17.0
        c=min(ease((cyc-.291)/.226),1-ease((cyc-.649)/.24))
        if dt<0:c=0.
        sweep=op*(.038+1.229*c)
        lift=ease((f-start+3)/3.)*(1.-ease((f-end+1)/4.))
        tilt=blend(1.537,base,lift)
        if f>=end-2 or f<start:sweep=op*.038
        return sweep,tilt
    g=Geo()
    for s in (-1,1):
        g.beam((0,s*.22,0),(0,s*.115,length),.191,.149,'Timber')
        for i in range(7):
            zz=i*length/7
            g.beam((-.033,s*(.201-.0131*i),zz),(.023,-s*(.188-.0131*i),zz+length/7),.085,.067,'Timber')
    for j in range(8):
        z=j*length/7
        g.rod((0,-.277,z),(0,.267,z),.066,'Wrought',7)
    g.rod((0,-.152,length),(0,.152,length),.201,'Wrought',15)
    boom=g.make('Ploma doble',cat,start-3,end+4,parent=drum);boom.location=anchor
    anim(drum,'rotation_euler',[(f,pose(f)[0])for f in frames],index=2)
    anim(boom,'rotation_euler',[(f,pose(f)[1])for f in frames],index=1)
    crown=[];fall=[];travel=[];rotation=[]
    for f in frames:
        sweep,beta=pose(f)
        A=V((length*sin(beta),0,length*cos(beta)))+anchor
        B=pivot+Quaternion((0,0,1),-sweep)@(Quaternion((0,1,0),incline(f))@V((0.,0.,H)))
        crown.append((f,A,B))
        cyc=(max(0,f-start)%17)/17
        z=blend(low,high,min(ease((cyc-.025)/.286),1-ease((cyc-.876)/.124)))
        z-=1.872*min(ease((cyc-.516)/.095),1-ease((cyc-.616)/.075))
        z=min(A.z-.716,z)
        # Before the jib is struck the hook is reeled back to its sheave.
        z=blend(z,A.z-1.097,ease((f-(end-5))/3.6))
        x=A.x-.09*cos(cyc*T*1.5)
        y=.273*op*sin(cyc*T*2+.827)
        v=V((x,y,z))
        fall.append((f,A,v));travel.append((f,v));rotation.append((f,.36*sin(f*.749)))
    for i in (-1,1):
        fixed_line(cat,'Estai de ploma',drum,[(f,a+V((0,i*.103,0)),b+V((0,i*.195,0))) for f,a,b in crown],start-3,end+4,.032)
    fixed_line(cat,'Amant • tir',drum,fall,start,end,.027)
    g=Geo()
    g.sphere((0,0,.023),(.14,.109,.198),'Wrought',10,6)
    for s in (-1,1):
        g.rod((0,0,-.086),(s*.386,-.346,-.845),.024,'Rope',6)
        g.rod((0,0,-.086),(s*.386,.346,-.845),.024,'Rope',6)
    for j in range(4):g.box((0,(j-1.5)*.176,-.814),(1.037,.172,.082),'Formwork')
    basket=g.make('Pastera de pedra',cat,start,end,parent=drum)
    anim(basket,'location',travel);anim(basket,'rotation_euler',rotation,index=2)
    for f0 in range(start,end-5,17):
        g=Geo()
        g.roughblock(0,0,-.515,.904,.598,.502,.031,'Rough • 1',.008)
        g.make('Carretada',cat,f0,min(f0+11,end-3),parent=basket)
    g=Geo()
    for side in (-1,1):
        g.rod((-.718,.891*side,.793),(.818,.891*side,.793),.067,'Wrought',7)
        g.rod((0,side*.278,1.739),(0,side*.489,1.739),.212,'Timber',11)
        g.cyl(.97,side*.891,.292,1.33,.061,'Timber',6)
    g.rod((0,-.419,.961),(0,.419,.961),.235,'Timber',14)
    g.rod((0,.26,.945),(0,.207,H-.093),.021,'Rope',6)
    g.make('Molinets',cat,start-2,end+2,parent=foot)
    play(cat,(0.,-.979,.372),pi,'ccrank',1.69,start-1,end+1,start,9.,True,'523c2d',parent=foot,costume=3)

