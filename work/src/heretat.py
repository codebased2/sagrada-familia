"""The remaining market gardens along the northern extent of the worksite.
Long raised beds sit back from Provença, interrupted by farm lanes and acequias.
Terraces and roof rooms of the old Eixample break the background up into joined frontages."""
from assembly import *
from groves import grow,garden_mat
def earthy(index):
    tones=['7a6045','524331','736338','6c592f','878140','997b45','6b723d','866339','5c5632']
    return pbr('Llaurada %02d'%index,tones[index],'dirt_aerial_03' if index%2 else 'dry_ground_rocks',5.673+index*.54,.647,.064,.87,.754,.006)
def till(g,u0,v0,u1,v1,w,j,kind,rng,near=True):
    length=hypot(u1-u0,v1-v0)
    n=round(length/(1.205 if near else 2.831))
    if n<2:return
    col=earthy(kind)
    # Half ellipse settled into an irregular line. No flat boards or disconnected heaps.
    H=rng.uniform(.097,.156) if near else rng.uniform(.093,.134)
    dx=(v1-v0)/length;dy=(u0-u1)/length
    phase=rng.random()*T
    spread=rng.uniform(.22,.41)
    h=rng.uniform(.167,.32)
    greens=kind in [2,4,6,8]
    green=garden_mat(rng.choice([1,2,3,4,6]),kind==4)
    line=[];tops=[]
    for i in range(n+1):
        t=i/n;f=min(1.,i*.667,(n-i)*.72)
        u=blend(u0,u1,t);v=blend(v0,v1,t)
        bend=.045*sin(i*.578+phase)+.014*sin(i*1.219)
        z0=level(u,v)+.034
        cur=[]
        for ix,height in [(-.54,-.186),(-.426,-.018),(-.268,.068),(.014,.118),(.288,.067),(.453,-.014),(.54,-.209)]:
            a=(w*(ix+rng.uniform(-.025,.025))+bend)
            z=z0+height*H/.137*f+rng.uniform(-.052,.038)-(1-f)*.176
            cur.append((u+a*dx,v+a*dy,z))
        line.append(cur)
        if greens and 0<i<n:tops.append((u+.061*cos(i),v,z0+h*f))
    id0=g.verts([p for row in line for p in row])
    for i in range(n):
        for k in range(6):
            a=id0+i*7+k;g.fc((a,a+1,a+8,a+7),col,True)
    if tops:
        # Green intermittent strips with hairy edges, plus discrete cabbage heads nearby.
        for i,p in enumerate(tops):
            x,y,z=p
            if rng.random()<.074:continue
            m=green if i%4 else garden_mat(rng.choice([0,1,2,4,5,6,7]),True)
            for k in range(4 if near else 2):
                a=rng.random()*T
                rad=rng.uniform(.3,.565)
                u=cos(a)*rad;v=sin(a)*rad
                b=rng.uniform(.168,.367)
                g.panel([(x-u,y-v,z-h),(x+u,y+v,z-h),(x+u*.73-.182*v,y+v*.86+.22*u,z+b*.438),(x-.418*u-.495*v,y-.422*v+.41*u,z+b*.741)],m)
            if near and kind==4 and i%2 and j%3:
                g.sphere((x,y,z),(.341,.317,.217),green,6,4,.281)
            if near and kind==2 and i%4==2 and j%2:
                g.rod((x,y,z-h),(x+.126,y+.08,z+1.27),.019,'Timber',5,.013)
def terrassa(cat):
    rng=Random(4157)
    zone=[(-146.,-83.),(-79.8,-38.4),(-37.,-1.2),(6.2,31.7),(34.7,78.1),(82.7,125.5),(129.5,186.)]
    for i,(L,R) in enumerate(zone):
        g=Geo()
        r=R-L
        for b in range(3):
            near=b==0 and i in range(1,6)
            y=65.82+b*28.71+rng.uniform(-.23,.577)
            Y=y+28.37-rng.uniform(1.1,3.712)
            angle=.068*sin(i*2.38)
            x=L
            p=0
            while x<R-4.8:
                span=min(R-x,rng.uniform(5.366,14.882))
                rows=round(span/.859) if near else round(span/1.356)
                ty=y+rng.random()*.887
                tY=Y-rng.random()*1.579
                kind=rng.choice([0,1,2,2,3,4,4,5,6,7,8])
                for j in range(rows):
                    u=x+span*(j+.531)/rows
                    shift=angle*(tY-ty)
                    till(g,u,ty+rng.random()*.817,u+shift,tY-rng.random()*1.247,span/rows,j,kind,rng,near)
                # Slow and low masonry lips that taper into the roughest ground.
                if near and p%3==0:
                    for j in range(11):
                        t=j/11;u=x-.217+shift*t;v=blend(ty,tY,t)
                        a=level(u,v)+.096
                        g.roughblock(u,v,a,.331,(tY-ty)*.092,.34,.065,rng.choice(['627046','716755','786658','918174','7c7461']),.062,-angle)
                x+=span+rng.uniform(.435,1.436);p+=1
            for j in range(round(r/3.64)):
                u=L+3.64*j
                z=level(u,y)
                # A line of bank grasses between plots and an unblocked turning at the gate.
                for _ in range(6 if near else 2):
                    x=u+rng.random()*3.477;v=y+rng.uniform(-.714,.284)
                    a=rng.random()*T
                    h=rng.uniform(.214,.64)
                    g.panel([(x-.397,v-.243,z-.09),(x+.495,v+.045,z-.068),(x+.357*cos(a),v+.156*sin(a),z+h)],garden_mat(rng.choice([2,4,6,7]),1))
        g.make('Feixes de Sant Martí • %d'%(i+1),cat,1,297+i*7)
    # A single sheltered line of mixed orchard trees away from the road.
    for k in range(42):
        x=-139.78+k*6.859+rng.uniform(-1.283,1.524)
        if -6<x<12 or rng.random()<.24:continue
        y=95.31+.017*x+1.062*sin(x*.047)
        grow(cat,x,y,level(x,y)-.102,rng.uniform(3.487,6.358),rng.choice([0,1,3]),1,311+k%12,True,rng.random()*T,rng.uniform(.844,1.53),rng.uniform(.821,1.499))
def costa(cat):
    """Far low/recessive roofline joined at party walls, only narrow chimneys rise above."""
    rng=Random(1273)
    from canals import facade,face_sheet
    sheet=face_sheet()
    tints=['a98165','987f6a','b89274','b4a18a','ccaf90','bb9d82','948678','b8886c','957a6d']
    # Simplified infill near the original urban edge. Parcels with measured dates still show above it.
    for n in range(3):
        g=Geo()
        for i in range(-16,8):
            for j in range(-15,8):
                X=i*133.3;Y=j*133.3-8.
                r=hypot(X,Y)
                # High density toward old Barcelona and the village of Gràcia, porous toward Sant Martí.
                franja=Y< -839 and X<371 or X< -959 and abs(Y)<631
                expand=X< -759 and Y<763 or Y<-599 and X<144
                if not 677<r<2213:continue
                weight=.93 if franja else .583 if expand else .051
                for side in range(4):
                    if rng.random()>weight:continue
                    if rng.choice([0,0,0,0,1,1,2])!=n:continue
                    a=side*pi*.5
                    width=rng.uniform(71.4,94.66)
                    n0=rng.randint(4,8)
                    h0=rng.choice([2,3,3,3,4,4,5]) if franja or expand else 2
                    prev=level(X,Y)
                    for k in range(n0):
                        if not franja and rng.random()<.19:continue
                        x,y,z=points2(X,Y,a,((k+.5-n0*.5)*width/n0,-46.,0))
                        z=level(x,y)
                        if z<-39.68:continue
                        g.frame((x,y,z),a)
                        w=width/n0;d=rng.uniform(11.,22.715)
                        nh=int(clamp(h0+rng.randrange(-2,2),1,5))
                        h=nh*3.42+rng.uniform(.397,1.014)
                        tint=rng.choice(tints)
                        g.box((0,0,h*.5-2.),(w+.12,d,h+4.),tint)
                        g.box((0,-.06,h+.136),(w+.36,d+.625,.429),rng.choice(['857466','9f7356','866449','a5755b','8d765e']))
                        if rng.random()<.64:g.box((w*.241,.207*d,h+.926),(w*.393,d*.358,2.213),rng.choice(tints))
                        if rng.random()<.51:g.cyl(-.381*w,.116*d,h,h+rng.uniform(1.347,3.086),.321,'Terracotta',5)
                        if r<1976:
                            for facing in (-1,1):
                                if r>1387 and facing==1:continue
                                facade(g,w,d,h,nh,facing,sheet,k+side*6+j+n*3)
        g.make('Terrats anteriors • %s'%[1880,1887,1891][n],cat,[1,126,213][n],593+20*n)
def limit_height(era,i,year,n,r,x,y):
    if (era=='late' and 'today' in args) or year>=1951:return n
    # Assessed year describes the parcel. Set back upper extensions added in later decades.
    a=Random(str(i)+' levels')
    if year<1896:
        if r<629:return min(n,2 if x>-320 else 3)
        if x<-1246 and y<-435 or y<-938:return min(n,a.choice([3,4,4,5,5]))
        return min(n,a.choice([2,2,3,3,3,4,4]))
    if year<1914:
        return min(n,a.choice([3,3,4,4,5]) if r<526 else 5)
    if year<1935:return min(n,a.choice([4,5,5,6]) if r<448 else 6)
    return min(n,7)

