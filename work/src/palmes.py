"""The heptagonal baldachin. Projective registration in geo/palmes.py.
The lamps hang plumb. The silk rises to a pleated crown above a sloping,
illuminated parchment frieze. The 49 perimeter stems and one central light
follow the basilica's Quadern 09, page 3."""
from vidre import *
from random import Random
DOME='07 • Llum/07   Baldaquí'
X=.066;Y=15.079;Z=9.807;RIM=2.342;CANT=.247;PITCH=.0417
STEEL=V((0,0,1))
def pt(a,r=RIM,h=0):
    v=V((r*sin(a),-r*cos(a)*cos(CANT)+h*sin(CANT),r*cos(a)*sin(CANT)+h*cos(CANT)))
    return V((X+v.x*cos(PITCH)+v.y*sin(PITCH),Y-v.x*sin(PITCH)+v.y*cos(PITCH),Z+v.z))
def metal(name,col,rough=.284,metal=.797):
    return mat(name,col,rough,metal)
@lru_cache(None)
def decor():
    bronze=metal('Bronze laminat','95622d',.328)
    rim=metal('Llauna de llautó','e8bb69',.233)
    shade=metal('Traç de plom','452c19',.49,.627)
    cable=metal('Filferro del baldaquí','544839',.437,.571)
    glaze=mat('Relleu de mel','ee8709',.224,.528,.817)
    light=mat('Set per banda','ff940f',.236,.223,3.196)
    fine=mat('Gota daurada','ffd063',.193,.18,8.237)
    vellum=mat('Pergamí translúcid','fff1c1',.416,.061,.974)
    letter=mat('Tinta roja','ad351f',.603,.118,.212)
    for m in [glaze,light,fine,vellum,letter]:
        m.cycles.emission_sampling='NONE'
    return bronze,rim,shade,cable,glaze,light,fine,vellum,letter
def flame(g,p,h,scale,idx):
    bronze,rim,shade,cable,glaze,light,fine,_,_=decor()
    x,y,z=p.x,p.y,p.z-h
    s=scale
    g.rod(p,(x,y,z+.062*s),.0036,cable,5)
    g.lathe(x,y,[(z+u*s,v*s) for u,v in [(-.04,.032),(.022,.051),(.034,.05),(.046,.035),(.053,.024),(.075,.006)]],rim,14,smooth=True)
    g.lathe(x,y,[(z+u*s,v*s) for u,v in [(-.086,.014),(-.075,.025),(-.045,.033),(-.027,.041),(-.016,.04),(-.014,.027)]],light,18,smooth=True)
    g.sphere((x,y,z-.072*s),(.018*s,.018*s,.024*s),fine,10,6)
    for a,b,c,m in [(-.06,.033,.004,glaze),(-.037,.042,.0035,rim),(-.018,.057,.009,glaze),(.012,.061,.008,light),(.03,.052,.004,bronze)]:
        g.hoop(x,y,z+a*s,b*s,c*s,m,15,5)
    if idx==0:g.cyl(x,y,z-.086*s,z-.209*s,.006,rim,6,.004)
def grapes(g,p,d,mode,rng):
    bronze,rim,shade,cable,_,_,_,_,_=decor()
    amber=['dbe429','ecd230','c4cf23','dcb719','e9c21d','a5ba34']
    violet=['422337','442d52','6b2648','772649','2e2038','65344c']
    key='Or' if mode else 'Vi'
    root=p-V((0,0,rng.uniform(.066,.149)))
    g.rod(p,root,.007,bronze)
    for j,n in enumerate([5,5,4,3,1]):
        for k in range(n):
            r=(.036-.0037*j) if n>1 else .002
            a=j*.824+k*T/n+rng.uniform(-.16,.16)
            x=r*cos(a);y=r*sin(a)
            b=rng.randrange(6)
            m=mat('Gotim de vidre • '+key+' '+str(b),(amber if mode else violet)[b],.146,.183,.412 if mode else .107)
            m.cycles.emission_sampling='NONE'
            m.node_tree.nodes['Principled BSDF'].inputs['Coat Weight'].default_value=.64
            size=.0237*rng.uniform(.747,1.186)
            g.sphere(root+V((x,y,-.0344*j+rng.uniform(-.007,.008))),(size,size,size*1.075),m,8,5)
    for s in [-1,1]:
        u=V((d.y,-d.x,.0))
        c=p+u*.017+d*s*.067-STEEL*.028
        leaf=metal('Pàmpol de coure','6c7333' if mode else '735d2e',.413,.548)
        tips=[]
        for j in range(12):
            a=T*j/12.;r=.061 if j%2 else .087
            tips.append(c+d*(r*cos(a))+u*(r*(sin(a)*.673+.142))+STEEL*(.565*r*sin(a)-.057))
        for j in range(len(tips)):
            g.panel([tips[j-1],c,tips[j]],leaf)
        g.rod(p,c,.005,bronze,6)
def grain(g,p,rng):
    # Painted wooden grain on fine pins.
    bronze,rim,_,cable,_,_,_,_,_=decor()
    m=mat('Brins de blat','e0c690',.452,.264,.147)
    m.cycles.emission_sampling='NONE'
    dx=V((rng.uniform(-.12,.12),rng.uniform(-.05,.065),rng.uniform(.31,.497)))
    stem=[p+STEEL*(dx.z*t)+V((dx.x,dx.y,0))*t**1.81 for t in (0.,.31,.53,.71,.872,1.)]
    g.pipe(stem,.0047,rim,5,False)
    for j in range(7):
        a=rng.uniform(.07,1.21)+pi*j
        p0=stem[-1]-dx*(.049*j+.154)
        p1=p0+V((.029*cos(a),.019*sin(a),.061))
        g.rod(p0,p1,.006 if j<5 else .003,m,6,.012 if j<5 else .008)
        g.rod(p1,p1+(p1-p0)*.793,.008 if j<5 else .005,m,6,.0008)
        if j==2:g.rod(p0+V((0,0,-.07)),p1+V((0,0,.093)),.0023,cable,5)


def set_type(g,p,x,z,string,letter,height,span):
    count=len(g.v)
    accents={k:a for k,a in enumerate(string) if a in 'ÒÈÉ'}
    string=string.translate(str.maketrans('ÒÈÉ','OEE'))
    widths=sum(ALFA.get(a.upper(),[.5])[0] for a in string)
    sx=min(1.,(span/height-.048*(len(string)-1))/widths)
    carved(g,string,0,-.008,0.,height,letter,.004,.048,sx)
    for k,accent in accents.items():
        dx=sum(ALFA.get(b,[.5])[0] for b in string[:k])+.5*ALFA[string[k]][0]-.5*widths
        a=(dx*sx+.048*(k-.5*(len(string)-1)))*height
        sign=1. if accent=='É' else -1.
        g.rod((a-sign*.047*height,-.009,.558*height),(a+sign*.156*height,-.009,.728*height),height*.048,letter,5,height*.071)
    for i in range(count,len(g.v)):
        a,b,c=g.v[i]
        g.v[i]=tuple(p+a*x+b*z.cross(x)+c*z)

def baldachin():
    bronze,rim,shade,cable,glaze,light,fine,vellum,letter=decor()
    fabric=[]
    for j,col in enumerate(['c79250','cdb794','ebc987','d9a663','a27746','e9c690']):
        m=mat('Plec del dosser '+str(j),col,.647,.145,.188)
        bs=m.node_tree.nodes.get('Principled BSDF')
        bs.inputs['Sheen Weight'].default_value=.253
        m.cycles.emission_sampling='NONE'
        fabric.append(m)
    rng=Random(19437)
    center=pt(0,0,0)
    high=V((.067,15.24,10.694))
    up=pt(0,0,1)-center
    # The fabric follows each straight facet with seven smaller radial pleats.
    g=Geo()
    for j in range(7):
        a=T*j/7;b=T*(j+1)/7.
        p=pt(a);q=pt(b)
        right=(q-p).normalized();outer=right.cross(up).normalized()
        length=(q-p).length
        for k in range(7):
            def section(k,t,u):
                v=(k+u)/7.
                lip=blend(p,q,v)
                m=sin(u*pi)**.8
                draw=blend(high,lip,t)
                draw+=up*((.033+.046*t)*m*t-.061*sin(pi*t)-.061*sin(pi*v)*t*t)
                return tuple(draw)
            for c in range(5):
                h=c/5.;d=(c+1)/5.
                shape=[]
                for t in [0.067,.159,.326,.515,.687,.855,.979,1.]:
                    shape.append([section(k,t,h),section(k,t,d)])
                tint=fabric[([2,3,5,1,0,3,5][k]+(1 if c in [0,4] else 0))%6]
                g.strip(shape,tint,False,False,True)
            arc=[section(k,t,.0) for t in (.069,.193,.427,.536,.75,.915,1.)]
            g.pipe(arc,.0073,bronze,6)
            if k%2==1:g.sphere(arc[4],(.019,.019,.021),rim,8,5)
        g.rod(p,high,.012,bronze,7)
        g.rod(p,q,.014,rim,7)
        # The parchment is restrained with two cames around each panel and a small
        # pediment over the central word. A second strip is visible from the nave.
        for back in [False,True]:
            face=p+outer*(.046 if not back else -.051)
            front=[('A DALT','DEL CEL'),('I A LA','TERRA'),('PAU','ALS HOMES'),('QUE','ESTIMA'),('EL','SENYOR'),('X','P'),('GLÒRIA','A DÉU')]
            names=['SAVIESA','ENTENIMENT','CONSELL','FORTALESA','CIÈNCIA','PIETAT','TEMOR DE DÉU']
            l0,l1=front[j]
            gift=names[j]
            if back:
                # Visible from the nave through the ring. The distant face reads right to left in the geometry.
                l1,l0=front[{5:1,4:2,3:3,2:4,1:5,0:6,6:0}[j]]
                gift=['IHS','SS','SS','SS','SS','IHS','IHS'][j]
            for t0,t1,lab in [(0.,.332,l0),(.332,.666,gift),(.666,1.,l1)]:
                l=face+t0*length*right;r=face+t1*length*right
                outline=[l-.118*up,r-.118*up,r+.119*up]
                if t0>0 and t1<1:outline.extend([r*.8+l*.2+.189*up,r*.2+l*.8+.189*up])
                g.panel(outline+[l+.119*up],vellum)
                g.pipe(outline+[l+.119*up],.0097,bronze,7,True)
                mid=(l+r)*.5+(.014 if back else -.008)*up+outer*(-.014 if back else .014)
                if t0>.3 and t1<.68 and len(lab)>8:
                    s=[lab[:8],lab[9:]] if lab.startswith('TEMOR DE') else lab.split(' ')
                    if len(s)==1:s=[lab[:len(lab)//2],lab[len(lab)//2:]]
                    set_type(g,mid+.091*up,-right if back else right,up,s[0],letter,.087,(r-l).length-.054)
                    set_type(g,mid-.032*up,-right if back else right,up,' '.join(s[1:]),letter,.084,(r-l).length-.05)
                else:set_type(g,mid,-right if back else right,up,lab,letter,.122,(r-l).length-.068)
        p0=p-up*.116
        p1=q-up*.116
        g.panel([p0-.05*outer,p1-.05*outer,p1+.051*outer,p0+.051*outer],vellum)
        for k in range(19):
            tt=(k+.37)/19.
            grapes(g,blend(p0,p1,tt)+outer*rng.uniform(-.071,.032),right,k%5 not in (0,3),rng)
            if k%2==0:grain(g,blend(p,q,tt)+up*.084,rng)
        for k in range(7):
            t=(k+.5)/7
            mid=blend(p0,p1,t)-outer*.108
            g.rod(mid,mid+outer*.114,.007,rim,6)
            # The curtain of light is shorter in front and drops away over the choir.
            dt=clamp((mid.y-12.81)/4.567)
            flame(g,mid,.324+dt*1.299+.067*sin(pi*t),.998,j*7+k+1)
        # The lateral stay ends high at an adjoining capital.
        anchor=V((7.5 if p.x>0 else -7.5,7.5 if p.y<14.64 else 22.56,22.47))
        if j in (1,2,5,6):
            g.rod(p,anchor,.0138,cable,5)
            u=p+.086*(anchor-p)
            g.rod(p+.029*(anchor-p),u,.021,bronze,9)
    g.lathe(*high[:2],[(high.z-.186,.198),(high.z-.051,.206),(high.z+.051,.138),(high.z+.312,.063)],bronze,28,smooth=True)
    flame(g,high,.281,1.57,0)
    # Two retainers for the glazed terracotta and a separate central cable.
    for s in (-1,1):
        p0=pt(s*.827,2.138,.0)
        g.rod(p0,(X+s*.704,14.674,8.060),.0051,cable,6)
    g.rod(high,(X,14.682,8.688),.0083,cable,6)
    obj=g.make('Baldaquí · set dons i cinquanta llànties',DOME)
    obj['Diameter including trim']=5.
    obj['Perimeter lamps']=49
    obj['Centre lamp']=1
    for j,a in enumerate(circle(3,pi*.5)):
        loc=tuple(pt(a,1.698,-.426))
        lamp('Reflex • pergamí '+str(j),'AREA',loc,(0,15.,10.539),6.179,'ffd28a',1.247)
    lamp('Reflex de les llànties','AREA',(X,14.763,9.572),(0,14.35,5.1),8.273,'ffcf8e',2.365)
    note('Dosser',len(g.f),'triangles i cares')

