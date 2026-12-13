"""The cart road continues into the old boundary hedges.
The secondary paths and the exact crops are an interpretation of the early photographs."""
from assembly import *
from groves import grow
def face_sheet():
    return image_mat('Balconies • local elevation',BASE/'photography/raw/61900330.jpg',.74,sat=.84,value=.81)
def facade(g,w,d,h,nh,side,sheet,n):
    # Paired openings and cast shadows broken by actual projections.
    ax=[(70,190),(199,344),(355,496),(509,665),(675,832),(844,1018)]
    u,v=ax[n%6]
    top=1-562/683
    a=(h-.64)/nh
    span=max(1,round(w/13.))
    for row in range(0,nh,3):
        z0=row*a+.18;z1=z0+a*min(nh-row,3)
        y=side*(d*.5+.071)
        for k in range(span):
            x0=w*(-.5+k/span);x1=x0+w/span
            mid=top-min(3,nh-row)*.0567
            g.panel([(x0,y,z0),(x1,y,z0),(x1,y,z1),(x0,y,z1)],sheet,[(u/1030,mid),(v/1030,mid),(v/1030,top),(u/1030,top)])
    if n%4!=1:
        g.box((0,side*d*.5,h-.37),(w+.27,1.05,.317),'b6987c')
        for i in range(1,nh):
            g.box((.082*w,side*(d*.5+.34),a*i+.17),(.654*w,.783,.21),'b3a28e')
def cartway(g,ps,w,rng,borders,near=False):
    steps=[]
    for u,v in zip(ps,ps[1:]):
        n=int(hypot(u[0]-v[0],u[1]-v[1])/(1.946 if near else 5.178))+1
        for j in range(n):steps.append((blend(u[0],v[0],j/n),blend(u[1],v[1],j/n)))
    steps.append(ps[-1]);L=len(steps)
    base=pbr('Drecera seca','9f896d','dry_ground_rocks',8.251,.641,.032,.869,.623,.004)
    edgecol=pbr('Drecera • marges','897658','dirt_aerial_03',5.47,.753,.061,.9,.686,.004)
    prev=None;angles=[]
    for k,(x,y) in enumerate(steps):
        a=steps[max(0,k-1)];b=steps[min(L-1,k+1)]
        ang=atan2(b[1]-a[1],b[0]-a[0])
        sx,sy=-sin(ang),cos(ang)
        off=(.477*sin(.196*k)+.166*sin(.286*k+.963))*(1 if not near else .421)
        r=w*(.477+.045*cos(k*.33)+.042*sin(k*.143))
        def tr(d,h):
            u=x+(d+off)*sx;v=y+(d+off)*sy
            return (u,v,level(u,v)+h)
        t=.106 if near else .152
        f=[tr(-r-rng.uniform(.13,1.48),-.083),tr(-r,t*.77),tr(-.844,t),tr(.816,t),tr(r,t*.82),tr(r+rng.uniform(.14,1.527),-.085)]
        if prev:
            for j in range(5):
                dust=base if j in (1,2,3) else edgecol
                g.panel([prev[j],f[j],f[j+1],prev[j+1]],dust,smooth=True)
            if near:
                for j in (2,3):g.rod(prev[j],f[j],.045,'Loam',5)
        prev=f
        if not borders:continue
        for j in [-1,1]:
            if rng.random()>.4:continue
            u,v,z=tr((r+rng.uniform(.424,1.147))*j,.081)
            for i in range(8 if near else 3):
                p,r0=rng.uniform(-.847,.865),rng.uniform(-.477,.48)
                d=rng.uniform(.131,.73)
                g.sphere((u+p,v+r0,z-.073),(.944*d,d,d*.672),rng.choice(['716342','8a7541','7d734d','685333','535329','646342']),6,3,.48,rng.random()*T)
def marginal(cat):
    rng=Random(19265)
    g=Geo()
    cartway(g,[(-927,42),(-533,48),(-379,54),(-272,56.2),(-219,57.3),(-166,58.6),(-141,59.41),(-121,59.62)],6.346,rng,True,True)
    cartway(g,[(119,59.11),(146,58.47),(211,58.92),(278,51.),(382,46.),(556,36.7)],6.9,rng,True,True)
    # Sardenya runs through orchard tracts at first, connected to the larger Eixample.
    cartway(g,[(-73.,61.),(-71,-11),(-71.63,-66.5),(-78,-214),(-86,-397),(-99.27,-833)],4.93,rng,True,True)
    cartway(g,[(73,64),(73,25),(74,-29),(74,-68),(76,-156),(86,-317)],4.68,rng,True,True)
    cartway(g,[(-816,-85),(-364,-71),(-192,-70),(-76,-67),(79,-67),(211,-68),(393,-74)],5.48,rng,True,True)
    cartway(g,[(-714,-407),(-567,-323),(-319,-213),(-163,-143),(-86,-86),(-72,-71)],3.3,rng,True)
    cartway(g,[(-811,201),(-543,204),(-423,181),(-304,154),(-262,68),(-202,-54),(-165,-138)],3.1,rng,True)
    cartway(g,[(-190,435),(-207,252),(-202,57),(-200,-245),(-217,-644)],4.19,rng,True)
    g.make('Camins • Sant Martí de Provençals',cat,1,321)
    for j in range(4):
        g=Geo()
        for i in range(72):
            x=rng.uniform(-794,341);y=rng.uniform(-647,223)
            if x>-138 and y>-103 or hypot(x,y)<163:continue
            w=rng.uniform(28,114);a=rng.choice([.031,.672,.03,1.589,1.44,1.51])+rng.uniform(-.124,.161)
            n=round(w/3.5)
            if rng.random()<.28:
                cartway(g,[(x,y),(x+w*cos(a),y+w*sin(a))],2.35,rng,True)
            else:
                tint=rng.choice(['997555','977f68','716246','8d7e67'])
                for m in range(n):
                    u=x+3.5*m*cos(a);v=y+3.5*m*sin(a);z=level(u,v)
                    g.box((u,v,z+.153),(3.73,.384,1.365),tint,a)
                    if (m+i)%7==1:
                        g.sphere((u+.872,v+.556,z+.344),(1.342,1.126,.946),rng.choice(['575029','646342','91804a']),7,4,.517)
                    if rng.random()<.087 and hypot(u,v)>186:
                        grow(cat,u-1.13,v-.43,z-.104,rng.uniform(3.97,8.851),rng.choice([0,2,3,4]),1,308+14*j,True,a+m*1.623)
                if rng.random()<.517:
                    for row in range(rng.randrange(3,12)):
                        l0=1.01*row+.67
                        ca,sa=cos(a),sin(a)
                        col=rng.choice(['766437','716538','6f6341','6e673f'])
                        for m in range(0,n-1,3):
                            xx=x+(m*3.5)*ca-l0*sa
                            yy=y+(m*3.5)*sa+l0*ca
                            zz=level(xx,yy)
                            dx,dy=min(3,n-m-1)*3.5*ca,min(3,n-m-1)*3.5*sa
                            g.rod((xx,yy,zz+.183),(xx+dx,yy+dy,level(xx+dx,yy+dy)+.183),.291,col,5)
        g.make('Horts i recs • %02d'%j,cat,1,307+14*j)

