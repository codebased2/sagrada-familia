"""Carrer de Mallorca, from in-situ walls and the glazing of the end wall
to the first new tower shafts. Section levels read from the ICGC 2022 scan.
The pier positions are projected from the model for the narthex. Sequencing
and progress during and after summer 2025 are interpretative.
"""
from coberta import *
from tetramorf import protective
MALL=CT+'/18   Mallorca'
PROP=CT+'/19   Previsió de la Glòria'
@lru_cache(None)
def escuma():
    c=tuple(pbr('Formigó • Glòria '+s,s,'grey_plaster_02',2.46,.392,.011,.753,.446,.0018) for s in ['bfb4a5','bcb4a8','c4b9a8','c1b5a7','b5aa9e','c2b7aa'])
    glass=mat('Mallorca • claraboia','83abb1',.134,.384)
    bs=glass.node_tree.nodes.get('Principled BSDF')
    bs.inputs['Coat Weight'].default_value=.541
    bs.inputs['Coat Roughness'].default_value=.072
    rib=mat('Rovell • armadures','74412f',.638,.46)
    paste=mat('Mallorca • emergència','d2d3c6',.48,.418)
    return c,glass,rib,paste
# Folds of the formwork along the surveyed street wall. Central faceted bay is not solid.
FOLDS=[(3.716,-55.863),(4.261,-55.783),(5.616,-53.868),(6.821,-53.477),(7.872,-52.608),
       (9.431,-53.632),(10.697,-54.134),(12.307,-54.869),(13.677,-54.912),(15.736,-53.383),
       (17.213,-52.746),(18.458,-53.23),(19.871,-54.139),(21.272,-54.482),(22.38,-54.068),
       (23.561,-53.584),(23.713,-52.462)]
def concrete(g,first):
    c,glass,rib,paste=escuma()
    zinc,red,green,rail,tarp,white=batch()
    screen=protective()
    rng=Random(2009)
    g.box((0,-51.594,22.225),(15.911,2.498,44.617),c[2])
    g.box((0,-51.003,14.966),(44.811,2.791,30.207),c[4])
    for s in SIDES:
        for n,((x,y),(X,Y)) in enumerate(zip(FOLDS,FOLDS[1:])):
            w=hypot(X-x,Y-y);a=atan2(Y-y,s*(X-x))
            if s<0:a+=pi
            high=44.582 if n<=3 else 30.157
            tiers=round(high/1.452)
            g.frame((s*(x+X)*.5,(y+Y)*.5,0),a)
            # Horizontal and vertical lift marks, bolt holes left by the plywood.
            for i in range(tiers):
                h=high*(i+.501)/tiers
                g.box((0,.311,h),(w-.007,.799,high/tiers-.009),rng.choice(c))
                if n<13 and w>1.33:
                    for q in [-1.,1.]:
                        g.rod((w*.357*q,-.079,h+.221),(w*.357*q,-.1,h+.221),.026,'Slate',6)
            g.box((0.,.498,high-.173),(w+.056,1.368,.423),c[1])
            if n in (3,6,7,12,14):
                z=high*.633
                g.box((0.,-.161,z),(1.623,.407,4.936),c[5])
                g.lancet(.0,-.491,z-2.317,1.011,4.419,'Recess',LIT,.187,.361,.143)
                for k in range(4):
                    g.box((0.,-.653,z-1.571+k*.967),(1.142,.087,.086),paste)
                g.box((0.,-.243,z+2.658),(w+.657,.76,.362),c[1])
            if n>3:
                g.frame((s*(x+X)*.5,-52.112,0))
                g.box((0.,-.857,29.968),(max(.35,X-x)+.073,3.131,.368),c[0])
            if n in (5,8,12,14):
                g.cyl(0,-.66,high-.14,high+.792,.377,c[2],10)
        g.frame()
        g.box((s*5.738,-53.768,22.486),(3.815,2.166,44.573),c[1])
        g.box((s*13.476,-52.478,15.022),(12.451,1.016,29.921),c[0])
        g.box((s*20.308,-52.481,15.041),(4.743,1.14,30.126),c[1])
        g.box((s*6.261,-53.941,44.803),(5.812,3.422,.372),c[2])
        g.box((s*15.138,-52.917,30.332),(15.541,2.212,.231),c[1])
        # Corrugated iron site cabin and a tower of landings.
        for a in (1,2):
            x=s*(8.779+5.616*a)
            g.box((x,-51.188,31.629),(4.156,3.447,2.835),white)
            g.box((x,-51.188,33.135),(4.28,3.648,.148),zinc)
            g.box((x,-52.909,31.863),(3.397,.137,1.051),'Glass')
            for u in [-1,0,1]:g.box((x+u*1.138,-52.987,31.804),(.098,.159,1.27),paste)
        g.cyl(3.865*s,-55.817,1.844,16.73,.713,'Basalt',16)
        g.cyl(3.86*s,-55.9,16.728,45.1,.27,paste,10)
        g.cyl(3.566*s,-56.307,16.96,45.121,.101,zinc,8)
        for z in [5.321,16.683,30.049,44.873]:
            g.beam((4.382*s,-54.468,z-.23),(3.719*s,-56.731,z+.037),.571,.597,c[1])
        # External construction elevator on the west return.
        if s<0:
            for l in range(31):
                h=1.367*l
                for i in [-1,1]:
                    for v in [-1,1]:
                        g.cyl(-7.597+i*.543,-55.348+v*.548,h,h+1.394,.074,zinc,6)
                    g.rod((-7.597+.566*i,-55.91,h),(-7.597-.566*i,-55.91,h+1.381),.051,zinc,6)
                    g.rod((-7.597+.566*i,-55.91,h),(-7.597+.566*i,-54.181,h),.074,zinc,6)
                g.rod((-8.187,-55.913,h),(-7.029,-55.913,h),.062,rail,6)
    g.frame()
    for i,(h,H,count) in enumerate([(6.312,16.629,6),(16.756,29.913,10),(30.112,44.594,12)]):
        for j,(a,b) in enumerate(zip([-3.782,-2.573,-1.281,.0,1.281,2.573],[-2.573,-1.281,.0,1.281,2.573,3.782])):
            def y(u):return -56.378+max(0,abs(u)-2.573)*.57
            g.rod((a,y(a)-.037,h),(a,y(a)-.037,H),.056,paste,8)
            for k in range(count):
                z=blend(h,H,k/count);t=blend(h,H,(k+1)/count)
                g.panel([(a,y(a),z),(b,y(b),z),(b,y(b),t),(a,y(a),t)],glass)
                g.rod((a,y(a)-.041,z),(b,y(b)-.041,z),.041,paste,8)
        g.box((0.,-55.574,H+.061),(7.316,1.764,.299),c[1])
        for u in [-1.,1.]:
            g.beam((3.29*u,-56.232,H-1.474),(1.43*u,-56.643,H-.017),.317,.377,c[2])
        for j in range(6):
            x=(j-2.5)*1.217
            g.beam((x-.622,-56.41,H-.311),(x,-56.451,H-.584),.14,.15,c[1])
            g.beam((x,-56.463,H-.57),(x+.617,-56.42,H-.31),.14,.15,c[1])
    g.box((0,-55.935,5.581),(7.651,4.801,1.178),c[0])
    g.box((0,-55.88,2.498),(7.617,1.432,4.956),'Recess')
    g.box((0,-54.403,44.961),(20.227,1.658,.321),c[2])
    g.box((0,-55.641,45.01),(8.339,4.735,.317),zinc)
    for u in [-1.,1.]:
        for j in [0,1]:
            x1=4.312*u;x2=9.78*u
            y=-57.418+j*.831
            g.panel([(x1,y,45.217),(x2,y+.19,45.217),(x2*1.14,y-2.667,46.912),(x1,y-2.612,46.984)],screen)
            for k in range(4):
                x=blend(x1,x2,k/3.)
                g.rod((x,y,45.1),(x*1.12,y-2.684,46.995),.051,rail,6)
    # Glazed temporary bottom, leaving the future doors a few metres behind.
    for j in range(12):
        x=-3.519+.641*j
        g.box((x,-56.591,2.446),(.603,.127,4.649),glass if j in (2,9) else 'Glass')
        g.box((x+.302,-56.698,2.464),(.041,.091,4.912),zinc)
    g.box((0.,-52.71,50.975),(15.694,1.838,9.669),c[0])
    for j in range(6):
        x=(j-2.5)*2.561
        g.box((x,-53.747,50.594),(2.142,.263,7.941),deepgrey())
        g.beam((x-1.123,-53.861,49.521),(x,-53.933,55.382),.334,.411,LIT)
        g.beam((x+1.129,-53.861,49.546),(x,-53.966,55.374),.308,.412,LIT)
    g.box((0.,-52.72,56.014),(5.471,5.051,5.948),white)
    for i in range(9):g.box((0.,-55.298,54.684+i*.471),(5.502,.261,.142),zinc)
    g.box((0.,-52.727,59.096),(6.242,5.186,.297),zinc)
def deepgrey():return finishes()[-1]
SIDES=(-1.,1.)
def starter(g,x,y,z,r,top,count):
    """Rusted steel protruding through an unfinished, bush-hammered pier."""
    c,glass,steel,paste=escuma()
    for t in circle(count):
        a,b,_=polar(x,y,z,r,t)
        g.cyl(a,b,z-.073,top+.077*sin(11*t),.026,steel,6)
    for h in np.arange(z+.154,top-.071,.323):g.hoop(x,y,h,r,.021,steel,count,5)
def waiting(first,last):
    zinc,red,green,rail,tarp,white=batch()
    c,glass,steel,paste=escuma()
    rng=Random(2024)
    g=Geo();concrete(g,first)
    if first>=1296:
        from bastida import strips
        strips(g,MALL)
    else:g.make('Tancament provisional • 2000–2025',MALL,None,1318)
    g=Geo()
    for i,x in enumerate([-20.57,-15.272,-10.35,-5.711,5.711,10.35,15.272,20.57]):
        y=-56.516-.037*abs(x);z=4.147+i%3*.428
        g.cyl(x,y,-.062,z,.788,c[i%6],16)
        starter(g,x,y,z,.647,z+1.911,18)
    for s in SIDES:
        for j in range(20):
            x=s*(7.811+.744*j)
            z=30.417
            for d in [-1.,1.]:
                g.cyl(x,-53.366+d*.528,z,z+.659+(.281 if j%6 else .033),.02,steel,5)
    for s in SIDES:
        for j in range(15):
            x=s*(1.541+.579*j)
            g.cyl(x,-54.536,44.816,46.38+.119*cos(j*4.73),.029,steel,5)
    g.make('Arrencades de les columnes',MALL,None,1221)
    g=Geo()
    for j in range(26):
        x=(j-12.5)*3.689
        # Haul road at the foot of the terraces, sheet-steel hoarding leaves the gates free.
        if j in (4,5,21): continue
        g.box((x,-59.114,1.722),(3.678,.091,3.611),zinc)
        for t in range(15):
            g.box((x,-59.193,.111+t*.218),(3.689,.085,.059),rail)
        g.cyl(x+1.839,-59.37,.0,3.587,.079,zinc,7)
    g.make('Tanca del carrer de Mallorca',MALL,None,1329)
    if first<1311:
        g=Geo()
        for s in SIDES:
            for j in range(7):
                x=s*(27.784+(j%2)*3.483)
                y=-24.552-(j//2)*6.811
                stock(g,x,y,.039,pi/2+rng.uniform(-.06,.067),rng.randint(0,4),rng)
        g.make('Aplec • obres de la nau',MALL,None,1312)

