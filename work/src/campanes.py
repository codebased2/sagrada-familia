"""The two pairs of belfries on the Nativity front.
Revolve on the ICGC sections and fit the transition to the calibrated Sf_gp drum studies.
+1 local interval is 1/12 turn. The 2 middle towers carry an additional twelve masonry beds.
Pole positions, register and stone courses are estimates between measured sections."""
from assembly import *
from bell import CASES,bellsize,bellpoint,lift,campana_ring,smalt
from functools import lru_cache
LET=json.loads((BASE/'type/sanctus.json').read_text())
@lru_cache(None)
def gres():
    from envellit import lime_rind
    colors=['aa9278','b49f88','9d8978','a69886','a78c73','b8a391','a38a74','b9a080','b8a78e','968474','bcaf9b','c0ab8c','8a7864','a4836d','908074','ad9f91']
    mats=[]
    for j,col in enumerate(colors):
        m=lime_rind('Aparell • %02d'%j,col,.957,.767+.071*j)
        nt=m.node_tree;p=nt.nodes.get('Principled BSDF')
        old=p.inputs['Base Color'].links[0].from_socket
        co=nd(nt,'ShaderNodeTexCoord',-2114,1634).outputs['Object']
        grime=nd(nt,'ShaderNodeVectorMath',-1861,1634);grime.operation='MULTIPLY'
        grime.inputs[1].default_value=(1.563,1.881,.318);edge(nt,co,grime.inputs[0])
        dirt=noise(nt,grime.outputs[0],.613,-1288,1685,5.9,.743,.356)
        r=ramp(nt,dirt,[(.218,'462d24'),(.327,'726250'),(.428,'8e7b70'),(.571,'ab998a'),(.64,'b3a090'),(.771,'ebd6c4')],-847,1663)
        t=nd(nt,'ShaderNodeValue',-818,1913)
        anim(t.outputs[0],'default_value',[(1,.0),(365,.061),(416,.108),(510,.232),(668,.492),(831,.731),(1012,.671),(1440,.676)])
        edge(nt,mix(nt,old,r,'MULTIPLY',t.outputs[0],718,1501),p.inputs['Base Color'])
        mats.append(m)
    return mats
def turns(i):
    i=(i+6)%12-6
    return i if abs(i)<=3 else (6-i if i>=0 else -6-i)
class Tower:
    def __init__(self,c,k,quick):
        self.c=c;self.k=k;self.quick=quick
        _,self.ang,slots,*_=CASES['N']
        name,x,y,self.H=slots[k];self.base=x,y,0.
        self.tall=k in (1,2)
        self.step=pi/6;self.rng=Random(17871+k*13)
        self.sign=1 if k<2 else -1
        self.turn0=-pi/2+[ -.048,-.023,.022,.032][k]
        self.bed=.4123
        self.sill=(40.654 if self.tall else 35.705)
        self.zstart=self.sill-31*self.bed
        self.top=self.H-24.5
        self.stones=gres()
    def when(self,z,j=0,drop=.096,t=0):
        f=lift('N',self.k,z)+.422*cos(7.137*j+.392*z)+t
        return self.c(f,self.base,self.ang,drop=drop)
    def P(self,u,z,r=0):
        return bellpoint('N',self.k,self.turn0+u*self.step,z,r)
    def level(self,j):
        return self.sill+self.bed*2*turns(j)*self.sign
    def sound(self,j):return self.level(j)+self.bed*33
    def mat(self):
        return self.stones[self.rng.choice([1,0,1,2,3,4,4,5,6,7,7,8,9,10,11,13,14,15,1,4,5,12,1,7,3,2,1,1,1,4,3,4,6,7,1,9,14])]
    def ashlar(self,g,u,v,z,t,r=0.,depth=.884,n=3,curve=0.,c=0.,w=0.,m=None):
        # Curved bedding with a backing and narrower worn arrises.
        rng=self.rng;P=self.P
        a,b=u+.0021,v-.0021
        r+=rng.uniform(-.012,.015)
        m=m or self.mat()
        def height(x,y):
            if not curve:return r
            # Near-semicircular dressed engaged column on a deep squared jamb.
            return r-curve*(1.-sqrt(max(0.,1.-((x-c)*.963/w)**2)))
        spans=[]
        for i in range(n+1):
            x=blend(a,b,i/n)
            rb=height(x,z)
            if i in (0,n):rb-=.009
            spans.append([P(x,z,-depth),P(x,t,-depth),P(x,t-.0018,rb-.019),P(x,t-.014,rb),P(x,z+.014,rb-.002),P(x,z+.002,rb-.016)])
        g.strip(spans,m)
        # Avoid see-through seams between the stones, mortar is recessed a few cm.
        g.strip([[P(x,z-.003,height(x,z)-.027),P(x,t+.003,height(x,z)-.027)] for x in (u,blend(u,v,.5),v)],'Mortar',False,False)
    def masonry(self,g,u,v,z,t,shift=.5,r=0,n=3,curve=0):
        w=(v-u)*.5;c=u+w
        if .311<shift<.717 and v-u>.32:
            mid=blend(u,v,shift)
            self.ashlar(g,u,mid,z,t,r,.89,max(2,n//2),curve,c,w)
            self.ashlar(g,mid,v,z,t,r,.89,max(2,n//2),curve,c,w)
        else:self.ashlar(g,u,v,z,t,r,.897,n,curve,c,w)
    def arch(self,j,z,half,h,depth=.914,face=.012,trim=.096):
        # Independent radial voussoirs of a rounded aperture with a recessed ring.
        # The upper side of the arch meets the straight bed of the next course.
        g=self.when(z+h+.077,j,.072)
        for sign in (1,-1):
            for i in range(5):
                q0=i/5*pi*.5+.004;q1=(i+1)/5*pi*.5-.004
                sec=[]
                for q in (q0,(q0+q1)*.5,q1):
                    dx=half*cos(q)*sign
                    zz=z+h*sin(q)
                    sec.append([self.P(j+dx,zz,r) for r in (-depth,face-.032)]+[self.P(j+dx*.944,zz+.028,face+.001),self.P(j+dx*.925,zz+.062,face+.011),self.P(j+dx,zz+trim,face+.009),self.P(j+dx,zz+trim,-depth)])
                g.strip(sec,self.mat())
            # Ashlars above the intrados. Split at quarters with irregular lipped joints.
            for i in range(3):
                sec=[]
                for n in range(5):
                    u=(i+n/4)/3
                    dx=half*sign*u
                    ht=h*sqrt(max(0,1.-u*u))
                    zz=z+ht+trim
                    end=z+h+trim+.129
                    sec.append([self.P(j+dx,zz-.009,-.903),self.P(j+dx,end,-.903),self.P(j+dx,end-.009,face-.019),self.P(j+dx,end-.022,face),self.P(j+dx,zz+.008,face)])
                g.strip(sec,self.mat())
        return z+h+trim+.129
    def scupper(self,j,z,w=.267,wide=False):
        g=self.when(z+.241,j,.137)
        # Inclined drip on a fluted conical corbel.
        for k in range(3):
            sections=[]
            for s in range(9):
                u=s/4.-1.
                a=j+u*w*.919
                t=z+.152*k-.163
                R=.207-.084*abs(u)-k*.064
                ht=(.96-.712*abs(u))*.41 if k==0 else .156
                sections.append([self.P(a,t-ht,-.088),self.P(a,t+.014,-.164),self.P(a,t+.003,R),self.P(a,t-.044,R+.006),self.P(a,t-ht,R-.084-.067*abs(u))])
            g.strip(sections,DARK if k==0 else REL)
    def low(self):
        for j in range(-6,6):
            p=self.level(j);n=round((p-self.zstart)/self.bed)
            # A pair of small lances winds below the window line.
            twin=abs(j)%6!=0
            for row in range(n):
                z=self.zstart+self.bed*row
                t=z+self.bed
                g=self.when(t,j)
                if twin and n-10<=row<n-5:
                    self.ashlar(g,j-.27,j-.212,z,t)
                    self.ashlar(g,j+.212,j+.27,z,t)
                    if row==n-10:
                        g=self.when(p-5*self.bed,j)
                        g.rod(self.P(j,z,-.062),self.P(j,p-5*self.bed,-.062),.077,CUT,12)
                        g.rod(self.P(j,z,-.062),self.P(j,z+.156,-.062),.113,EARLY,12,.094)
                        for u in (-.102,.102):
                            self.arch(j+u,p-5*self.bed-.217,.113,.206,.786,.013,.066)
                    continue
                shift=self.rng.uniform(.41,.59) if row%3 else .0
                self.masonry(g,j-.27,j+.27,z,t,shift,.0,4)
            self.scupper(j,p,.269)
    def jambs(self):
        # Solid vertical strips independent of the inclined abat-sons. The outer face rounds at the tall openings.
        for j in range(-6,6):
            sill=(self.level(j)+self.level(j+1))*.5
            top=self.top
            z0=self.zstart;h=self.bed
            n=ceil((top-z0)/h)
            for i in range(n):
                z=z0+i*h;t=min(z+h,top)
                if t-z<.001:continue
                g=self.when(t,j+.5)
                roundness=ease((z-sill+.32)/1.157)*ease((sill+9.751-z)/1.313)
                shift=self.rng.uniform(.359,.641) if i%4==0 else .0
                curve=.337*roundness
                # Cut jamb blocks taper with the measured section.
                self.masonry(g,j+.27,j+.73,z,t,shift,.005+.029*roundness,4 if self.quick else 7,curve)
                if i%5==1:
                    a=j+.37+.24*self.rng.random()
                    g.rod(self.P(a,z+.29,-.034),self.P(a,z+.29,.008),.024,OCC,5)
            for side in (0,1):
                z=sill+(.456 if side==0 else 8.853)
                g=self.when(z+.132,j,.071)
                for i in range(3):
                    self.ashlar(g,j+.257-i*.005,j+.743+i*.005,z+i*.082,z+i*.082+.089,.03+.034*(i==1),.35,8,.236,j+.5,.246,REL if i==2 else EARLY)

    def word(self,g,center,z,short=False):
        # Fit the Romanesque strokes to the rubble cone. Separate outward mosaic faces and carved edges.
        p=self.P
        col=smalt('77624c' if not short else '6e5f4d',.028)
        if not col.get('weathered'):
            col['weathered']=True
            b=col.node_tree.nodes.get('Principled BSDF')
            b.inputs['Coat Weight'].default_value=.143
            b.inputs['Coat Roughness'].default_value=.337
        a0=self.rng.uniform(-.008,.008)
        glyph=LET['coords']
        cx=1./(self.step*sum(bellsize('N',self.k,z))*.5)
        def turn(q,r):
            u,v=q
            return p(center+cx*u,z+v+.006*cos(3.*u),r+.009*sin(1.571*u+a0))
        t=g.verts([turn(q,.174) for q in glyph])
        b=g.verts([turn(q,-.027) for q in glyph])
        for face in LET['faces']:
            i,j,k=face
            g.fc((i+t,j+t,k+t),col)
            g.fc((k+b,j+b,i+b),DARK)
        for profile in LET['wires']:
            for n,i in enumerate(profile):
                j=profile[n-1]
                g.fc((j+b,i+b,i+t,j+t),DARK)
            if not self.quick:g.pipe([turn(glyph[i],.168) for i in profile],.0087,REL,4,True)
        x=center-.957*self.sign
        w=.23
        for i in range(12):
            a=i*T/12;d=a-T/12
            r0=w if i%2==0 else w*.538;r1=w if i%2 else w*.538
            q=p(x+r0*cx*cos(a),z+r0*sin(a),.127)
            t=p(x+r1*cx*cos(d),z+r1*sin(d),.127)
            g.panel([p(x,z,.246),t,q],col if i%2 else DARK)
            g.panel([p(x,z,-.055),q,t],DARK)
    def gallery(self):
        for j in range(-6,6):
            z=self.level(j)
            peak=self.arch(j,z+9.244,.27,.564,.956,-.008,.084)
            # A landing visible through the slit, its balustrade set inside the acoustic chamber.
            if not self.quick or -3<=j<=3:
                g=self.when(z+4.91,j)
                for i in range(4):
                    g.rod(self.P(j+(i-1.5)*.118,z+4.011,-.776),self.P(j+(i-1.5)*.118,z+4.841,-.687),.016,'Wrought',6)
                g.rod(self.P(j-.392,z+4.823,-.687),self.P(j+.393,z+4.823,-.686),.023,'Wrought',7)
                self.ashlar(g,j-.31,j+.31,z+3.743,z+4.019,-.671,1.27,5,m=REL)
            z1=self.sound(j)
            n=round((z1-peak)/self.bed)
            for i in range(n):
                z2=blend(peak,z1,i/n);z3=blend(peak,z1,(i+1)/n)
                self.masonry(self.when(z3,j),j-.27,j+.27,z2,z3,self.rng.uniform(.419,.572) if i%3 else 0.,.003,4)
            # Text traces the helical stair. Reduced register on the inner side of the pair.
            at=(j-.28*self.sign)
            if abs(j)%6!=3:
                self.word(self.when(z+11.737,j,.045,1.364),at,z+11.246,abs(j)>3)
            self.scupper(j,z1,.271)
    def blade(self,j,z,i):
        # The underside is hollowed out in a shallow arch. Each damper falls towards the outside,
        # returns into the masonry and has two small fillets at the leading edge.
        g=self.when(z+.282,j,.116)
        rum=self.rng.uniform(.009,.041)
        r=bellsize('N',self.k,z)[0]
        fac=min(1.,.288*r+.121)
        sections=[]
        for n in range(8):
            a=n/7.;u=a*2.-1
            c=j+.283*u
            d=.057*u*u
            y=-.018+rum+.019*u*u
            zz=z+.162+fac*d
            section=[(-.012,.183),(-.019,.053),(-.061,.0),(-.184,-.004),(-.205,.073),(-.887,.398),(-.934,.654),(-.184,.313),(-.086,.288),(-.074,.218),(-.041,.181)]
            sections.append([self.P(c,zz+h*fac,y+off*fac) for off,h in section])
        g.strip(sections,self.rng.choice([OCC,DARK,DARK,REL,REL,OCC]))
        if not self.quick:
            g.strip([[s[0],s[10],s[9],s[8]] for s in sections],REL)
            if i%5==0:g.rod(self.P(j-.324,z+.399,-.716),self.P(j+.324,z+.399,-.716),.032,'Wrought',6)
    def upper(self):
        for j in range(-6,6):
            st=self.sound(j)
            # Register measured along the slots of Barnabas on the corrected elevation.
            h=self.top-st;n=round(h/1.437)
            for i in range(n):
                z=st+h*i/n;self.blade(j,z,i)
        # Lower and upper stair drums and a tapering central shaft
        for t in range(ceil((self.top-self.zstart)/1.213)):
            z=self.zstart+t*1.213;z1=min(z+1.213,self.top)
            g=self.when(z1,0)
            g.cyl(0,0,z,z1,.398,OCC,12)
        g=self.when(self.top,0)
        campana_ring(g,'N',self.k,self.top-.199,self.top,.034,.029,NAT,.891,48)
        n=ceil((self.top-self.zstart)/.204)
        previous=None
        for i in range(n):
            z=self.zstart+.204*i;j=(z-self.sill)*self.sign/(self.bed*2)
            rx,ry=bellsize('N',self.k,z)
            outer=min(rx,ry)-.636
            inner=max(.341,outer-1.37)
            a=self.turn0+j*self.step
            g=self.when(z,0,.105)
            g.sector(0,0,a,a+self.step*.267,inner,outer+.183,z-.194,z+.028,EARLY if i%5 else REL,2)
            if i%4==0:
                # Cantilever the stair off the central pier and bury a toe in the jamb.
                p=polar(0,0,z-.149,.204,a)
                q=polar(0,0,z-.109,outer-.051,a)
                g.beam(p,q,.176,.169,OCC)
            if self.quick:continue
            tip=polar(0,0,z+.917,inner+.119,a)
            if i%2==0:g.rod(polar(0,0,z+.011,inner+.119,a),tip,.022,'Wrought',6)
            if previous:g.rod(previous,tip,.034,'Wrought',6)
            previous=tip
def arcade(c,k,simple):
    t=Tower(c,k,simple)
    t.low();t.jambs();t.gallery();t.upper()

