"""La rasa de Sardenya. Aggregate and paired throat mixers from the reverse view
dated 1958, SF447C4E20A. The tilting and drive gear are reconstructed."""
from assembly import *
from farga import patinated
from performance import play,move,pailbridge
from milieu import dusty,handbarrow,pot
from furrows import spoil
from envellit import oak
from random import Random

def rut(m,k=.63):
    nt=m.node_tree
    bs=nt.nodes.get('Principled BSDF')
    pos=nd(nt,'ShaderNodeNewGeometry',-1430,-2085).outputs['Position']
    v=nd(nt,'ShaderNodeVectorMath',-986,-2085);v.operation='ADD'
    edge(nt,scale(nt,pos,1./128.,-1211,-2076),v.inputs[0])
    v.inputs[1].default_value=(.5,.5,0.)
    mask=pic(nt,BASE/'surf/pati.png',-717,-2093,True,False);mask.extension='EXTEND'
    edge(nt,v.outputs[0],mask.inputs['Vector'])
    sep=nd(nt,'ShaderNodeSeparateXYZ',-456,-2058)
    edge(nt,mask.outputs['Color'],sep.inputs[0])
    col=bs.inputs['Base Color']
    original=col.links[0].from_socket if col.links else tuple(col.default_value)
    dirt=mix(nt,original,(.097,.076,.063,1),'MIX',sep.outputs[2],-227,-2092)
    dust=mix(nt,dirt,(.675,.547,.435,1),'MIX',sep.outputs[1],36,-2151)
    tyre=ramp(nt,sep.outputs[0],[(.092,(.282,.241,.198)),(.497,(.546,.474,.45)),(.603,(1.,1.,1.)),(.839,(1.217,1.143,1.12))],-274,-2421)
    final=mix(nt,dust,tyre,'MULTIPLY',.867,357,-1971)
    edge(nt,mix(nt,original,final,'MIX',k,617,-1730),col)
    nb=nd(nt,'ShaderNodeBump',469,-2329)
    nb.inputs['Distance'].default_value=.0286;nb.inputs['Strength'].default_value=.651*k
    edge(nt,sep.outputs[0],nb.inputs['Height'])
    if bs.inputs['Normal'].links:edge(nt,bs.inputs['Normal'].links[0].from_socket,nb.inputs['Normal'])
    edge(nt,nb.outputs[0],bs.inputs['Normal'])
def wheel(g,y,z,r,m):
    pts=[(r*cos(a),y,z+r*sin(a)) for a in circle(23)]
    g.pipe(pts,.016,m,7,True)
    for a in circle(6):
        g.rod((0,y,z),(.972*r*cos(a),y,z+.972*r*sin(a)),.012,m,5)
    g.rod((0,y-.053,z),(0,y+.042,z),.039,m,9)
def mixer(cat,x,y,ang,a,b,direct=0):
    iron=patinated('Màquina • ferro',True)
    ochre=mat('Peu de la formigonera','7e5839',.644,.391)
    zinc=mat('Abocador • galvanitzat','787471',.44,.451)
    muck=mat('Beurada • aigua i ciment','726860',.362)
    root=empty('Cuba • eix de bolcada',cat,(x,y,.043));root.rotation_euler.z=ang
    g=Geo()
    for s in (-1,1):
        g.beam((-.936,s*.671,.252),(.798,s*.671,.252),.091,.112,iron)
        for t in [-1,1]:
            g.beam((t*.602,s*.671,.224),(0,s*.619,1.173),.092,.095,ochre)
            g.box((t*.613,s*.68,.083),(.263,.242,.166),'Timber')
        g.rod((0,s*.526,1.151),(0,s*.804,1.151),.081,iron,12)
        g.rod((-.776,s*.631,.242),(-.776,-s*.642,.242),.043,iron,11) if s==1 else None
    wheel(g,.877,1.151,.358,iron)
    for i in range(5):
        g.box((-.93,0,.84+i*.076),(.391+.037*(i<4),.992,.073),ochre)
    g.box((-.909,0,.522),(.433,1.158,.598),iron)
    for s in (-1,1):
        g.beam((.596,s*.318,.661),(1.601,s*.283,.461),.121,.061,zinc)
        g.beam((.859,.699*s,.203),(.765,s*.308,.601),.078,.069,iron)
    g.beam((.591,0,.609),(1.591,0,.41),.617,.043,zinc)
    g.make('Formigonera • bastidor',cat,a,b,parent=root,bevel=.0071)
    g=Geo()
    g.lathe(0,0,[(-.714,.134),(-.653,.444),(-.537,.549),(-.194,.562),(.044,.589),(.388,.476),(.599,.31),(.674,.299),(.688,.309),(.706,.296),(.705,.256),(.603,.253),(.381,.434),(.04,.514),(-.44,.448),(-.591,.121)],iron,32,smooth=True)
    g.cyl(0,0,-.372,-.304,.496,muck,24)
    for z,r in [(-.45,.562),(-.291,.565),(-.099,.578),(.131,.56),(.629,.311)]:
        g.hoop(0,0,z,r,.022,ochre if z==- .291 else zinc,32,6)
    for i,t in enumerate(circle(42)):
        g.box((.579*cos(t),.579*sin(t),-.191),(.06,.037,.121),iron,t)
        if not i%7:
            g.rod((.417*cos(t),.417*sin(t),-.329),(.291*cos(t+.872),.291*sin(t+.872),.526),.039,ochre,6)
            g.rod((.605*cos(t),.605*sin(t),.047),(.339*cos(t+.031),.339*sin(t+.031),.561),.015,iron,5)
    drum=g.make('Cuba i corona',cat,a,b,parent=root)
    drum.location=(0,0,1.151)
    seq=[];pour=[]
    for f in range(a-1,b+2):
        p=(f-a+direct)%17
        beta=prop(p,[(0,.863),(4,.957),(7,1.413),(9,1.977),(11,1.976),(13,1.161),(16,.857)])
        seq.append((f,(0,beta,1.37*(f-a))))
        pour.append((f,.001+.978*ease((p-7.9)/1.223)*(1.-ease((p-11.)/1.26))))
    # local spin then the entire drum tips over its trunnions
    drum.rotation_mode='ZYX'
    anim(drum,'rotation_euler',seq)
    g=Geo()
    g.rod((.626,0,.822),(.806,0,.59),.084,muck,9,.051)
    g.beam((.751,0,.646),(1.629,0,.44),.26,.083,muck)
    o=g.make('Beurada al canal',cat,a,b,parent=root)
    anim(o,'scale',pour,index=1)
    return root
def sand(g,x,y,l,w,h,ang,mat,rng):
    spoil(g,x,y,l,w,h,ang,mat,-.019)
    for _ in range(round(l*w*31.)):
        a=rng.random()*T;d=rng.uniform(.493,1.571)
        u=x+l*d*cos(a);v=y+w*d*sin(a);s=rng.uniform(.021,.118)
        g.sphere((u,v,.006),(.888*s,s*.841,.632*s),rng.choice([DARK,HNY,EARLY,mat,mat,mat]),6,3,.321,a)
def bays(cat,rng):
    g=Geo()
    f=patinated('Màquina • ferro')
    wood=oak(0,1)
    piles=[(-20.46,-19.,1.51,2.816,.941),(-19.238,-12.25,3.07,1.63,1.771),(-20.579,4.496,1.796,3.111,1.311),(-20.891,9.119,1.67,1.994,.921),(-19.244,15.513,2.927,2.176,1.751),(-47.337,16.567,1.241,2.114,1.336),(-46.862,-5.779,1.09,2.352,1.348),(-46.941,-18.254,1.031,2.114,.813)]
    for j,(x,y,l,w,h) in enumerate(piles):
        g=Geo();sand(g,x,y,l,w,h,.11,dusty('Loam') if j%3 else dusty('Quarry floor'),rng)
        a=572+j*3 if j<5 else 577;b=619+j%5*2
        o=g.make('Sitges de sorra i graves',cat,a,b)
        anim(o,'location',[(a,(0,0,-.13)),(a+3,(0,0,0)),(b-7,(0,0,-.154)),(b-1,(0,0,-h))])
    # Lorries on the stone road, horizontally stacked reinforcing rods and shutter board.
    for j,(x,y,L,a,stop) in enumerate([(-8.81,-15.351,12.416,.06,632),(-12.137,-16.873,8.114,.057,637),(-6.198,-18.496,10.749,.077,658),(-52.361,-6.247,13.886,1.594,630),(-34.622,29.681,10.391,.016,638),(-21.811,24.737,11.998,-.412,664)]):
        g=Geo((x,y,.057),a)
        for q in [-.41,-.127,.127,.41]:
            g.box((q*L,0,.097),(.246,1.197,.213),wood)
            for s in (-1,1):g.cyl(q*L,.522*s,.13,.987,.037,f,6)
        for k in range(5+j%6):
            for m in range(11):
                d=.076*(m-5)+rng.uniform(-.013,.013)
                a0=.041*(k-3)
                x0=rng.uniform(-.371,.433)
                z=.247+.063*k
                g.rod((-L*.5+x0,d,z),(L*.5+x0,d+.108*a0,z),.034,f,7)
        g.make('Feixos per al ferrallista',cat,572,stop)
    for j in range(27):
        x=-15.347+6.742*(j//8)
        y=-8.352+(j%8)*1.61
        if 7<j<16 and j%4==1:continue
        g=Geo((x+rng.uniform(-.477,.336),y,.044),rng.uniform(-.094,.115))
        for k in range(2):
            g.box(((2*k-1)*1.362,0,.067),(.181,1.418,.159),'Timber')
        for k in range(rng.randint(3,10)):
            if j%3:
                for t in range(4):
                    g.box((rng.uniform(-.154,.123),(t-1.5)*.288,.183+k*.096),(rng.uniform(4.46,4.964),.27,.089),wood if rng.random()<.47 else 'Formwork',rng.uniform(-.01,.014))
            else:
                for t in range(3):
                    g.roughblock((t-1)*1.411,.012,.33+k*.347,1.382,1.261,.338,.036,rng.choice(DRESSED),.017,rng.uniform(-.07,.07))
        g.make('Encavallades, taulons i dovelles',cat,571+rng.randrange(11),rng.randrange(655,705))

def laboratori(cat):
    rng=Random(842)
    rut(dusty('Site soil'),.781)
    bays(cat,rng)
    for i,(x,y,a,b) in enumerate([(-46.814,-12.698,575,604),(-46.859,8.841,588,613)]):
        mixer(cat,x,y,.007,a,b,i*8)
        # A light hand chute rests on the lip of the cut and a temporary pair of trestles.
        g=Geo((x,y,0))
        iron=patinated('Màquina • ferro',True)
        for s in (-1,1):
            g.beam((1.541,.281*s,.391),(4.776,.281*s,-5.774),.115,.109,'Formwork')
            g.rod((1.807,.391*s,-2.717),(1.498,.388*s,.401),.059,iron,7)
            g.rod((1.806,.392*s,-2.556),(3.926,.388*s,-4.378),.062,iron,7)
            g.rod((2.477,1.947+s*.263,1.203),(4.871,1.947+s*.263,-7.639),.047,iron,6)
        for k in range(27):
            t=k/26.
            g.rod((2.48+2.394*t,1.681,1.14-8.717*t),(2.48+2.394*t,2.206,1.14-8.717*t),.027,iron,6)
        g.beam((1.516,0,.324),(4.754,0,-5.814),.527,.043,iron)
        g.make('Canal i escala de servei',cat,a+7,b-4)
        g=Geo()
        handbarrow(g,x+.111,y-2.821,-.008,-.081)
        pot(g,x+.145,y+1.622,-.021,.207)
        for j in range(4):
            for k in range(2):
                g.roughblock(x-.391+.517*k,y-3.807,.107+j*.17,.481,.883,.17,.054,'b6a78d',.036,.214+rng.uniform(-.089,.177))
        g.make('Saques i pastera',cat,a-2,b+2)
        play(cat,(x-.412,y+1.424,.017),-.091,'cguide',1.763,a+1,b-1,a-i*6,11,True,'816c5b',costume=1+i)
        ob,data=play(cat,(x-.713,y-1.29,.011),pi*1.149,'clift',1.714,a+5,b-4,a+5,b-9-a,False,'606159',costume=1)
        pailbridge(cat,ob,data,a+5,b-9-a,a+5,b-4)
    for j in range(15):
        x=-18.99 if j%3==0 else -22.348 if j%3==1 else -11.363
        s=rng.choice([-1.,1.]);h=rng.uniform(1.624,1.791)
        y=rng.uniform(-10.637,9.271)
        a=rng.randrange(571,651);b=a+rng.randrange(11,24)
        move(cat,(x,y,.013),(x+rng.uniform(-.41,.571),y+s*rng.uniform(6.21,11.431),.011),'cwalk',h,a,b,cap=rng.choice(['726e61','857e6e','635d53']),costume=j%6)

