"""Curved stairs / ambulatory adjoining the choir.
Measured levels and radii in geo/transept.py and qa/interior/replans.jpg.
Pairs of pointed lights and three small oculi under continuous handrails.
At this distance unseen returns and the step count are interpreted."""
from vidre import *
from porfir import ivori
from random import Random

@lru_cache(None)
def panes(s):
    data=np.load(BASE/'photography'/('nativity_lights.npz' if s>0 else 'passion_lights.npz'))
    uv=data['uv']
    tri=data['f'][data['m']>=2].reshape(-1,48,3)
    circles=uv[tri[:,:,0]]
    return [(q.mean(0),np.ptp(q,axis=0)) for q in circles]
def light(g,x,z,w,h,s,key,mode=0):
    # One sculpted reveal including all the masonry between its opening and
    # the next module. The square contour shares the circular pitch at the bevel.
    cold=s>0
    m=ivori()
    glass=lampglass(('Escala de la llum • '+('nord' if cold else 'sud'))+str(key%4),
        BASE/'photography/raw'/('197452338.jpg' if cold else '197452848.jpg'),
        power=(4.724 if cold else 6.913)*[.74,1.46,.91,1.131][key%4],trans=.809,saturation=1.118)
    p=panes(s)
    j=key%18 if mode==1 else 18+(key%35)
    centre,size=p[j]
    def pts(v):return [v(t) for t in circle(24)]
    def xy(a,k=1.):
        c=cos(a);d=sin(a)
        if mode==1:
            c*=1.218-.354*abs(d)**1.675
            d=1.26*d/(abs(d)+.26)
        return c*k,d*k
    def arch(d,k):
        return [(x+r*w*.478,d,z+v*h*.478) for t in circle(24) for r,v in [xy(t,k)]]
    def edge(d):
        return [(x+w*.502*cos(a)/max(abs(cos(a)),abs(sin(a))),d,z+h*.502*sin(a)/max(abs(cos(a)),abs(sin(a)))) for a in circle(24)]
    shape=[edge(-.397),arch(-.397,.929),arch(-.363,.886),arch(-.263,.884),arch(-.238,.866),arch(-.035,.736),arch(-.019,.712),arch(.12,.718),arch(.35,.859),edge(.35)]
    if mode==1:
        for i in range(1,len(shape)-1):
            shape[i]=[(x+(u-x)*.848,d,v) for u,d,v in shape[i]]
    g.strip(shape[:2],m,True,False,False)
    g.strip(shape[1:-1],LIT,True,False,True)
    g.strip(shape[-2:],m,True,False,False)
    g.pipe(shape[6],.018,'Bronze',6,True)
    if mode!=2:
        # Select the inner 84% of an actual leaded pane, leaving the mullion
        # itself as geometry. Highlights vary between adjacent pieces.
        k=len(g.v)
        uv=[(float(centre[0]+.422*size[0]*u),float(centre[1]+.418*size[1]*v)) for t in circle(24) for u,v in [xy(t)]]
        for i in range(24):
            j=(i+1)%24
            g.panel([(x,.101,z),shape[7][i],shape[7][j]],glass,[tuple(centre),uv[i],uv[j]])
        if mode==1:
            for i in range(1,6):
                g.rod((x-.299*w,.083,z+h*(i/6.-.5)),(x+.299*w,.083,z+h*(i/6.-.5)),.015,'Bronze',6)
            g.rod((x,.087,z-.336*h),(x,.087,z+.336*h),.01,'Bronze',5)
def escales(g,s):
    # Horizontal bands of glazing in a rounded screen. Ribbed stone
    # posts and portholes are set in from the back of the rising stair.
    m=ivori();quartz='Granite • quartz'
    x0=18.694*s+.065;y0=21.394
    rot=pi/2
    def pt(a,r,z):return V((x0+s*r*cos(a),y0+r*sin(a),z))
    n=9;pitch=pi/n
    for i in range(n):
        a=-pi+(i+.5)*pitch
        Q=pt(a,3.554,0)
        g.frame(Q,atan2(s*cos(a),-sin(a)))
        w=2*3.554*tan(pitch/2)
        g.box((0,0,.442),(w+.167,.819,.934),quartz)
        for j in range(6):
            z=.904+4.841*j;k=61*i+11*j+abs(s-1)
            h=2.547+.069*((i+j)%2)
            light(g,0.,z+.5*h,w,h,s,k,1)
            light(g,0.,z+h+.5*w,w,w,s,k+7)
            if i%2==0:
                for t in [-1.,1.]:
                    light(g,t*.25*w,z+h+1.25*w,.5*w,w*.507,s,k+4-int(t))
                low=z+h+1.5*w
            else:
                low=z+h+w
            g.box((0,0,(low+z+4.86)*.5),(w+.107,.814,z+4.874-low),m)
            g.box((0,-.384,low+.044),(w+.119,.129,.096),LIT)
        g.lathe(-w*.491,-.271,[(-.08,.206),(.238,.209),(.417,.146),(1.786,.133),(11.081,.121),(24.887,.161),(29.593,.184)],m,9)
        if i%2:
            u=pt(a,4.075,0)
            g.frame(u,atan2(s*cos(a),-sin(a)))
            g.cyl(0,0,0,6.034,.128,quartz,9)
            for j in range(4):
                z=6.015+6.585*j
                g.lathe(0.,0.,[(z-.41,.128),(z-.17,.206),(z,.412),(z+.222,.462)],m,10)
                for l in range(5):light(g,0,z+.611+.824*l,.951,.827,s,j+i,2)
                g.box((0,.029,z+5.426),(.95,.567,2.27),m)
    # Volute behind the stair screen, with solid risers and stone parapet
    # visible through the gaps between the narrow colonnettes.
    g.frame()
    brass=mat('Barana de cargol','755939',.336,.677)
    levels=47
    for i in range(levels*3):
        a=T*i/levels;b=a+T/levels
        z=.107+.163*i
        outer=3.046
        pts=[pt(a,.78,z),pt(a,outer,z),pt(b,outer,z),pt(b,.78,z)]
        g.prism(pts,(0,0,-.238),m)
        g.rod(pt(a,2.973,z+1.),pt(b,2.973,z+1.163),.035,brass,7)
        if i%2:g.rod(pt(a,2.973,z),pt(a,2.973,z+1.),.021,brass,6)
    g.cyl(x0,y0,0,28.,.786,m,19)
    # Two curved flights leading toward the galleries, like long ramps
    # aside the transept piers in the photograph. A broad band of course
    # heights narrows to an articulated edge over faceted soffits.
    for level,base in enumerate((8.733,21.814)):
        def path(a,r,h):return pt(a,r,base+h+(a+pi/2)*.752*s)
        lo=-3.232;hi=-.018
        strip=[];rail=[]
        for j in range(57):
            a=blend(lo,hi,j/56.)
            strip.append([path(a,r,h) for r,h in [(3.707,-.26),(5.141,-.414),(5.263,-.179),(5.451,.291),(5.424,.729),(5.29,.729),(5.171,.242),(3.707,.236)]])
            top=path(a,5.33,1.053);rail.append(top)
            if j%4==0:g.rod(path(a,5.33,.591),top,.027,brass,7)
        g.strip(strip,m)
        g.pipe(rail,.026,brass,8)
        for j in range(0,56,4):
            for i in [-1,0,1]:
                a=blend(lo,hi,(j+1.5+i*.88)/56.)
                g.rod(path(a,3.71,-.842),path(a,4.963,-.26),.146,m,9,.09)
    volta(g,s)
def volta(g,s):
    # Choir floor and parapet on the same datum as the basalt support.
    # The rounded corner is the measured chamfer in tr-2.png.
    stone=ivori()
    rail=mat('Barana de cargol','755939',.336,.677)
    g.frame()
    route=[(11.984,19.438),(12.219,17.269),(13.07,15.54),(14.053,14.273),(15.164,13.934),(17.11,14.137),(19.152,14.227),(21.913,14.022),(23.257,13.601),(26.376,13.677),(28.857,13.077)]
    run=[]
    for i in range(len(route)-1):
        a=V(route[i]);b=V(route[i+1])
        d=(b-a).length
        v1=(b-V(route[max(0,i-1)])).normalized()
        v2=(V(route[min(len(route)-1,i+2)])-a).normalized()
        for k in range(7):
            t=k/7.
            v=v1.lerp(v2,t).normalized()
            p=a.lerp(b,t)
            run.append((p.x,p.y,-v.y,v.x))
    run.append((28.857,13.077,0.,1.))
    lights=mat('Llàntia del cor','fff2d5',.26,.238,8.742)
    rings=[];poles=[]
    for i,(x,y,dx,dy) in enumerate(run):
        def q(d,h):return V((s*(x+d*dx)+.056,y+d*dy,h))
        pier=exp(-((x-15.09)/1.151)**2)+exp(-((x-22.473)/1.413)**2)
        th=1.226+.643*pier-.149*sin(x*.981)
        top=15.517+.325*pier-.181*cos((x-15.317)*1.678)
        pts=[q(d,h) for d,h in [(0,top),(.178,top+.021),(.255,15.021),(3.417,15.009),(3.519,14.321),(.797,top-th-.123),(.452,top-th-.105),(.04,top-.551)]]
        # Bridges between changing directions are mitred at the crest.
        rings.append(pts)
        u=q(.113,top+.344)
        poles.append(u)
        if i%3==0:g.rod(q(.121,top),u,.017,rail,6)
        if i%4==1:
            pp=q(1.176,14.035-.293*pier)
            g.cyl(pp.x,pp.y,pp.z-.08,pp.z+.201,.18,rail,14)
            g.sphere(pp-V((0,0,.076)),(.131,.129,.046),lights,14,6)
    g.strip(rings,stone)
    g.pipe(poles,.026,rail,8)
    # Upper continuation of the shaft, facets gradually turn into the
    # inverted sail rising out of the parapet.
    for x in [15.061,22.54]:
        y=15.175 if x<20 else 14.997
        for j in [0,1]:
            g.frame((.072+x*s,y,0.))
            if x>20 and not j:
                g.lathe(0,0,[(-.124,1.026),(.784,.891),(.987,.736),(12.367,.669),(13.617,.943),(14.108,1.273)],quartz_material(),16)
            if j:
                g.lathe(0.,0.,[(14.826,.891),(15.708,.781),(17.884,.592),(22.41,.438),(23.261,.698),(24.006,.741),(25.117,.534),(28.109,.361)],stone,14)
                for t in circle(6):
                    a=polar(.0,.0,15.137,.379,t)
                    b=polar(.0,.0,23.818,1.213,t)
                    g.rod(a,b,.291,stone,8,.19)
                    g.rod(b,polar(.0,.0,28.826,3.081,t),.186,stone,9,.387)
    g.frame()
def quartz_material():return 'Granite • quartz'

