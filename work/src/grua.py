"""Two postwar cranes. The hook height, approximate date, position, and jib
lengths follow Nick Johnson, Cranes & Access 26/4 (Jul–Aug 2024), pp. 56–57.
The colour and climbs are estimates. The X1266 is taken down in September 2001."""
from cranes import *
from farga import patinated
def bucket(cat,hook,a,b,small=False):
    coal=patinated('Mordassa • acer')
    fire=mat('Cubilot • esmalt','956037',.583,.226)
    g=Geo()
    # Pivot and bail. The concrete skip and its release lever sit below the hook.
    for j in [-1,1]:
        g.pipe([(0,j*.171,-.704),(0,j*.644,-1.171),(0,j*.736,-1.331),(0,.76*j,-2.011)],.044,coal,8)
        g.rod((0,.664*j,-2.074),(0,.791*j,-2.074),.139,'Steel',10)
    g.lathe(0,0,[(-2.972,.241),(-2.833,.253),(-2.131,.67),(-1.513,.707),(-1.457,.724),(-1.421,.706),(-1.42,.643),(-2.176,.562),(-2.741,.196)],fire,20)
    g.cyl(0,0,-1.729,-1.723,.633,'Mortar',18)
    for z,r in [(-1.492,.713),(-1.876,.662),(-2.19,.657),(-2.812,.267)]:
        g.hoop(0,0,z,r,.029,coal,20,6)
    for j in (-1.,1.):
        for k in (-1.,1.):
            g.rod((.489*j,.54*k,-2.117),(.478*j,.491*k,-3.192),.035,coal,7)
    g.hoop(0,0,-3.231,.717,.066,coal,14,6)
    g.box((0,0,-2.947),(.557,.55,.148),coal)
    g.rod((0,.34,-2.91),(-.729,.391,-2.34),.033,'Wrought',6)
    o=g.make('Cubilot i palanca',cat,a,b,parent=hook)
    if small:o.scale=(.636,)*3;o.location.z=-.253
    anim(o,'rotation_euler',[(f,.076*sin(.714*f))for f in range(a,b+3,2)],index=1)
    anim(o,'rotation_euler',[(f,.051*cos(.814*f))for f in range(a,b+3,2)],index=0)
def primers(cat,last=704):
    # Tower just behind the lower porch. Its shored opening is finally
    # closed at the turn of the millennium. Actual attachment heights vary.
    foot=(-44.924,-.093,.0)
    a=641;b=min(last,796)
    ctex=pbr('Gelosia • ferro pintat','916249','rust_coarse_01' if (BASE/'surf/rust_coarse_01_Diffuse.jpg').exists() else 'grey_plaster_02',.946,.446,.005,.624,.693,.001,.171)
    chronology=[(638,32.411),(646,32.411),(649,40.216),(654,40.216),
      (657,49.021),(660,49.021),(663,57.934),(665,57.934),
      (668,66.787),(670,66.787),(673,76.342),(676,76.342),
      (679,87.223),(682,87.223),(685,96.712),(688,96.712),(692,108.63),(694,108.63),(697,114.396),(796,114.396)]
    # Delivery road first, trolley in as it climbs, then veer to the open bay.
    pts=[]
    for i,f in enumerate(range(a,b,18)):
        north=(-1.)**i
        merchant=[(0,-25.76,23.384*north,8.134),(3,-25.8,23.33*north,14.746),(6,-28.74,18.06*north,7.772),(9,-35.44,7.5*north,5.),(11,-35.461,7.496*north,9.764),(14,-30.2,-6.2*north,8.44),(17,-26.63,-21.12*north,15.77)]
        for j,x,y,diff in merchant:
            top=prop(f+j,chronology)
            if j==0:z=7.28+min(8.,max(0.,(f-670)*.226))
            elif j==3:z=blend(14.9,top-5.43,.662)
            else:z=top-diff
            if f+j>698 and j in (9,11):x=-29.69;y=18.44*north
            pts.append((f+j,x,y,max(z,6.41),-.285+.053*(f+j-641)))
    controls=rig_controls(foot,pts)
    ho=tower_crane(cat,foot,114.396,40.,a,b,controls=controls,color=ctex,old=True,load=False,install=5,climb=chronology)
    bucket(cat,ho,a,b)
    for z,f in [(26.52,659),(56.171,673),(75.667,686)]:
        g=Geo()
        for s in (-1,1):
            p1=(foot[0]-.667,.807*s,z);p2=(-36.427,s*7.43,z+.311)
            p3=(foot[0]+.731,.802*s,z-1.172);p4=(-36.661,7.416*s,z-.644)
            for u,v in [(p1,p2),(p3,p4),(p1,p4),(p2,p3)]:
                g.rod(u,v,.078,ctex,7)
            g.beam(p1,p3,.13,.18,'Steel')
        g.make('Tirants entre els campanars',cat,f,b)
    # The other Weitz has a shorter reach and supplies the interior yard.
    b=min(last,749)
    ho=tower_crane(cat,(-11.061,-26.474,.0),29.837,20.,645,b,az=.74,span=1.582,period=26,color=ctex,old=True,load=False,install=3)
    bucket(cat,ho,645,b,True)
