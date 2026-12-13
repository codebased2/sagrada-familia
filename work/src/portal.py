"""Hand-built structural vaults and independent courses of carved relief."""
from bell import *
NP='05 • Naixement/02   Portals'
PP='06 • Passió/02   Portal i frontó'
def patch(c,when,origin,rot,key,x,y,z,w,h,depth,res=106,taper=0,bow=0,top=0,delay=0,finish=None,rounding=False):
    # Each patch is an array of spatial points, split across working lifts.
    # Relative setback comes from the matching carving in the photographic register.
    zmap=np.load(BASE/'relief'/(key+'.npy'))
    rows=max(9,round(res*h/w));nx=res
    portico=key in ('hope','hope1','faith','faith1','lower','cor','central','mon','holy','magi','overdoor')
    m=image_mat('Gres • '+key,BASE/'relief'/(key+'.jpg'),.829,sat=.713,value=.463 if portico else .719)
    if not m.get('granulation'):
        nt=m.node_tree;bs=nt.nodes.get('Principled BSDF')
        if portico:
            orig=bs.inputs['Base Color'].links[0].from_socket
            bs.location=(681,327)
            warm=mix(nt,orig,(.752,.545,.358,1.),'MULTIPLY',.872,-143,174)
            aged=mix(nt,warm,(.123,.085,.054,1.),'MIX',.129,98,363)
            edge(nt,aged,bs.inputs['Base Color'])
        b=nd(nt,'ShaderNodeBump',-195,-383)
        b.inputs['Strength'].default_value=.26;b.inputs['Distance'].default_value=.036
        edge(nt,nt.nodes.get('Image Texture').outputs[0],b.inputs['Height'])
        edge(nt,b.outputs[0],bs.inputs['Normal']);m['granulation']=True
    def pt(i,j):
        u=i/nx;v=j/rows
        a=(u-.5)*2;b=(v-.5)*2
        d=zmap[min(zmap.shape[0]-1,round(v*(zmap.shape[0]-1))),min(zmap.shape[1]-1,round(u*(zmap.shape[1]-1)))]
        mask=ease(min(u,v,1-u,1-v)*11)
        edge_distance=max(abs(u-.5),abs(v-.5))*2
        if rounding:edge_distance=sqrt(a*a+b*b)
        weight=max(0,min(1,(1.-edge_distance)*9))
        dx=x+w*.5*a*(1-taper*v)
        dz=z+h*v+top*(1-abs(a)**1.6)*v
        dd=y-depth*(.149+.943*float(d))*weight-bow*(1.-a*a)+.17*depth*(1-weight)
        if portico:
            dd+=.075+.0561*h*v+.137*(1.-mask)
            dd+=.036*sin(a*18+v*15)*sin(v*26+.513*a)
        return (dx,dd,dz)
    prev=None;gg=None
    for j in range(rows):
        frame=when(j/rows) if callable(when) else when+j/rows*delay
        g=c(frame,origin,rot,struck=finish,drop=.077)
        if g is not gg:
            prev=g.verts([pt(i,j) for i in range(nx+1)])
        cur=g.verts([pt(i,j+1) for i in range(nx+1)])
        for i in range(nx):
            u=i/nx;v=j/rows
            if rounding and (u-.5)**2+(v-.5)**2>.25:continue
            g.fc((prev+i,prev+i+1,cur+i+1,cur+i),m,True,[(u,v),((i+1)/nx,v),((i+1)/nx,(j+1)/rows),(u,(j+1)/rows)])
        prev=cur;gg=g
def portframe(code):
    return (((33.5,0,0),pi/2) if code=='N' else ((-35.45,0,0),-pi/2) if code=='P' else ((0,-56.,0),0.))
def inner_front(c,code,modern):
    base,angle=portframe(code)
    m,n,d=CASES[code][4:7]
    k=1
    def g0(z,r=0):return c(lift(code,k,z)+r,base,angle,drop=.174)
    reverse=code=='N' and c.frame>=571
    if reverse:
        from revers import rear
        rear(g0(22.),m,n,d)
    # Piers and solid spandrels. Lancets face the nave behind twin belfries.
    for i in range(15):
        z=.05+i
        g=g0(z)
        for side in [-1,1]:
            if code=='P' and z<9.:
                # The inside wall lies across three successive pour bands.
                from bell import shore
                for idx,(a,b) in enumerate([(3.573,5.213),(5.211,7.54),(7.539,8.746),(8.984,10.132),(10.132,12.532),(12.532,14.72),(14.72,16.869)]):
                    y0=-side*.5*(a+b)
                    first=max(607.477+1.627*z,shore(y0+1.,z))+.411*abs(sin(a*1.565+z))
                    g=c(first,base,angle,drop=.042)
                    g.box((side*.5*(a+b),5.312 if idx<3 else 5.05,z+.477),(b-a-.005,2.213 if idx<3 else 2.407,.985),m)
                    if idx==0:g.cyl(side*4.051,6.421,z-.02,z+1,.679,n,9)
                    if i==3 and idx<5:g.box((side*.5*(a+b),6.416,z+.163),(b-a-.003,1.007,.473),n)
                continue
            g.box((side*6.161,5.312,z+.476),(5.176,2.213,.98),m)
            g.cyl(side*4.051,6.421,z-.02,z+1,.679,n,9)
            if code=='N' and i<6:
                for lo,hi in ((8.983,9.718),(12.998,16.877)):
                    g.box((side*.5*(lo+hi),5.05,z+.474),(hi-lo,2.407,.989),m)
            else:g.box((side*12.925,5.05,z+.474),(7.883,2.407,.989),m)
            if i in ([11] if code=='N' else [3,11]):
                g.box((side*8.376,6.416,z+.163),(9.335,1.007,.473),n)
        if i>7 and not reverse:g0(z).box((0,5.147,z+.514),(7.66,1.863,.983),m)
    g=g0(15.)
    if not reverse:g.box((0,5.058,15.172),(23.048,2.441,.823),n)
    else:
        for sign in (-1.,1.):g.box((sign*8.282,5.058,15.172),(6.484,2.441,.823),n)
    for j in range(0 if reverse else 13):
        x=(j-6)*1.047
        g.arch(x,6.562,14.311,.422,.365,m,.142,.54,8,.22)
        g.cyl(x-.51,6.562,13.803,14.311,.124,n,7,.098)
    if code=='P':
        from traceria import tracery
        tracery(c,base,angle,m,n,d,modern)
    else:
        for side in [-1,1]:
            g=g0(21)
            x=side*2.625
            for j in range(2):
                u=x+(j-.5)*2.27
                g.arch(u,5.825,19.9,1.022,2.173,n,.236,1.57,18,.73)
                for s in [-1,1]:
                    g.cyl(u+s*1.074,5.91,15.4,19.9,.182,n,8)
                for s in [-1,1]:
                    g.arch(u+.476*s,6.102,19.52,.437,.97,n,.092,.72,12,.56)
                g.cyl(u,6.102,15.399,19.592,.111,n,7)
                ringfv(g,u,6.129,20.742,.442,.09,n,16)
                if modern:
                    g.lancet(u,5.383,15.32,2.051,5.763,'Glass',d,.052,.122)
            ellipse_rose(g,x,5.825,23.162,1.727,1.728,7,'Glass',n,.175,modern)
            g.arch(x,5.678,21.52,2.298,3.978,n,.457,1.98,16,.448)
        g=g0(31.3)
        ellipse_rose(g,0,5.8,28.84,3.389,3.389,16,'Glass',n,.229,modern)
        ringfv(g,0,5.668,28.84,3.93,.328,m,32)
        for j in range(16):
            q=j*T/16
            u,v=cos(q),sin(q)
            ringfv(g,u*2.529,5.926,28.84+v*2.529,.411,.103,n,12)
        for j in range(6):
            g=g0(31.97+j*.676)
            g.arch(0,5.555+j*.338,24.36,5.29+.203*j,9.317+.484*j,n,.353,.674,22,.341)
        for i in range(22):
            g=g0(15.653+i*.91)
            for s in [-1,1]:
                g.box((s*7.875,4.497,15.7+i*.918),(4.274,2.856,.931),m)
        for i in range(6):
            g=g0(34.127+i*.48,2.2)
            g.box((0,1.723,34.137+i*.466),(11.878-i*.265,6.817,.473),m)
    # Side links between inner and outer pairs. Crossing ties follow contemporary photos.
    for z in ([36.51,55.775,67.793] if code=='N' else [35.44,59.194,72.784]):
        for side in (-1,1):
            if code=='P':
                g=c(max(lift(code,k,z+2.55) for k in ([0,1] if side<0 else [2,3]))+.953,base,angle,drop=.087)
            else:g=g0(z+3.194,8 if code=='N' else 1)
            xx=11.25*side
            g.box((xx,0,z),(3.484,1.917,.269),m)
            g.box((xx,0,z+2.384),(3.255,1.864,.217),m)
            for u in [-1.32,-.68,0,.68,1.32]:
                for v in [-.833,.833]:
                    g.rod((xx+u,v,z),(xx+u*.88,v,z+2.347),.087,n,7)
                    g.box((xx+u,v,z+.436),(.648,.154,.804),m)
    when=524 if code=='N' else 672 if code=='P' else 1329
    g=c(when,base,angle)
    g.box((0,.132,53.772),(10.221,2.561,.366),n)
    for side in [-1,1]:
        g.arch(0,side*1.107,52.142,4.735,1.538,m,.372,.514,20,.079)
        g.box((0,side*1.112,54.391),(10.201,.31,.97),m)
        for j in range(34):
            g.box(((j-16.5)*.284,side*1.321,54.418),(.107,.132,.694),n)
def cypress(c,res):
    base,ang=portframe('N')
    g=c(522,base,ang)
    r=Random(235)
    # The Tree of Life, the pelican and the white doves.
    green=smalt('31714d');teal=smalt('407b55');white=smalt('fff9e9')
    profile=[(38.171,1.208),(39.7,1.663),(40.723,1.434),(44.621,1.734),(47.71,1.169),(51.71,.913),(55.26,.729),(58.59,.171)]
    for i,(p,q) in enumerate(zip(profile,profile[1:])):
        g=c(516+i,base,ang)
        g.lathe(0,-3.467,[p,q],green,14)
    for j in range(20):
        z=42.512+j*.771
        g=c(518+j*.229,base,ang)
        radius=1.839*(1-(j/23)**1.731)
        for k in range(10):
            a=(k+.47*j)*T/10
            p=polar(0,-3.467,z-.488,radius*.669,a);q=polar(0,-3.467,z+.66,radius*1.166,a)
            g.rod(p,q,.519,green if r.random()<.43 else teal,6,.102)
    for j in range(21):
        g=c(522.08+j*.132,base,ang)
        z=43.225+j*.697+r.uniform(-.21,.21);a=-pi/2+1.582*j
        r0=1.879*(1-(j/25)**1.831)
        c0=points2(33.5,0,ang,polar(0,-3.467,z,r0,a))
        g.frame(c0,a+pi)
        g.sphere((0,-.252,0),(.211,.391,.179),white,9,6)
        g.sphere((0,-.551,.099),(.108,.158,.108),white,7,5)
        for s in [-1,1]:
            g.strip([[(s*x,u*width+yc,v*height+zc) for u,v in loop(7)] for x,width,yc,height,zc in [(.034,.205,0,.089,0),(.333,.289,-.08,.083,.251),(.641,.152,.093,.051,.398),(.844,.009,.155,.009,.566)]],white,smooth=True)
    g=c(526,base,ang)
    g.cyl(0,-3.467,57.74,60.265,.175,smalt('a33328'),7)
    g.rod((-1.22,-3.467,60.18),(1.22,-3.467,60.18),.172,smalt('a33328'),7)
    for s in (-1,1):
        g.rod((0,-3.467,60.932),(s*.952,-3.467,61.684),.224,white,8,.049)
    g.sphere((0,-3.497,60.728),(.259,.225,.648),white,9,7)
def nativity(frame=0,simple=False):
    rng=Random(43192)
    c=Course('La façana de llevant',NP,frame)
    base,ang=portframe('N')
    inner_front(c,'N',frame>=800)
    c.build()
    if 'legacy' not in args:
        from nascut import facana
        facana(c,base,ang,frame,simple)
        return
    def lay(z,side=0,offset=0,drop=.119):
        return c(lift('N',0,z)+offset+.811*sin(.77*z+side),base,ang,drop=drop)
    from rosari import portals,work_access,entrance
    portals(c,base,ang)
    if frame<571:work_access(c,base,ang)
    entrance(c,base,ang)
    c.build()
    # Footings, steps and receding archivolts to the four entrances.
    for j in range(9):
        g=c(569+j*.25,base,ang)
        g.box((0,-8.154+j*.443,.082+j*.172),(37.065-.227*j,5.34,.183),CUT)
    for j,x in enumerate([-11.132,-1.877,1.877,11.132]):
        h=4.753 if j in (0,3) else 6.136
        w=1.732 if j in (0,3) else 1.638
        g=lay(h+.995,j,2.7)
        for k in range(4):
            g.arch(x,-4.66-k*.251,h,w+.193*k,1.518+k*.21,NAT if k%2==0 else CUT,.244,.479,18,.187)
            for s in [-1,1]:
                g.cyl(x+s*(w+.118+.183*k),-4.66-k*.251,.916,h,.176,CUT,9)
        g.box((x,-3.982,h*.536),(w*2+.618,.222,h*1.135),'Recess')
        g.lancet(x,-4.416,.766,2*w+.146,h+.684,'Recess',DARK,.132,.367)
        # Bronze foliage was installed in 2014 and 2015.
        g=c(983+j*4,base,ang)
        for k in (-1,1):
            g.box((x+w*k*.498,-4.621,1.437+(h-1.391)*.5),(w*.982,.148,h-1.391),'Bronze')
        patch(c,983+j*4,base,ang,'door',x,-4.727,h-.974,w*1.896,1.531,.144,35,.189,.063,.508)
    for s in [-1,1]:
        for j,x in enumerate([4.618,7.419,13.966,16.031,17.289]):
            depth=[4.39,6.48,4.672,4.18,3.885][j]
            w=[2.123,.764,1.88,2.602,1.37][j]
            height=[13.,17.131,13.235,19.723,18.24][j]
            for i in range(15):
                z=i/15*height
                g=lay(z+.72,s*1.1+j)
                g.roughblock(s*x,-depth+.795,z+height/30,w,2.744,height/15-.015,.034,rng.choice([CUT,NAT,NAT,REL]),.034)
        # Monolithic palm columns on reptilian plinths.
        x=s*7.29
        g=lay(1.656,s)
        g.sphere((x,-6.163,1.824),(.889,1.032,.481),DARK,14,8,.106)
        g.sphere((x,-7.117,1.765),(.226,.43,.187),EARLY,9,6,.12)
        for u in [-1,1]:
            for v in [-1,1]:
                g.sphere((x+u*.648,-6.163+v*.592,1.743),(.267,.363,.144),DARK,7,5)
        for j in range(13):
            z=2.091+j*.8;g=lay(z+.74,s)
            g.cyl(x,-6.159,z,z+.799,.527,CUT,11,.551)
            for k in range(11):
                p=polar(x,-6.159,z,.52,(k+j*.4)*T/11)
                q=polar(x,-6.159,z+.83,.551,(k+(j+1)*.4)*T/11)
                g.rod(p,q,.074,NAT,5)
        g=lay(13.52,s)
        for k,a in enumerate(circle(16)):
            vine(g,polar(x,-6.159,11.87,.37,a),polar(x,-6.159,13.117+.585*(k%2),1.47,a),.27,REL,a)
        g.cyl(x,-6.159,12.21,14.21,.548,REL,12,1.421)
    # Genealogy at the centre of the paired entrances.
    g=lay(6.33)
    g.cyl(0,-5.741,.142,7.36,.448,CUT,13,.315)
    for j in range(13):
        z=1.267+j*.361
        g.cyl(0,-5.741,z,z+.091,.461-.006*j,REL,10)
    for j in range(4):
        vine(g,(0,-5.741,5.381),polar(0,-5.741,6.741,.73,j*pi/2),.17,NAT,j)
    c.build()
    # Deeply undercut conical canopies, projecting figures and serrated ogees.
    for bay,x in enumerate([-11.115,0.,11.115]):
        central=bay==1
        apex=36.072 if central else 29.676
        bottom=7.419 if central else 5.814
        half=7.262 if central else 5.36
        d0=5.68 if central else 5.01
        k0=1 if central else 0
        def build(z):return lift('N',k0,z)+(6.4 if central else 3.05)+bay*.441
        def width(z):return half*(1.-.691*ease((z-bottom)/(apex-bottom))**.998)
        def thick(z):return d0-.0561*(z-bottom)
        nr=38 if central else 31
        for idx in range(nr):
            z=blend(bottom-.566,apex,idx/nr);zz=blend(bottom-.566,apex,(idx+1)/nr)
            f=idx/nr
            g=c(build(zz),base,ang)
            w=width(z);d=thick(z)
            g.roughblock(x,-d+1.683,(z+zz)*.5,w*1.984,3.36,zz-z-.015,.04,NAT,.035)
            if central:g.box((x,-d+3.58,(z+zz)*.5),(w*1.985,2.027,zz-z+.014),DARK)
            for s in (-1,1):
                u=x+s*w*.952;v=-d-.514-.48*ease(f)
                g.rod((u,v,z-.061),(x+s*width(zz)*.952,-thick(zz)-.514-.48*ease(f),zz+.017),.453 if central else .397,rng.choice([REL,NAT,CUT,NAT]),9)
                g.rod((u,v+.304,z-.026),(x+s*width(zz)*.989,v+.322,zz),.596,REL,8)
                if idx%2==0:
                    g.sphere((u+.096*s,v-.134,z+.107),(.392,.397,.471),CUT,7,5,.283,.125*idx)
                    vine(g,(u,v-.403,z),(u+s*.456,v-.799,z+.681),.194,CUT,idx)
                for j in range(4 if simple else 7):
                    a=rng.uniform(.712,1.064)
                    sc0=rng.uniform(.149,.432)
                    g.sphere((x+s*w*a,v+rng.uniform(-.117,.56),rng.uniform(z,zz)),(sc0,sc0*.896,sc0*rng.uniform(.911,1.835)),rng.choice([NAT,REL,CUT]),6,4,.224)
        parts=[('lower',7.01,13.368,13.011,1.236,.068),('cor',19.894,11.69,8.539,1.319,.27),('mon',30.662,8.613,4.103,.841,.47)] if central else ([('hope1',5.918,6.664,9.351,1.178,.17),('central',12.031,5.016,5.744,1.135,.11),('hope',17.008,7.463,6.399,1.222,.411)] if bay==0 else [('faith1',5.891,7.14,9.125,1.188,.137),('faith',12.956,10.92,7.28,1.023,.338)])
        for key,z,h,w,d,tap in parts:
            patch(c,lambda f: build(z+h*f)+2.5 if key=='faith1' else 515+f*5.212 if key=='faith' else build(z+h*f)+2.3,base,ang,key,x,-thick(z)-.092,z,w,h,d,round(w*(9 if simple else 21)),tap,.296)
        if bay==2:
            # Carved archivolts already frame the opening in the 1910 and 1920 photographs.
            # The final Faith relief, added later, replaces the timber hoarding on the upper part.
            for i in range(19):
                z=12.37+i*.531
                g=c(build(z)+2,base,ang,struck=517+i//5)
                depth=-thick(z)-.409
                r=3.74*(1.-.72*ease(i/19))
                for j in [-1,1]:
                    g.roughblock(x+j*r,depth,z,.619,.812,.568,.049,rng.choice([NAT,CUT,REL]),.043)
                    g.rod((x+j*(r-.103),depth-.186,z-.287),(x+j*(r-.262),depth-.312,z+.358),.188,REL,9,.122)
                    if i%2==0:
                        vine(g,(x+j*r,depth,z),(x+j*(r+.242),depth-.573,z+.872),.17,rng.choice([NAT,EARLY,CUT]),.197)
            for i in range(2):
                g=c(build(21.)+i,base,ang,struck=516+i)
                g.arch(x,-5.31-i*.211,15.3,2.728-i*.167,6.128,REL,.263,.525,20,.534)
            g=c(build(17.)+4,base,ang,struck=517)
            g.lancet(x,-5.216,12.62,5.421,8.822,'Recess',NAT,.148,.458)
            for k in range(7):
                g.rod((x-1.331+.457*k,-5.459,12.61),(x-1.331+.457*k,-5.493,18.294-.641*abs(k-3)),.037,'Wrought',6)
        g=c(build(apex),base,ang)
        for j in range(6):
            z=apex-5.11+j*.813
            r=width(z)
            for s in (-1,1):
                vine(g,(x+s*r*.797,-thick(z)-.507,z-.87),(x+s*r*1.092,-thick(z)-.91,z+.693),.355,REL,j*.44)
        g.lathe(x,-thick(apex)+.228,[(apex-.875,1.573),(apex+1.24,.937),(apex+2.144,.714),(apex+4.55,.173)],NAT,9)
        if not central:
            for j in range(4):
                for k,a in enumerate(circle(6)):
                    p=polar(x,-thick(apex)+.228,apex+j*.827,1.36-j*.15,a)
                    g.rod(p,polar(x,-thick(apex)+.228,p[2]+2.776,.48,a),.331,CUT,6,.082)
        else:
            g=c(578,base,ang)
            patch(c,605,base,ang,'holy',0,-6.822,6.162,4.132,3.953,1.013,89,.16,.212)
            g=lay(14.68,0,8.)
            bishop_star(g,0,-6.959,14.391,1.187,'Brass',CUT,.021,9)
            g.rod((0,-5.761,14.091),(0,-6.954,14.398),.187,CUT,7)
            for j in range(7):
                g.rod((0.,-6.717,14.561),(rng.uniform(-.815,.953),-6.688,16.814+.413*cos(j)),.072,REL,6,.028)
        # Curved wall lips with deep drips over the carved chapel.
        ztop=29.151 if central else 22.047
        for i in range(34):
            u=(i-16.5)/16.5
            xx=x+u*(4.773 if central else 3.491)
            zz=ztop-4.861*abs(u)**1.616
            g=c(build(zz)+5.404,base,ang)
            a=-thick(zz)-.96
            p=(xx,a,zz)
            g.rod((xx,a+.893,zz+1.152),p,.56,CUT,8,.332)
            g.rod(p,(xx+.159*u,a-.389,zz-rng.uniform(.392,1.758)),.352,CUT,8,.034)
        c.build()
    # Lower intertower passages and the pelican above the central anagram.
    cypress(c,1)
    g=c(517,base,ang)
    g.sphere((0,-4.472,40.145),(.596,.739,.926),CUT,11,7,.072)
    for s in (-1,1):
        g.rod((0,-4.127,39.959),(1.646*s,-4.849,41.744),.511,CUT,9,.079)
        for j in range(8):g.rod((s*.867,-4.228,40.355),(s*(1.27+.144*j),-4.79,41.235+.158*j),.14,CUT,6,.022)
    c.build()

