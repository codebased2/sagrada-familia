"""El xiprer de la Caritat.
The glazed branches grow out of individually formed scales. The tilted ladders,
the monogram, pelican family, crown, Tau and X are individually modelled.
Measured from Wjh31, Sf_gp, at a common depth; interpreted where foreshortened."""
from portal import *
from functools import lru_cache
@lru_cache(None)
def ceramic(col,rough=.316,name='Foc'):
    tag=name+' • '+col
    if D.materials.get(tag):return D.materials[tag]
    m=mat(tag,col,rough)
    nt=m.node_tree;bs=nt.nodes.get('Principled BSDF')
    bs.inputs['Coat Weight'].default_value=.216
    bs.inputs['Coat Roughness'].default_value=.152
    coord=nd(nt,'ShaderNodeTexCoord',-1527,4).outputs['Object']
    stain=noise(nt,coord,3.286,-1174,473,6,.786,.328)
    colors=ramp(nt,stain,[(.17,'544631'),(.364,'967a49'),(.541,'dad1b0'),(.726,'fff8ee')],-774,377)
    edge(nt,mix(nt,srgb(col),colors,'MULTIPLY',.452,-383,382),bs.inputs[0])
    n=noise(nt,coord,40.38,-966,-201,4,.639,.447)
    b=nd(nt,'ShaderNodeBump',-256,-247)
    b.inputs['Strength'].default_value=.214;b.inputs['Distance'].default_value=.0013
    edge(nt,n,b.inputs['Height']);edge(nt,b.outputs[0],bs.inputs['Normal'])
    return m
def cubic(a,b,c,d,t):
    return (1.-t)**3*V(a)+3*t*(1.-t)**2*V(b)+3*t*t*(1.-t)*V(c)+t**3*V(d)
def scroll(g,P,knots,mat,sizes=None,steps=13):
    p=[];r=[]
    for j in range(0,len(knots)-1,3):
        nodes=[P(*k) for k in knots[j:j+4]]
        for k in range(steps):
            t=k/steps
            p.append(cubic(*nodes,t))
            if sizes:r.append(blend(sizes[j//3],sizes[j//3+1],t))
    p.append(P(*knots[-1]))
    g.pipe(p,r+[sizes[-1]] if sizes else .081,mat,11)
def monogram(c,base,ang):
    g=c(387.13,base,ang,drop=.102)
    # The traced reference crop is 372 x 547 px. Serifs on the two arms curl towards the corners.
    col=ceramic('735a46',.577,'Metal·lització')
    tone=ceramic('8f7962',.531,'Llautó')
    accent=smalt('9c6036',.034)
    def P(x,z,d=0):return ((x-186.)/124.,-7.822+.136*((x-165.)/124.)**2+d,40.731-z/124.)
    for s in (-1,1):
        a,b=(-1,1) if s==-1 else (1,-1)
        for sign in (-1,1):
            # The shell-shaped volutes and radiating teeth at ends of the horizontal limb.
            def Q(x,z,d=0):return P(169+s*(x-169),307+sign*(z-307),d)
            curves=[(254,371),(284,360),(300,402),(268,425),(227,453),(196,418),(209,398),(224,376),(245,402),(229,412)]
            scroll(g,Q,curves,tone,[.078,.093,.065,.043])
            for j in range(17):
                t=j/16.*pi*1.52-.714
                r=.279+.064*sin(t-.44)
                p=V(Q(246,398,.041))
                a0=V((s*cos(t),.0,-sign*sin(t)))
                g.rod(p+a0*(r-.064),p+(r+.141)*a0,.041,tone,8,.052)
                g.rod(p+(r+.031)*a0,p+(r+.136)*a0+V((0,.289,0)),.042,REL,8,.058)
    def body(uv,depth,m):
        pts=[P(x,h,t) for x,h,t in uv]
        g.prism(pts,(0,depth,0),m)
        g.pipe(pts,.021,REL,7,True)
    for s in (-1,1):
        # Broad arms disappearing behind the three initials.
        angles=[]
        for j in range(15):
            t=j/14
            w=.083+.259*t**2
            x=(169.-186.)/124.+s*1.081*t
            angles.append([(x,-7.669+.24*cos(q)*(.443+.612*t),38.219+w*sin(q)) for q in circle(12)])
        g.strip(angles,tone,smooth=True)
    def post(z,r,s):
        loops=[]
        for a,b in zip(z,r):
            adj=.211 if s>0 else .141
            loops.append([(-.142+b*cos(q),-7.664+adj*sin(q),a+.113*cos(q*2.)*b)for q in circle(20)])
        g.strip(loops,tone,smooth=True)
    post([36.538,36.674,36.87,37.399,37.638],[.307,.412,.283,.131,.117],-1)
    post([38.71,38.991,39.235,39.471,39.578],[.116,.146,.241,.42,.371],1)
    for s in (-1,1):
        # A scalloped, red and gold mosaic aureole.
        fan=[]
        for i in range(31):
            f=i/30
            a=f*2.008
            co,si=s*cos(a),sin(a)
            r=.691+.137*(1.-abs((i%6)-3)/3)
            edge0=[(-.148+co*d,-7.769+.527*(d-.386)+offset,39.882+si*d*1.821) for d,offset in [(.345,.198),(.357,-.064),(r-.009,-.082),(r+.026,-.042),(r,.259)]]
            fan.append(edge0)
        g.strip(fan,accent)
        g.pipe([s0[2] for s0 in fan],.026,smalt('b79852',.021),7)
    def F(x,z):return P(x,z,-.163)
    # Hand drawn J, H and S with the cross-shaped terminals of the carving.
    scroll(g,F,[(98,237),(116,247),(140,380),(106,374),(79,374),(94,343),(73,351)],col,[.096,.042,.032])
    scroll(g,F,[(150,255),(157,302),(160,331),(148,376)],col,[.07,.076])
    scroll(g,F,[(188,255),(193,307),(191,334),(195,379)],col,[.07,.064])
    scroll(g,F,[(151,331),(151,301),(191,303),(191,333)],col,[.064,.064])
    scroll(g,F,[(233,311),(252,314),(250,264),(226,278),(199,294),(216,319),(237,324),(263,334),(247,379),(220,371),(197,364),(213,323),(223,343)],col,[.053,.073,.08,.061,.031])
    for x,y in [(116,250),(149,269),(190,261),(219,273)]:
        g.rod(F(x,y),F(x+(-7 if x<170 else 7),y-24),.083,col,10,.023)
    for j in (-1,1):
        for z0 in (37.472,38.972):
            g.rod((-.138+j*.637,-7.701,z0),(-.138+j*.784,-6.369,z0-.063),.207,REL,8,.27)
def pelican(c,base,ang):
    g=c(516.82,base,ang)
    u=-.045;d=-7.372
    # The white glazed family above the crown. Wide downward primary feathers.
    ivo=ceramic('f8faf7',.197);low=ceramic('d9d9cd',.241)
    g.sphere((u,d,42.387),(.293,.359,.456),ivo,20,16,.021)
    g.sphere((u,d+.06,42.031),(.219,.332,.196),low,13,9)
    g.pipe([(u,d-.153,42.456),(u-.037,d-.084,42.657),(u-.044,d-.129,42.938),(u-.029,d-.219,43.062)],[.177,.114,.066,.065],ivo,13)
    g.sphere((u-.034,d-.228,43.066),(.077,.098,.072),ivo,13,8)
    g.rod((u-.027,d-.269,43.028),(u+.003,d-.397,42.661),.068,ivo,14,.018)
    g.sphere((u+.004,d-.398,42.621),(.034,.029,.061),ivo,9,6)
    for s in (-1,1):
        g.sphere((u-.035+s*.057,d-.274,43.086),(.007,.006,.008),OCC,8,5)
        levels=[]
        for a1,w,yy,h,t in [(0.,.239,.112,42.317,.087),(.173,.313,.087,42.343,.122),(.29,.246,.027,42.36,.077),(.363,.285,-.029,42.307,.081),(.407,.382,-.071,42.224,.082),(.49,.312,-.104,42.147,.069),(.551,.129,-.156,41.917,.036),(.566,.025,-.179,41.805,.021)]:
            levels.append([(u+s*(a1+.042*k),d+yy+t*l,h+k*w)for l,k in loop(12)])
        g.strip(levels,ivo,smooth=True)
        # Two feeding chicks on either side of the parent.
        a=u+s*.166
        g.sphere((a,d-.335,42.034),(.125,.121,.214),ivo,16,10)
        g.pipe([(a,d-.37,42.037),(a-.063*s,d-.341,42.198),(a+.031*s,d-.279,42.301)],[.111,.081,.056],ivo,11)
        g.sphere((a+.022*s,d-.282,42.303),(.059,.067,.054),low,10,7)
        g.rod((a+.014*s,d-.299,42.341),(a-.116*s,d-.385,42.595),.045,ivo,9,.004)
        g.rod((a+.024*s,d-.283,42.344),(a-.073*s,d-.377,42.603),.036,ivo,9,.004)
    g.lathe(u,d+.001,[(41.334,.367),(41.446,.37),(41.768,.466),(41.839,.414)],low,24)
    for a in circle(15):
        g.rod(polar(u,d,41.41,.334,a),polar(u,d,41.861,.522,a),.137,ivo,8,.06)
        g.sphere(polar(u,d,41.874,.519,a),(.047,.049,.047),ivo,8,6)
    red=smalt('bd3e27',.018);gold=smalt('cc9430',.016)
    g.sphere((u,d-.487,41.556),(.146,.142,.21),gold,20,12)
    g.sphere((u,d-.553,41.566),(.124,.099,.192),red,18,10)
    for k in range(10):
        a=k*T/10
        g.sphere((u+.126*cos(a),d-.57,41.561+.189*sin(a)),.017,gold,8,6)
    g.lathe(u,d+.446,[(41.092,.797),(41.241,.759),(41.363,.664)],REL,12)

def dove(g,origin,az,size,style=0,head=0.0):
    ca,sa=cos(az),sin(az)
    def pt(x,y,h):
        return (origin[0]+size*(x*ca-y*sa),origin[1]+size*(sa*x+y*ca),origin[2]+size*h)
    glaze=ceramic('f5faf6',.21);pearl=ceramic('e2e5dd',.23)
    g.strip([[pt(r*u,y,z+h*v) for u,v in loop(14)]for y,z,r,h in [(.425,-.071,.043,.042),(.31,-.036,.086,.099),(.178,.003,.151,.149),(.04,.043,.162,.167),(-.093,.091,.123,.169),(-.151,.178,.092,.105),(-.201,.206,.033,.045)]],glaze,smooth=True)
    # Breasts, rounded cranium, tapered bill and a shallow relief for the eye.
    cx=.061*sin(head);cy=-.194;tz=.223+style*.018
    g.sphere(pt(cx,cy,tz),(.091*size,.094*size,.094*size),glaze,14,11)
    g.rod(pt(cx,cy-.055,tz+.009),pt(1.53*cx,cy-.176,tz-.045),.037*size,pearl,11,.004)
    for s in (-1,1):
        g.sphere(pt(cx+s*.069,cy-.056,tz+.026),.0087*size,ceramic('9d9487'),8,6)
        if style in (1,2):
            # Swept wings, with primary feathers at different lengths.
            pts=[]
            for i in range(10):
                t=i/9
                h=.114+t*(.608 if style==2 else .326)-(.319 if style==1 else .126)*t*t
                x=s*(.065+.514*t)
                z=.061*(1.-t**1.253)+.008
                y=.059+.128*t-.289*sin(pi*t)*.158
                w=.158*(1.-t**2.046)+.011
                pts.append([pt(x,y+w*a,h+z*b)for a,b in loop(9)])
            g.strip(pts,glaze,smooth=True)
            for i in range(9):
                r=i/8
                x=.282+.344*r
                z=.082+.203*r-.199*r*r if style==1 else .215+.373*r
                g.pipe([pt(s*.084,.124,.071),pt(s*x*.766,.241-.156*r,z+.103),pt(s*x,.36-.139*r,z-.044*r)],[.047*size,.075*size,.009*size],glaze,8)
        else:
            segs=[]
            for t,x,w,h in [(-.117,.086,.032,.051),(.007,.117,.054,.106),(.144,.132,.064,.121),(.297,.108,.042,.102),(.476,.052,.021,.033),(.542,.046,.008,.014)]:
                segs.append([pt(s*(x+w*b),t,h*a+.087-.321*t) for a,b in loop(10)])
            g.strip(segs,glaze,smooth=True)
        g.rod(pt(.051*s,.044,.017),pt(.076*s,-.015,-.151),.018*size,pearl,8)
    # Splayed tail feathers fold down into the foliage.
    for k in range(7):
        t=k/3-1.
        g.rod(pt(.063*t,.113,-.003),pt(.159*t,.552-.071*t*t,-.226-.057*t*t),.049*size,pearl if k%2 else glaze,8,.022)
def basework(c,base,ang):
    rng=Random(77390)
    g=c(515.81,base,ang)
    clay=smalt('a25d37',.042)
    g.lathe(0,-4.354,[(40.581,1.795),(41.287,1.447),(42.733,1.28),(44.332,.915),(46.155,.614),(47.84,.504),(48.896,.831)],REL,18)
    for i in range(5):
        g=c(517.19+.29*i,base,ang)
        z=41.648+i*1.243
        g.cyl(-.077,-5.768,z,z+1.246,.259,clay if i in (1,2,3) else REL,14,.266)
        for s in [-1,1]:
            g.cyl(s*.242-.065,-5.718,z,z+1.245,.166,NAT,11,.156)
    for s in (-1,1):
        # The ladders converge on the narrow waist of the crown.
        def ladder(t,d,h):
            return (s*(1.272-.313*t+d)-.04,-5.563-.69*(1.-t)-d*.61+h,42.524+t*5.631-.071*d)
        for i in range(14):
            t=i/14
            g=c(515.78+t*2.697,base,ang)
            for k in (-1,1):
                d=k*.224
                g.beam(ladder(t,d,.0),ladder(t+.0734,d,.0),.153,.233,EARLY)
            g.beam(ladder(t,.264,-.074),ladder(t,-.264,-.074),.147,.167,REL if i%3 else CUT)
            # Supporting stone behind the ladders, with a tall opening in between.
            g.rod(ladder(t,.194,.298),ladder(t+.083,.194,.298),.232,NAT,10)
            g.rod(ladder(t,.218,.267),ladder(t,.346,1.856),.219,REL,9)
            if i>=10:g.rod(ladder(t,-.163,.075),(-.052+s*.183,-5.812,47.797),.148,EARLY,8,.233)
    # Flanking relief figures. Model the drapery as deeply folded continuous profiles.
    for s in (-1,1):
        g=c(516.07+.391*s,base,ang)
        x=1.593*s-.11
        tiers=[]
        for z,w,d,y,dt in [(40.069,.24,.34,-6.172,.13),(40.201,.46,.455,-6.135,.13),(40.37,.413,.516,-6.048,.12),(40.494,.49,.493,-6.,.11),(40.754,.382,.431,-5.897,.08),(41.296,.423,.49,-5.876,.08),(41.608,.282,.409,-5.858,.058),(41.858,.402,.405,-5.867,.066),(42.104,.431,.334,-5.986,.063),(42.296,.287,.224,-6.089,.038),(42.337,.153,.18,-6.177,.041)]:
            tiers.append([(x+s*(w+rng.uniform(-.026,.038))*cos(a)+s*dt*.57*sin(4*a+1.51*z),y+d*sin(a)+dt*(cos(7*a+1.171*z)+.389*cos(11*a-.44*z)),z+.128*sin(a)+.054*sin(5*a))for a in circle(32)])
        g.strip(tiers,REL,smooth=True)
        neck=x-.152*s
        g.sphere((neck,-6.25,42.39),(.237,.252,.269),REL,15,10,.083)
        for j in range(17):
            a=T*j/17
            g.sphere((neck+.216*cos(a),-6.24+.201*sin(a),42.511+.1*sin(a)),(.063,.071,.093),REL,9,6,.336)
        g.sphere((neck-.048*s,-6.396,42.327),(.156,.138,.197),NAT,10,8,.061)
        g.rod((neck-.067*s,-6.508,42.354),(neck-.083*s,-6.557,42.315),.031,REL,6,.029)
        for side in (-1,1):
            P=(x+.263*side,-6.171,42.036)
            Q=(x+.401*side,-6.359,41.56)
            K=(x-.483*s+side*.143,-6.645,41.779+side*.216)
            g.pipe([P,Q,vec(Q,K,.629),K],[.156,.174,.113,.084],REL,10)
            g.sphere(K,(.064,.086,.116),NAT,10,7,.088)
            g.rod((x+s*.18,-5.676,41.61),(x+side*.34,-4.66,43.119),.316,REL,10,.038)
def tree(c,base,ang):
    monogram(c,base,ang)
    basework(c,base,ang)
    pelican(c,base,ang)
    rng=Random(284)
    hues=[ceramic(u,r) for u,r in [('245844',.261),('427256',.27),('2d7253',.312),('527c5e',.243),('3e6952',.26),('7f7249',.348),('306046',.32),('317451',.273),('4e8762',.316)]]
    shadow=[ceramic(h,.429) for h in ['504937','695643','475442','5a5b44','4b5544','755e39']]
    dark=ceramic('423a31',.54)
    ox,oy=-.088,-4.277
    profile=[(46.883,.455),(47.632,1.081),(48.114,1.34),(48.922,1.952),(49.454,1.983),(50.79,1.831),(51.481,1.686),(52.531,1.521),(54.929,1.251),(56.644,1.095),(58.055,.843),(59.436,.598),(60.261,.448),(60.523,.194)]
    def P(a,z,r=0):
        radius=prop(z,profile)
        f=clamp(radius/.796)
        radius+=r+f*(.077*cos(13*a-.149*z)+.049*sin(6.*a+.116*z)+.039*sin(4.381*z+8*a-.362))
        return V((ox+radius*cos(a),oy+radius*sin(a),z))
    def batch(z):
        return c(518.5+clamp((z-47.2)/13.1)*4.34,base,ang,drop=.128)
    # Sod-green spires, several nested whorls separating the lower lobes.
    for j in range(54):
        z=46.862+j*.253
        g=batch(z+.156)
        layers=[]
        for i in range(5):
            layers.append([P(a,z+i*.064)for a in circle(112)])
        g.strip(layers,rng.choice(shadow),smooth=True)
    # Individual green and ochre tesserae are set in pairs on the axis of a leaf.
    # Their orientation follows the sloping substrate. No world-aligned texture.
    for j in range(19):
        theta=T*j/19.+.008*sin(3.1*j)
        def shoot(h,u=.0,v=.0):
            rad=max(.443,prop(h,profile))
            return P(theta+.057*sin(.68*h+j)+u/rad,h,v)
        hi=rng.uniform(59.317,60.36)
        if j%3==1:hi=58.87
        start=rng.uniform(47.132,47.977)
        q1=shoot(start)
        for k in range(31):
            z=blend(start,hi,k/31.)
            step=(hi-start)/31.
            g=batch(z+.11)
            q2=shoot(z+step,0,.014)
            g.rod(q1,q2,.056,rng.choice(shadow),7,.051)
            q1=q2
            for side in [-1,1]:
                width=prop(z,profile)*.185*rng.uniform(.791,1.205)
                h=step*rng.uniform(1.08,1.429)
                dz=rng.uniform(.0,.127)
                def branch(t,h0=0.,r=0.):return shoot(z+dz+t*h+h0,side*width*(t**.829),.058+r+.019*sin(pi*t))
                g.pipe([branch(.0),branch(.361),branch(.699),branch(1.)],[.044,.041,.031,.013],rng.choice(shadow),6)
                for n in range(7):
                    t=.106+.115*n
                    p=branch(t);off=1 if n%2 else -1
                    q=shoot(z+dz+t*h+.163+rng.uniform(-.014,.021),side*(width*t**.829+.08*off),rng.uniform(.127,.196))
                    w=V((-sin(theta),cos(theta),-.139*side))*rng.uniform(.021,.049)
                    r=V((cos(theta),sin(theta),0))*.023
                    v=vec(p,q,.413)
                    g.strip([[p-.136*w,p-.216*r,p+.136*w,p+.209*r],[v-w,v-r,v+w,v+r],[q-w*.076,q-r*.049,q+w*.076,q+r*.054]],rng.choice(hues))
    # Doves in the registered front view. Additional white forms on the far side.
    obs=[(49.197,-.076,1),(49.961,-.814,0),(49.624,1.89,1),(50.953,1.39,2),(51.332,1.893,0),(52.052,-1.371,0),(52.864,1.491,0),(53.667,-.204,0),(54.262,-1.555,0),(54.167,.958,2),(54.252,1.493,0),(55.041,-.113,1),(56.114,.922,2),(56.682,-1.001,0),(57.323,-.778,0),(58.517,-.761,2),(58.245,.886,2),(60.201,.271,1)]
    for j,(z,u,mode) in enumerate(obs+[(49.826,-.54,1),(53.717,.53,2),(57.316,.12,0)]):
        g=batch(z+.43)
        theta=-pi*.5+asin(clamp(u/prop(z,profile),-.982,.982))
        if j>=len(obs):theta=-theta
        p=P(theta,z,.101)
        az=theta+pi*.5+rng.uniform(-.481,.431)
        g.rod(P(theta,z-.24,-.128),p,.119,dark,9,.079)
        dove(g,p,az,rng.uniform(.826,1.11),mode,rng.uniform(-1.131,1.497))
    # Tau, inclined gilded St Andrew's cross, white dove with outstretched wings.
    g=c(523.43,base,ang,drop=.168)
    red=smalt('9f2830',.026);gold=smalt('c6974f',.018)
    g.strip([[(ox+u*w,oy+v*.216,z)for u,v in [(1,-1),(1,1),(-1,1),(-1,-1)]]for z,w in [(59.829,.329),(60.229,.382),(60.686,.261),(61.184,.31),(61.381,.347)]],red)
    for s in (-1,1):
        g.strip([[(ox+s*t,oy+v*.261,61.364+u*w)for u,v in [(1,-1),(1,1),(-1,1),(-1,-1)]]for t,w in [(.0,.286),(.493,.33),(.861,.573),(.892,.567)]],red)
    g=c(523.98,base,ang,drop=.084)
    for s in (-1,1):
        for side in (-1,1):
            g.beam((ox+s*.401,oy+.274*side,60.988),(ox-s*.378,oy+.274*side,61.759),.267,.151,gold)
            for i in range(10):
                dx=(i-4.5)*.077
                for j in range(4):
                    g.sphere((ox+s*dx+j*.048-.076,oy+.349*side,61.354-dx+s*(j*.052-.082)),.027,smalt('e3cd91',.021),6,4)
    g=c(524.143,base,ang,drop=.113)
    g.cyl(ox,oy,61.522,62.144,.173,ceramic('edefe6'),11,.086)
    dove(g,(ox,oy,62.217),.061,1.091,1,.48)

