"""Congregation and the low bent-iron pews. Compare the 2021 photograph in
qa/interior/bancs.jpg for the profile of the hinged kneeler and central floor.
Camera-side people have an independent armature. Principal tracks retain the
original speed of the walk in proportion to stride length."""
from casting import Figura
from vidre import *
from random import Random
SEAT=.461
PEW=1.665
PITCH=1.189
AISLE=1.558
def row_y(row):return 2.674-PITCH*row
def chair_x(s,i):return s*(AISLE+(PEW+.016)*(.5+i))
@lru_cache(None)
def finishes():
    m=mat('Forja · bancs','3c3024',.427,.763)
    cap=mat('Vora de fusta · alzina','b9834a',.397,.071)
    foot=mat('Peu de cautxú','211817',.731,.043)
    wood=[]
    for i,col in enumerate(['b47741','c38c48','a87039','b57c40','af7235']):
        w=mat('Banc de fusta núm. '+str(i),col,.389,.022)
        nt=w.node_tree;sh=nt.nodes.get('Principled BSDF')
        co=nd(nt,'ShaderNodeTexCoord',-1418,-122).outputs['Object']
        n=nd(nt,'ShaderNodeVectorMath',-1069,0);n.operation='MULTIPLY';n.inputs[1].default_value=(.765,16,35.)
        edge(nt,co,n.inputs[0])
        grain=noise(nt,n.outputs[0],2.342,-847,0,4.325,.628,.271)
        tint=ramp(nt,grain,[(.139,'5a3a21'),(.387,'885632'),(.583,'c79455'),(.686,'ae773b'),(.79,'ad703e')],-615,356)
        edge(nt,mix(nt,srgb(col),tint,'MIX',.497,-285,296),sh.inputs['Base Color'])
        sh.inputs['Coat Weight'].default_value=.127
        sh.inputs['Coat Roughness'].default_value=.26
        b=nd(nt,'ShaderNodeBump',-271,-122)
        b.inputs['Distance'].default_value=.00071;b.inputs['Strength'].default_value=.247
        edge(nt,grain,b.inputs['Height']);edge(nt,b.outputs[0],sh.inputs['Normal'])
        wood.append(w)
    return m,cap,foot,wood
def seat(g,rng,down,detail=True):
    met,rim,rubber,wood=finishes()
    oak=rng.choice(wood)
    # Longitudinal boards with a very slight fall towards the back.
    g.box((0.,-.151,SEAT-.054),(PEW-.039,.067,.073),oak)
    g.box((0.,.151,SEAT-.046),(PEW-.032,.063,.088),oak)
    for j in range(3):
        g.box((0.,-.152+j*.158,SEAT-.026+j*.003),(PEW-.027,.154,.047),oak)
    g.beam((0.,-.231,.733),(0.,-.269,.951),PEW-.034,.046,oak)
    g.box((0.,-.271,.953),(PEW-.019,.058,.025),rim)
    ang=.05 if down else 1.232
    dest=(0.,-.196-.298*cos(ang),.142+.298*sin(ang))
    g.beam((0.,dest[1]-.089*cos(ang),dest[2]+.089*sin(ang)),(0.,dest[1]+.095*cos(ang),dest[2]-.095*sin(ang)),PEW-.061,.037,oak)
    for s in (-1,1):
        x=(PEW*.5-.036)*s
        # Bent wrought iron cradle. The two runs cross at a pivot.
        a=[(-.31,.011),(-.214,.078),(-.069,.234),(.049,.309),(.173,.364),(.24,.389),(.229,.438)]
        b=[(.269,.011),(.174,.066),(.049,.176),(-.039,.231),(-.151,.354),(-.193,.539),(-.219,.738),(-.255,.922)]
        for pts in [a,b]:
            g.pipe([(x,y,z) for y,z in pts],.0135,met,7,False)
            g.box((x,pts[0][0],.013),(.052,.093,.026),rubber)
        g.rod((x,-.221,.408),(x,.232,.408),.014,met,7)
        g.rod((x,-.216,.145),(x,dest[1],dest[2]-.021),.015,met,7)
        g.rod((x,-.216,.145),(x,-.063,.227),.015,met,7)
        for y,z in [(-.052,.233),(-.244,.874),(-.207,.148)]:
            g.rod((x-s*.029,y,z),(x+s*.027,y,z),.027,met,9)
            if detail:g.sphere((x+s*.026,y,z),(.01,.017,.017),'Brass',7,4)
        if detail:
            g.box((x,-.269,.893),(.049,.098,.047),met)
            g.pipe([(x,-.31,.889),(x,-.343,.855),(x,-.371,.851),(x,-.392,.862),(x,-.399,.884)],.01,met,6)
def pews(full=False):
    rng=Random(20101107)
    rows=40 if full else 14
    for s in [-1,1]:
        for j in range(rows):
            if j in (11,16,17,30,31):continue
            g=Geo()
            y=row_y(j)
            for i in range(3):
                if abs(abs(y)-7.5)<1.48 and i==2:continue
                if any(abs(y+k)<1.29 for k in [15,22.5,30,37.5,45]) and i==2:continue
                g.frame((chair_x(s,i)+rng.uniform(-.007,.007),y+rng.uniform(-.033,.033),.001),rng.uniform(-.009,.009))
                seat(g,rng,rng.random()<.731,j<12)
            g.make('Bancs de la nau · '+str(j+1),PEOPLE,bevel=.00156 if j<11 else 0.)


def seated(cues=None):
    from public import guest
    # Offsets include space for purses, coats and books, not even spacing.
    cues=cues if cues is not None else [
        (-1,0,1,-.346,'sitb','647391',.037,1.416),
        (-1,0,1,.259,'sitw','72443c',-.19,1.35),
        (1,0,0,.149,'sitn','45372c',.207,1.336),
        (1,0,1,.531,'sitw','5b7461',.223,1.329),
        (1,2,0,-.322,'sitn','5a4d3f',-.361,1.343),
        (-1,2,0,.202,'sitw','af7741',-.099,1.31),
        (-1,2,0,-.372,'sitb','283134',-.123,1.348),
        (-1,3,1,-.371,'sitw','694863',.42,1.272),
        (1,4,1,.083,'sitn','baa66d',-.214,1.361),
        (1,4,1,.672,'sitb','677991',.236,1.359),
        (-1,5,1,.371,'sitb','855f41',-.074,1.417),
        (-1,6,0,-.313,'sitw','303e4d',.023,1.322),
        (1,6,0,.298,'sitn','4d4446',-.017,1.327),
        (1,7,0,-.036,'sitb','f2eedc',.093,1.39),
        (-1,9,1,-.183,'sitw','7c3026',.239,1.347),
        (1,9,1,.436,'sitw','473b37',-.119,1.341)]
    bookings=[]
    for j,(s,row,i,x1,key,tint,a,h) in enumerate(cues):
        x=chair_x(s,i)+x1
        yy=row_y(row)+{'sitn':.088,'sitw':.07,'sitb':.057}[key]
        bookings.append(guest(key,(x,yy,.002),pi+a,h,905,tint,j,.831+.08*sin(1.671*j),phase=(j*43)%183 if key=='sitw' else 0))
    return bookings
def people():
    from public import guest
    actors=seated()
    # Crossing the transept to the two chapels. Feet are animated on a
    # continuous root path and end clear of all four porphyry shafts.
    path=[
       ('kana',(-9.261,5.265,.012),1.587,1.623,'794541',.774,11.23),

    ]
    from silenci import gathering
    gathering()
    from performance import play
    # At frame 920 both are on the aisle marks in their own directions.
    play(PEOPLE,(-10.544,5.667,.0019),1.654,'retirat',1.821,859,951,888.8,46.8)
    play(PEOPLE,(12.412,9.967,.0018),-1.764,'veure',1.81,859,951,888.8,46.8)
    from fulles import items
    items()
    for j,(name,p,angle,height,tint,speed,phase) in enumerate(path):
        actors.append(guest(name,p,angle,height,926,tint,100+j,speed,phase))
    note('Fidels',len(actors))
    return actors

