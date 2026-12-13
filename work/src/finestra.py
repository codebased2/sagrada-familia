"""A return to the four arms using the side and bottom elevations visible in
the completed June cross, qa/braços/11.jpg, with the January lift detail
in qa/braços/07.jpg. The ridge is glazed across two planes. The opposing
ventilation triangles and the top spine are separate ceramic elements.
"""
from creu import *
@lru_cache(None)
def linings():
    heat=mat('Creu • pantalla d’ambre','b58c67',.264,.084)
    inner=mat('Creu • cambra','493825',.654,.041)
    gloss=mat('Creu • raspallat','716656',.521,.39)
    foil=mat('Creu • vora estanca','4a4e53',.451,.327)
    return heat,inner,gloss,foil

def vents(g,quad,B,rng):
    # Small perforations are made through the front plate of the ceramic,
    # with a recessed shadow surface and actual visible sidewalls.
    tiles,onyx,mortar,nickel,gasket,glass,haze=enamel()
    a,b,c,d=quad
    if (b-a).cross(d-a).dot(B)<0:a,b,c,d=b,a,d,c
    for tri in [[a,b,c],[a,c,d]]:
        m=sum(tri,ZERO)/3
        fine=[p.lerp(m,.021) for p in tri]
        inside=[p.lerp(m,.364)+.002*B for p in tri]
        back=[p.lerp(m,.406)-.067*B for p in tri]
        col=rng.choice(tiles)
        for j in range(3):
            g.panel([fine[j-1],fine[j],inside[j],inside[j-1]],col)
            g.panel([inside[j-1],inside[j],back[j],back[j-1]],mortar)
        g.panel([p-B*.164 for p in back],gasket)
def facet(g,k,A,B,C,s,pt,rng):
    tiles,onyx,mortar,nickel,gasket,glass,haze=enamel()
    heat,inner,gloss,foil=linings()
    # The square stands on its corner. The two lower faces show a
    # perforated return. Only the side arrises carry transparent glazing.
    side=abs(B.z+s*C.z)<.014
    bottom=B.z<0.
    def sill(t):
        if not side:return 1.
        return 1.-(.019+.539*t**1.147)
    def line(t,u=0.,d=.0):
        return pt(blend(sill(t),1.,u),t,d)
    n=18
    for i in range(n):
        t=i/n;v=(i+1)/n
        normal=B+C*s*.276*(1.-t)
        # Express the slope of the row at the edge of each glazing panel.
        def Q(t,w,d=.0):return pt(w*sill(t),t,d)
        stop=6
        if bottom and not side and i>=12:
            stop=6-min(4,1+(i-12)//2)
            for j in range(stop,6):
                u=j/6;w=(j+1)/6
                vents(g,[Q(t,u),Q(t,w),Q(v,w),Q(v,u)],B,rng)
        r=stop/6.
        quad=[Q(t,.0),Q(t,r),Q(v,r),Q(v,.0)]
        enameled(g,quad,normal,rng,stop,1,phase=i)
        g.panel([Q(t,.0,.164),Q(v,.0,.164),Q(v,r,.164),Q(t,r,.164)],onyx)
        if side:
            g.rod(line(t,.0,.024),line(v,.0,.024),.046,nickel,10)
            g.rod(line(t,.0,-.008),line(v,.0,-.008),.016,foil,8)
            g.rod(line(t,.0,.167),line(v,.0,.167),.074,gloss,10)
            g.rod(line(t,1.,.041),line(v,1.,.041),.047,nickel,8)
            g.rod(line(t,.994,.017),line(v,.994,.017),.022,gasket,9)
            if not i%3:
                p=line(t,.0,-.016)
                g.rod(p,p+.019*B,.017,nickel,7)
        elif not bottom:g.rod(pt(.998,t,.006),pt(.998,v,.006),.027,tiles[1],8)
        if i in (1,6,11,15):
            p=Q(t,.0,.17);q=Q(t,.99,.17)
            g.beam(p,q,.143,.094,nickel)
            g.rod(p,q-.427*B,.041,nickel,8)
        g.beam(Q(t,.029,.219),Q(v,.029,.219),.11,.119,haze)
    if not side:return
    # Bent laminated glass. Each of the two half-windows is divided
    # into three panes. A bronze-toned screen lies beneath the handrail.
    for j,(t,v) in enumerate(zip([.0,.429,.721],[.429,.721,1.])):
        for f in [t,v]:
            g.beam(line(f,.0,.043),line(f,1.,.043),.071,.063,foil)
            g.rod(line(f,.0,.052),line(f,1.,.052),.031,nickel,9)
            g.rod(line(f,.0,.151),line(f,1.,.151),.041,gloss,9)
        pane=glass[(j%3 if bottom else j+1)%4]
        for l in range(4):
            a=blend(t,v,l*.25);b=blend(t,v,(l+1)*.25)
            def P(f,u):return line(f,u,.048+.0131*sin(u*pi)*sin((f-t)/(v-t)*pi))
            for h in range(5):
                q=h/5;r=(h+1)/5
                layer=[P(a,q),P(a,r),P(b,r),P(b,q)]
                if (layer[1]-layer[0]).cross(layer[-1]-layer[0]).dot(B)<.0:layer.reverse()
                g.panel(layer,glass[(j+2)%4] if j==0 and bottom else pane,smooth=True)
                if bottom:
                    m=heat if j and h<4 else inner
                    g.panel([p-.313*B for p in layer],m)
        if bottom and j>=1:
            for f in (.031,.978):
                g.rod(line(t,f,.238),line(v,f,.238),.033,haze,9)
    g.beam(line(.0,.51,.168),line(1.,.54,.168),.057,.038,nickel)

@lru_cache(None)
def wrappers():
    # Protective material from the lift. Millimetre ripples and long
    # creases between the places where the sheet is taped.
    pal=[]
    for i,k in enumerate(['ded9d1','ede8da','c7c5c0']):
        m=mat('Glòria • tela protectora '+str(i),k,.657,.036)
        nt=m.node_tree;bs=nt.nodes['Principled BSDF']
        bs.inputs['Sheen Weight'].default_value=.211
        bs.inputs['Coat Weight'].default_value=.209
        bs.inputs['Coat Roughness'].default_value=.226
        co=nd(nt,'ShaderNodeTexCoord',-988,318).outputs['Object']
        c=noise(nt,co,13.681,-715,411,4.614,.566,.728)
        n=nd(nt,'ShaderNodeBump',-263,273);n.inputs['Distance'].default_value=.00972;n.inputs['Strength'].default_value=.306
        edge(nt,c,n.inputs['Height']);edge(nt,n.outputs[0],bs.inputs['Normal'])
        pal.append(m)
    return pal
def film(g,k):
    A,X,Y,H=AXES[k]
    X,Y=(X+Y)/sqrt(2.),(Y-X)/sqrt(2.)
    ivory,pale,cream=wrappers()
    cord=mat('Glòria • veta de subjecció','a99776',.587,.046)
    scarlet=mat('Glòria • eslinga de reserva','932f2c',.597,.051)
    # Sew the cloth across the arris. Both half-covers turn around the
    # same steel corner and continue just beyond their edge tapes.
    for side in [-1.,1.]:
        def piping(t,u):
            r,l=dimensions(k,t)
            rip=.004*sin(t*33.6+side)+.008*sin(t*6.)
            x=l*sqrt(2.)+.095-.047*abs(u)**1.31+rip
            return A*(HALF+t*H)+side*AXES[k][1]*x+ZZ*(.139*u+.011*sin(14.*t+side))
        for j in range(52):
            a=.003+.995*j/52.;b=.003+.995*(j+1)/52.
            for i in range(8):
                u=i/4.-1.;v=(i+1)/4.-1.
                loop=[piping(a,u),piping(b,u),piping(b,v),piping(a,v)]
                if side>0:loop.reverse()
                g.panel(loop,cream if abs(i-3.5)<1. else ivory,smooth=True)
            g.rod(piping(a,.231),piping(b,.231),.011,pale,6)
    for B,C,s in [(X,Y,-1.),(Y,-X,1.),(-X,-Y,-1.),(-Y,X,1.)]:
        def p(t,u,d=.0):
            r,l=dimensions(k,t)
            u=blend(1.-(.047+.551*t**1.147),1.,u)
            notch=.421*(1.-u)
            lift=.049+.0243*sin(pi*t*1.711+u*2.413)+.0083*sin(u*24.+t*35.3)+.0045*cos(u*19.47-t*17.)
            lift+=.036*max(.0,sin(pi*u))*(.7+.3*sin(7.16*t+u*4.63))
            return A*(HALF+t*H-notch*max(0.,(t-.691)/.309)**1.43)+B*(blend(r,l,u)+lift+d)+C*(l*u*s)
        for j in range(49):
            a=.003+j*.994/49.;b=.003+(j+1)*.994/49.
            for i in range(12):
                u=i/12;v=(i+1)/12
                q=[p(a,u),p(a,v),p(b,v),p(b,u)]
                if (q[1]-q[0]).cross(q[3]-q[0]).dot(B)<0:q.reverse()
                g.panel(q,pale if i in [0,11] else ivory, smooth=True)
            for w in [.015,.987]:g.rod(p(a,w,.0),p(b,w,.0),.018,cream,6)
            g.rod(p(a,.013,.023),p(b,.013,.023),.006,cord,6)
        for u in [.426,.724]:
            for j in range(10):
                g.panel([p(a,b,.006) for a,b in [(u,j/10),(u+.0041,j/10),(u+.0041,(j+1)/10),(u,(j+1)/10)]],cream)
        for t in [.077,.479,.929]:
            for j in range(14):
                u=j/14;v=(j+1)/14
                g.beam(p(t,u,.029),p(t,v,.029),.037,.017,scarlet if t>.7 else cord)

def carrying(hook,lug,obres):
    from elevador import paint
    y,s,rust,iron,blue,cobalt,cement,foil,alert,zinc,rail=paint()
    web=mat('Eslinga • polièster blau','1877a3',.662,.054)
    cord=mat('Eslinga • tirant','d0a36e',.874)
    tie=mat('Creu • cenyidor','584772',.394)
    scarlet=mat('Eslinga • cinta de tensió','a3301f',.554)
    navy=mat('Eslinga • sivella fosca','403f42',.431,.627)
    A,R,U,H=AXES['G']
    XX=(R+U)/sqrt(2.);YY=(U-R)/sqrt(2.)
    # Path of the hook in the moment after the steel plates make contact.
    def links(dz,bow):
        g=Geo(-lug-ZZ*dz)
        top=lug+ZZ*dz
        g.rod(top-ZZ*.29,top-ZZ*.083,.077,iron,11)
        ringfv(g,top.x,top.y,top.z-.158,.151,.038,alert,19,1.114)
        for side in [-1.,1.]:
            for j,p in enumerate([A*(HALF+.263)+R*(.582*side)+U*1.561,A*(HALF+H-.914)+R*(.26*side)+U*2.654]):
                q=p+U*.208
                b=top+A*(.053*(j*2-1))+R*.067*side-U*.241
                g.rod(q-U*.151,q,.036,rail,10)
                # Steel trunnion with a painted washer and castellated pin.
                g.rod(q-.117*R,q+.117*R,.071,scarlet,13)
                for r0 in [-1.,1.]:
                    g.rod(q+R*(.114*r0),q+R*(.126*r0),.054,iron,13)
                    g.rod(q+R*(.124*r0),q+R*(.146*r0),.041,rail,6)
                    tip=q+.14*r0*R
                    g.rod(tip-U*.064,tip+U*.054,.007,rail,6)
                g.rod(q-.086*R,q+.086*R,.089,iron,9)
                for r in (-.067,.067):g.beam(q+R*r,q+U*.184,.044,.041,web)
                m=q+U*.181
                def at(t,offset=0.):
                    return m.lerp(b,t)+R*offset+sin(pi*t)*(R*(side*(.037+bow*(.824+.148*side)))+A*(.42*bow*(j*2-1)+.211*bow*sin(2.7*t)))
                for i in range(24):
                    t=i/24;v=(i+1)/24
                    g.beam(at(t),at(v),.115,.033,web if j==0 else scarlet)
                    for w in [-.038,.038]:g.rod(at(t,w),at(v,w),.009,cord,6)
                    if i in (0,1,22,23):g.beam(at(t),at(v),.126,.042,iron)
                for i in [0,1,4]:
                    u=.111+i*.121
                    g.rod(at(u,-.056),at(u,.061),.077,rail,10)
                # Red helpers lie close to the wrapping, with several short
                # doubled tails below their individual hooks.
                d=.069 if not j else .489
                r,l=dimensions('G',d)
                base=A*(HALF+d*H)+R*side*(l*sqrt(2.)+.145)
                g.box(tuple(base),(.064,.106,.142),navy)
                g.rod(base-.061*A,base+.061*A,.029,rail,8)
                g.rod(base+.018*side*R,base+.018*side*R-U*.147,.019,navy,7)
                for a in range(3):
                    low=base+.033*side*R-U*.118
                    pts=[low-U*(.657+.011*a)*sin(v*.5)+.046*R*sin(v+a*.21)+(.037+.043*bow)*A*sin(v+a*.019) for v in circle(24)]
                    g.pipe(pts+[pts[0]],.008,cord,6)
        for idx,d in enumerate((.069,.489,.926)):
            r,l=dimensions('G',d);q=A*(HALF+d*H)
            rim=[q+((r if i%2==0 else l*sqrt(2.))+.122)*(XX*cos(a)+YY*sin(a)) for i,a in enumerate(circle(8))]
            for a,b in zip(rim,rim[1:]+rim[:1]):
                g.beam(a,b,.044,.027,tie if not idx else scarlet)
                g.rod(a,b,.009,rail,6)
                if a.z>.811:
                    g.beam(a.lerp(b,.076),a.lerp(b,.146),.079,.048,navy)
        return g
    initial=links(.0,.0)
    ob=initial.make('Glòria • ramals en repòs',obres,1232,1250,parent=hook)
    ob.shape_key_add(name='Càrrega',from_mix=False)
    def shape(f,name,g):
        sk=ob.shape_key_add(name=name,from_mix=False)
        assert len(g.v)==len(initial.v)
        sk.data.foreach_set('co',np.array(g.v,'f').ravel())
        anim(sk,'value',[(f-1,.0),(f,1.),(f+1,.0)])
    for i,(hz,bow) in enumerate([(-.029,.242),(-.109,.574),(-.209,.798),(-.256,.924)]):
        shape(1246+i,'Descàrrega %d'%(i+1),links(hz,bow))
    # Glazing protection is removed before the cut to the upper arm.
    g=Geo(-lug);film(g,'G')
    skin=g.make('Glòria • protecció de les vidrieres',obres,1232,1250,parent=hook)
    anim(skin,'location',[(1245,(.0,.0,.0)),(1246,(.0,.0,.029)),(1247,(.0,.0,.109)),(1248,(.0,.0,.209)),(1249,(.0,.0,.256))])

