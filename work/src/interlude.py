"""An imagined work table in July 1936. Public domain Gaudí ground plan, 1885."""
import sys,os
sys.path.insert(0,os.path.dirname(__file__))
from bell import *
cat='06 • Obrador/01   Guix i cendres'
air='06 • Obrador/02   Pols'
cat2='06 • Obrador/03   Voltes'
r=Random(55478)
# In this study the origin is the top of the workbench.
SURF.update({
    'Cendra':('3c3832','weathered_brown_planks',1.51,.298,.021,.928,.84,.001),
    'Negre':('28231f','rock_face_03',.486,.251,.013,.864,.93,.001),
    'Taller':('724831','medieval_wood',1.332,.635,.009,.795,.615,.0012),
    'Guix':('f1e9db','grey_plaster_02',.396,.372,.00104,.804,.463,.00031),
    'Guix Fosc':('ad9d88','sandstone_cracks',.216,.343,.00257,.877,.69,.00037),
    'Maó':('84544a','brick_wall_001',2.301,.334,.026,.88,.714,.0023)})
def bench():
    g=Geo()
    for j in range(9):
        g.roughblock(0,(j-4)*.151,-.031,2.458,.1498,.059,.0021,'Taller',.00032)
    for a in [-.721,.721]:
        for s in [-1,1]:
            g.beam((a,s*.451,-.796),(a,s*.098,-.082),.074,.079,'Taller')
        g.box((a,0,-.078),(.12,1.198,.091),'Taller')
    g.box((0,0,-.878),(14,13,.133),'Cendra')
    g.make('Banc',cat)
    from cendres1936 import drawing
    drawing(cat)
    g=Geo((-.116,-.324,.0087),.298)
    g.roughblock(0.,0,.0023,.647,.0442,.0067,.0018,'896341',.0002)
    for j in range(321):
        length=.017 if j%10==0 else .011 if j%5==0 else .006
        g.box(((j-160)*.002,.021-length*.5,.0061),(.00044,length,.00016),'2e2720')
    for j in range(1,31):
        if j%2:continue
        m=image_mat if False else '191710'
        for k,ch in enumerate(str(j)):
            for pts in ALFA[ch][1]:
                g.panel([((j-16)*.02+.0046*(k-.294)+u*.0053,-.009+v*.0078,.0063) for u,v in pts],m)
    g.make('Regle de faig',cat)
    g=Geo()
    for k in range(4):
        x,y,a=[(-.351,-.164,.231),(-.179,-.324,.146),(.031,-.214,-.391),(-.462,.077,1.444)][k]
        g.frame((x,y,.01069+.00086*k),a)
        g.rod((0,0,0),(.143,0,0),.0056,['7a3a28','854d32','3d3831','Cabernet' if False else '6d5643'][k],6)
        g.rod((.143,0,0),(.154,0,0),.0056,'e0ba87',6,.0012)
        g.rod((.154,0,0),(.156,0,0),.0012,'232524',5,.0003)
        g.rod((-.004,0,0),(.009,0,0),.0058,'Brass',9)
    g.make('Mines · llapis de dibuix',cat)
    from cendres1936 import compass
    compass(cat)
def casts():
    from cendres1936 import castings
    castings(cat)
    # Cut plaster and burnt timber fragments. Lay them directly on the height of the drawing.
    g=Geo()
    for i in range(1736):
        x=r.uniform(-.728,.629);y=r.uniform(-.453,.511)
        if (x/.139)**2+(y/.149)**2<1. and r.random()<.849:continue
        if -.3<x<.107 and .095<y<.225:continue
        d=(.000718+.00719*r.random()**4)
        white=r.random()>.405
        if i%12==1 or (i%5==3 and x>.26):d*=1.927 if not white else 2.886
        h=d*r.uniform(.19,.941)
        z=.005 if -.534<x<.414 and -.329<y<.452 else .001
        g.sphere((x,y,z+h*.561),(d*r.uniform(.773,1.84),d,h),'Guix' if white and i%3 else 'Guix Fosc' if white else 'Negre',r.randint(6,9),5,.324,r.random()*T)
    for j in range(33):
        g.roughblock(r.uniform(.411,.741),r.uniform(.007,.317),.018,r.uniform(.041,.212),.014,.014,.002,'Cendra',.004,r.uniform(-.7,.73))
    g.make('Fragments',cat)
def cellar():
    g=Geo()
    for k in range(3):
        xx=(k-1)*3.62
        g.box((xx,2.562,.013),(3.653,.518,1.482),'Maó')
        g.box((xx+1.381,2.562,1.228),(.971,.488,1.442),'Maó')
        g.box((xx-1.494,2.562,1.228),(.844,.488,1.442),'Maó')
        g.arch(xx,2.447,1.492,1.341,1.036,'Maó',.618,.761,20,.11)
        for j in range(7):
            g.box((xx+(j-3)*.244,2.377,1.476),(.044,.047,1.591),'Cendra')
    for x in [-1.439,1.638]:
        for i in range(4):
            g.box((x,1.592,-.503+i*.571),(.049,1.677,.044),'Taller')
        for y in [.783,1.481,2.175]:
            g.box((x,y,.362),(.08,.086,2.26),'Taller')
        g.box((x,1.393,.952),(.089,1.93,.107),'Cendra',.213)
    for j in range(43):
        x,y=r.uniform(-2.1,2.1),r.uniform(.869,2.161)
        g.roughblock(x,y,-.767,r.uniform(.43,1.591),.136,.129,.009,'Cendra',.016,r.uniform(-1.29,1.288))
    g.make('Soterrani',cat2)
    # Shadows from a skewed mullion, travelling slowly across the table as the light goes out.
    g=Geo((-.896,.556,1.194),.391)
    for i in [-1,1]:
        g.box((i*.887,0,0),(.926,4.144,.028),'Cendra')
        g.box((i*.284,0,0),(.024,3.741,.02),'Cendra')
    g.make('Llum de finestra',cat2)
def floating():
    mat('Punt','ffe7ce',.782,0,.281)
    groups=[Geo() for i in range(22)]
    for i in range(421):
        x,y,z=r.uniform(-.681,.679),r.uniform(-.476,1.069),r.uniform(-.101,.894)
        d=r.uniform(.000216,.000854)
        g=groups[i%22]
        g.sphere((x,y,z),(d*1.376,d,.387*d),r.choice(['Guix Fosc','Punt','Negre','Cendra','Negre']),5,3,.311)
    for j,g in enumerate(groups):
        o=g.make('Pols · %02d'%j,air)
        anim(o,'location',[(f,(.044*(f-527)/49+.013*sin(j+f*.129),.025*cos(f*.082+j),-(f-527)*(.0011+.000041*j))) for f in range(525,579,3)])
bench();casts();cellar();floating()
def easeout(t):
    from machina import frenet
    return frenet([[527,-.228,-.851,.304,-.099,.121,.157,48.44],
                   [541,-.091,-.796,.327,-.089,.086,.126,48.83],
                   [556,.087,-.731,.429,-.021,-.003,.054,54.74],
                   [568,.225,-.681,.501,.066,-.103,.023,59.36],
                   [575,.243,-.678,.512,.074,-.113,.019,59.94]],t)
def focal(t):
    p,q,L=easeout(t)
    a=np.interp(t,[0,.275,.53,.763,1.],[0.,.087,.476,.727,1.])
    where=V((blend(-.115,.107,a),blend(.142,-.117,a),blend(.145,.018,a)))
    return (V(p)-where).length
cam=camera('06   Silenci   •   juliol de 1936',527,575,easeout,stop=4.74,focus=focal)
anim(cam.data.dof,'aperture_fstop',[(527,6.372),(544,5.668),(560,5.114),(575,4.661)])
sunlight([(526,4,143,47,4.42,'ffe2b8',2.521,.122),(551,4,147,45,4.218,'ffcd9a',2.862,.106),(565,4,149,44,3.072,'ffc286',3.297,.071),(576,4,150,43,.53,'f89e59',5.211,.033)])
key=lamp('Pati','AREA',(-.512,.951,.981),(-.191,0,.095),30,'ffdda4',.623)
anim(key.data,'energy',[(526,23),(540,25),(553,17.9),(558,16.7),(567,11.8),(576,.383)],'BEZIER')
sky=lamp('Cel obert','AREA',(.721,-.421,1.734),(-.233,0,.007),7.44,'acb4cb',1.35)
anim(sky.data,'energy',[(526,6.867),(541,7.11),(564,4.972),(576,.118)],'BEZIER')
# A broad, warm bounce from the left wall and a travelling stripe of light
# across the drafting tools. Keep daylight inside the through-openings.
bounce=lamp('Reflex a la paret','AREA',(-.864,-.294,.375),(-.036,.01,.12),7.77,'ffdda9',.433)
anim(bounce.data,'energy',[(526,8.3),(540,10.9),(551,6.3),(561,3.18),(573,.94),(576,.419)],'BEZIER')
rim=lamp('Porticó','AREA',(.347,-.338,.421),(.087,-.114,.03),1.71,'ffcc8d',.252)
rim.data.shape='RECTANGLE';rim.data.size_y=.066
anim(rim.data,'energy',[(526,.111),(548,.349),(555,1.62),(565,2.197),(570,1.172),(576,.051)],'BEZIER')
anim(rim,'location',[(526,(.513,-.386,.491)),(552,(.376,-.344,.434)),(576,(.191,-.315,.405))])
sc.cycles.samples=47
sc.render.motion_blur_shutter=.329
sc.view_settings.exposure=.081
atmosphere(True,.147)
sc.frame_start=527;sc.frame_end=575
finish('TallerD','527,545,571',551)

