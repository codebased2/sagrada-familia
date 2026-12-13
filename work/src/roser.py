"""Portal del Roser and Montserrat. Placement from the paired ICGC point clouds
and rectified elevations (Wjh31, Sf gp). The northern lantern and adjoining span
were conceived as a built example. See the Basilica's information booklet 6 p.8."""
from assembly import *
def rosette(g,x,y,z,r,window=True,make=None):
    # Nine small oculi in groups of three, nested inside three pointed arch heads.
    for s,i in ((-1,0),(1,0),(0,1)):
        if make:g=make(i,s)
        u=x+s*r*.926
        v=z+1.494*i*r
        for dx,dz in [(-.343,0),(.343,0),(0,.581)]:
            xx=u+dx*r;zz=v+dz*r
            g.rod((xx,y+.471,zz),(xx,y-.127,zz),r*.307,'Recess',22)
            for a in [-pi/2.,.517,pi-.517]:
                p=(xx+.338*r*cos(a),y-.112,zz+.338*r*sin(a))
                g.rod(p,(p[0],y+.426,p[2]),.054*r,NAT,7)
            vdisc(g,xx,y-.096,zz,r*.288,'Glass' if window else 'Recess',22)
            ringfv(g,xx,y-.117,zz,r*.296,.041*r,REL,23)
            ringfv(g,xx,y-.179,zz,r*.343,.055*r,CUT,25)
            if window:
                for k in (-.115,.115):
                    g.rod((xx+k*r,y-.112,zz-.259*r),(xx+k*r,y-.112,zz+.259*r),.008,'Wrought',5)
        for j in range(2):
            m0=REL if j==0 else CUT
            r0=(.747+.078*j)*r;h=(1.278+.061*j)*r
            g.arch(u,y-.194-.068*j,v+.032*r,r0,h,m0,.07*r,.18*r,28,1.17)
            # Rounded lower arris sweeping around the bottom two lights.
            p=[(u+cos(a)*r0,y-.19-.051*j,v+.032*r+sin(a)*(.502+.079*j)*r) for a in np.linspace(pi,2*pi,17)]
            g.pipe(p,r*.068,m0,7)
    if make:g=make(0,-1)
    g.rod((x-r*1.726,y-.198,z-.446*r),(x,y-.219,z-.347*r),.065,EARLY,7)
    g.rod((x+r*1.726,y-.198,z-.446*r),(x,y-.219,z-.347*r),.063,EARLY,7)

def lanterna(c,base,rot,side,t):
    x=side*18.973
    y=-3.357
    rng=Random(926+side)
    # Carved splayed curb, a fluted drum, then light between the eight posts.
    for k in range(7):
        g=c(t+1.246*k,base,rot,drop=.091)
        z=9.659+k*.558
        r=1.596-.041*k
        g.cyl(x,y,z,z+.561,r,rng.choice([REL,EARLY,NAT,NAT]),8,r-.033,pi/8.)
        for a in circle(8,pi/8):
            g.rod(polar(x,y,z,r+.014,a),polar(x,y,z+.564,r-.024,a),.118,CUT,7,.099)
    for j in range(8):
        g=c(t+8+.173*j,base,rot,drop=.066)
        a=T*j/8.+pi/8
        x1=x+cos(a)*1.057;y1=y+sin(a)*1.057
        g.lathe(x1,y1,[(13.397,.338),(13.613,.304),(13.732,.215),(13.899,.202),(14.036,.263),(14.158,.158)],EARLY,8)
        g.cyl(x1,y1,14.153,16.951,.135,NAT,10,.123,smooth=True)
        for a0 in circle(4,a):
            g.cyl(x1+.07*cos(a0),y1+.07*sin(a0),14.191,16.986,.068,CUT,7,.056)
        g.lathe(x1,y1,[(16.811,.143),(16.883,.199),(16.933,.174),(17.12,.293),(17.33,.374),(17.51,.471)],REL,8)
        for a0 in circle(8,a):
            g.rod(polar(x1,y1,16.918,.145,a0),polar(x1,y1,17.24,.346,a0),.049,CUT,6,.079)
    g=c(t+10,base,rot,drop=.072)
    g.lathe(x,y,[(17.346,1.274),(17.523,1.511),(17.632,1.483),(17.631,1.312),(17.816,1.194)],NAT,8,pi/8)
    for k in range(10):
        z=17.778+.381*k;r=1.268-k*.111
        g=c(t+11.242+k*.359,base,rot,drop=.046)
        for i in range(16):
            a=i*pi/8.+pi/8
            g.strip([[polar(x,y,z+i1*.378,r+q-.107*i1,a+j*pi/8.-.004*j) for i1,q in ((0,-.121),(1,-.121),(1,0),(0,0))] for j in (0,1)],rng.choice([EARLY,REL,DARK,NAT,EARLY]),True,True)
        for a in circle(8,pi/8):
            g.rod(polar(x,y,z,r+.012,a),polar(x,y,z+.387,r-.096,a),.074,REL,7)
    g=c(t+15.1,base,rot)
    g.lathe(x,y,[(21.492,.274),(21.728,.143),(21.83,.194),(21.966,.077),(22.612,.071)],CUT,11)
    for a in circle(4):
        g.rod((x,y,22.355),polar(x,y,22.36,.236,a),.059,CUT,7)
def portals(c,base,rot):
    rng=Random(7193)
    for side in [1,-1]:
        # Northern and southern vestibules are slightly staggered, as are their masonry.
        t=286 if side>0 else 297
        d=6.157 if side>0 else 5.824
        x0=17.972 if side>0 else 18.346
        for k in range(5):
            xx=side*(x0+4.516*k)
            if k==0:
                # Only the exposed seam of this bay can be seen at the outer return pier.
                w=4.525
            else:w=4.528
            mc=[EARLY,NAT,REL,EARLY,*DRESSED[:4]]
            a=t+k*4.143
            if k>=2:a=730+12*k+10*(side<0)
            if k==1 and side<0:a+=4.714
            h0=6.803 if k else 6.685
            rlight=1.011 if k else .876
            front=-d-.079
            # Set back the rubble core. The dressed stones return into each reveal
            # throughout the lift. There is never a filled-in hole at sill level.
            for i in range(29):
                z=i*.331
                g=c(a+.61*i,base,rot,drop=.061)
                if i%4==0:g.box((xx,-d+4.612,z+.631),(w,6.744,1.346),NAT)
                openbay=bool(k and 6<=i<=15)
                if openbay:gap=1.667
                elif i>=18 and z<h0+rlight*2.84:
                    gap=rlight*(1.739 if z<=h0+.407*rlight else max(.241,1.749-(z-h0-.407*rlight)*1.038/rlight))
                    if z>h0+rlight*1.475:gap=rlight*max(.223,.769-(z-h0-rlight*1.614)*.482/rlight)
                    if i==18:gap*=.917
                else:gap=0.
                spans=[(-w/2,-gap),(gap,w/2)] if gap else [(-w/2,w/2)]
                for u0,u1 in spans:
                    count=max(1,round((u1-u0)/rng.uniform(.833,1.381)))
                    u=xx+u0
                    g.box((xx+.5*(u0+u1),-d+.952,z+.166),(u1-u0,1.016,.334),rng.choice(mc))
                    for j in range(count):
                        nx=(xx+u1 if j==count-1 else xx+u0+(u1-u0)*(j+1)/count+rng.uniform(-.11,.102))
                        g.roughblock((nx+u)*.5,-d+.221+rng.uniform(-.017,.022),z+.164,nx-u-.006,.472,.324,.011,rng.choice(mc),.008)
                        u=nx
                    if gap:
                        sign=1. if u0>0 else -1.
                        g.box((xx+sign*(gap+.089),-d+.301,z+.163),(.198,.718,.323),rng.choice(mc))
                if gap:
                    g.box((xx,-d+1.127,z+.163),(2*gap+.132,.106,.343),'Recess')
                if i==5 and k:g.box((xx,-d+.288,z+.271),(3.565,1.261,.246),NAT)
                if i==15 and k:
                    for j in range(11):
                        u=(j-5)*.33
                        g.roughblock(xx+u,-d+.413,5.181,.324,1.182,.371,.011,rng.choice(mc),.004)
                if k and openbay:
                    for sn in (-1.,1.):
                        g.roughblock(xx+sn*1.852,front+.087,z+.164,.398,.49,.324,.029,rng.choice(mc),.007)
                        g.cyl(xx+sn*1.658,front+.027,z,z+.327,.079,CUT,9)
                        g.cyl(xx+sn*1.597,front+.106,z,z+.327,.064,NAT,8)
            # Two removable shoring frames, strips of sawn centering and cross-pieces.
            for i in [0,1]:
                if not k and not i:continue
                h=[5.006,5.957][i]
                z=[2.007,5.296 if k else 3.12][i]
                g=c(a+4.371+i*6.471,base,rot,struck=round(a+12.317+6.431*i),drop=0)
                for u in (-1.392,-.406,.427,1.327):
                    g.box((xx+u,-d+.097,(z+h)/2),(.117,.213,h-z),'Timber')
                g.beam((xx-1.486,-d-.078,z+.186),(xx+1.451,-d-.078,h-.093),.112,.144,'Formwork')
                g.beam((xx+1.489,-d-.067,z+.183),(xx-1.472,-d-.067,h-.097),.112,.146,'Timber')
                for yy in [-.049,.191,.415]:g.box((xx,-d+yy,h-.055),(3.373,.237,.11),'Formwork')
            # Each gable rises in little corbelled straight steps to the saddle.
            room=3.46 if k==1 else 3.015
            for i in range(10):
                z=9.494+.283*i
                g=c(a+18.99+i*.352,base,rot,drop=.071)
                l=w*(1.-.0946*i)
                g.box((xx,-d+3.781,z+.121),(l,6.947,.304),REL)
                slurry(g,xx,-d+.138,z+.134,l,.281,.296,None,.007,1.024)
            g=c(a+17.933,base,rot,drop=.118)
            front=-d-.079
            rosette(g,xx,front,h0,rlight,k>0,lambda i,s:c(a+(17.015 if i else 13.991+.827*(s+1)),base,rot,drop=.093))
            # Dressed spandrels lock the three window heads into the adjoining courses.
            for n0 in range(15):
                z=5.965+n0*.242
                rise=(z-h0)/rlight
                g0=c(a+11.738+n0*.528,base,rot,drop=.069)
                for sgn in [-1.,1.]:
                    delta=1.667 if rise<.345 else 1.772-(rise-.345)*1.054 if rise<1.28 else .831-max(0.,rise-1.631)*.688
                    edge=xx+sgn*max(delta*rlight,.148)
                    w0=abs(xx-edge)
                    if w0<1.925:
                        g0.roughblock(xx+sgn*(w0+.5*(1.93-w0)),front+.22,z+.127,1.93-w0,.487,.237,.006,rng.choice(mc),.005)
            g0=c(a+14.951,base,rot)
            for sgn in [-1.,1.]:
                g0.rod((xx+sgn*.098,front-.157,h0-.034),(xx+sgn*.146,front-.128,5.926),.112,CUT,8)
                g0.rod((xx+sgn*1.742*rlight,front-.147,h0+.077),(xx+sgn*1.633*rlight,front+.081,h0-.576),.131,REL,8)
                g0.rod((xx+sgn*.522*rlight,front-.15,h0-.304),(xx+sgn*.419*rlight,front-.068,5.978),.119,NAT,9)
            # The lower moulding comes first. The three trefoils follow as separate stones.
            g=c(a+11.046,base,rot,drop=.092)
            for j in range(3):
                g.beam((xx-w*.49,front-.009,5.687+j*.094),(xx,front-.066,5.947+j*.094),.154+j*.038,.086,CUT)
                g.beam((xx+w*.49,front-.008,5.687+j*.094),(xx,front-.067,5.947+j*.094),.154+j*.038,.086,CUT)
            if k:
                for i in range(33):
                    u=(i/32-.5)*w*.932
                    g.box((xx+u,front-.138,5.821-.101*abs(u)),(.067,.148,.112),REL)
                # Initially shuttered. Recess both the vertical boards and the later fixed glass.
                for z in [2.066,5.178]:
                    g=c(a+(4.104 if z<3. else 9.93),base,rot,drop=.046)
                    g.box((xx,front+.036,z),(w*.759,.403,.211),NAT)
                    g.box((xx,front+.078,z+.096),(w*.824,.582,.078),REL)
                if k==1:
                    from envellit import oak
                    stain=[oak(2,-1),oak(2,-1),'Timber','5a422c','57452e','635039']
                    for j in range(22):
                        gr=c(a+11.372+2.211*(j//11)+j%11*.063,base,rot,struck=596,drop=.027)
                        u=xx+(j-10.5)*.149
                        gr.box((u,front+.367+rng.uniform(-.009,.017),3.571),(.143,.087,2.946+rng.uniform(-.04,.01)),rng.choice(stain))
                        for z1 in (2.381,3.629,4.809):
                            gr.rod((u,front+.286,z1),(u,front+.359,z1),.016,'Wrought',7)
                    for sg in [-1.,1.]:
                        gr=c(a+12.074+(sg+1),base,rot,struck=596,drop=.003)
                        for z1 in (2.381,3.629,4.809):
                            gr.box((xx+sg*.821,front+.314,z1),(1.608,.049,.106),'Wrought' if z1>3.9 else '55402e')
                        gr.beam((xx+sg*1.538,front+.429,2.327),(xx+sg*.043,front+.436,4.792),.133,.129,'Formwork')
                        gr.box((xx+sg*.069,front+.295,3.564),(.122,.104,2.978),'59402b')
                        gr.rod((xx+sg*.148,front+.316,3.298),(xx+sg*.148,front+.183,3.298),.042,'Wrought',9)
                        gr.hoop(xx+sg*.148,front+.164,3.298,.086,.014,'Wrought',16,6)
                g=c(max(596,a+21.131),base,rot)
                g.box((xx,front+.522,3.545),(w*.738,.155,2.892),'Glass')
                for j in range(5):
                    g.box((xx+(j-2)*.81,front+.412,3.596),(.062,.09,2.896),'Wrought')
                for j in [0,1]:g.box((xx,front+.403,3.118+j*.928),(3.266,.083,.053),'Wrought')
            for s in [-1,1]:
                g=c(a+20.723+.878*s,base,rot,drop=.158)
                top=(xx,-d+3.24,12.347);edge0=(xx+s*w*.515,-d+3.24,9.371)
                g.beam(edge0,top,6.913,.277,NAT)
                for j in range(15):
                    g.beam((edge0[0],front+.24+.451*j,9.448),(xx,front+.24+.451*j,12.439),.452,.15,rng.choice([REL,EARLY,REL]))
                g.rod((xx+s*w*.502,front-.068,9.497),(xx,front-.062,12.513),.129,REL,9)
                g.rod((xx+s*w*.496,front-.096,9.383),(xx,front-.091,12.379),.071,CUT,8)
            g=c(a+22.307,base,rot,drop=.081)
            g.prism([(xx-.243,front,10.784),(xx+.243,front,10.784),(xx,front,11.143)],(0,-.026,0),'Recess')
            g.lathe(xx,front+.11,[(12.411,.256),(12.633,.171),(12.806,.164),(12.919,.298),(13.074,.301),(13.178,.169),(13.762,.124)],EARLY,9)
            for j in range(6):
                g.rod(polar(xx,front+.11,12.806,.106,j*pi/3.),polar(xx,front+.11,13.017,.33,j*pi/3.),.044,REL,6)
        lanterna(c,base,rot,side,t+12.245)

