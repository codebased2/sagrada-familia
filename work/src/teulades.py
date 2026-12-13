"""Workshops on the enclosure. Slight variations in lime, terracotta,
small zinc gutters, timber fascias and corbelled ends, inset side panes.
The repetitive tiles are laid as shallow channels on a weathered bed."""
from common import *
from random import Random
@lru_cache(None)
def local():
    tile=[pbr('Tova · aigües '+str(i),col,'clay_plaster',2.427+.253*i,.311,.005,.798,.576,.001)
        for i,col in enumerate(['93523c','905240','8d5235','ac7153','8a5643','875743','925442','994835','a96a52','824a37','743d2f'])]
    lime=[pbr('Morter • les casetes '+str(i),col,'clay_plaster',2.773+.482*i,.416,.031,.871,.738,.001)
        for i,col in enumerate(['c4a685','b09879','b5a089','c1a28b','b5937f'])]
    brick=[pbr('Rajola de costat '+str(i),col,'brick_wall_001',2.863,.767,.034,.841,.676,.002)
        for i,col in enumerate(['844f39','ae7258','87533b','9a6851'])]
    matz=pbr('Canals • zinc plegat','76665a','rusty_metal',1.723,.427,.006,.632,.396,.002,.377)
    pine=pbr('Taulons del recinte','685040','weathered_brown_planks',3.748,.747,.004,.682,.621,.001)
    return tile,lime,brick,matz,pine
def roof(g,w,d,h,x,y,rot,work):
    g.frame((x,y,0),rot)
    tile,lime,brick,zinc,pine=local()
    r=Random(round(1966.114*x+62.548*y))
    base=r.choice(lime)
    endwall=r.choice(brick)
    g.box((0,d/2,h/2),(w,.26,h),base)
    # Seven or eight different warm colours in aggregate. Cool flakes under lichen.
    n=ceil((w+.723)/.223);kmax=ceil((d*.5+.55)/.491)
    near=abs(x)>22.
    for s in [-1.,1.]:
        g.box((w/2*s,0,h/2),(.19,d,h),endwall)
        g.panel([(s*w/2,-d/2,h-.005),(s*w/2,d/2,h-.005),(s*w/2,0,h+1.428)],base)
        front=s*(d*.5+.463)
        g.beam((0,0,h+1.42),(0,front,h),w+.75,.19,r.choice(tile[1:5]))
        g.beam((-.5*w-.356,front,h-.055),(.5*w+.351,front,h-.055),.193,.256,pine)
        g.rod((-.5*w-.323,front+.104*s,h+.064),(.5*w+.3,front+.104*s,h+.076),.089,zinc,9)
        for t in [-1.,1.]:
            xx=(.5*w-.173)*t
            yy=s*(d/2+.235)
            g.pipe([(xx,front+.114*s,h+.066),(xx,front+.108*s,h-.119),(xx,yy,h-.397),(xx,yy,.462),(xx,yy+s*.174,.171)],.067,zinc,8)
            for zz in [.536,1.633,h-.774]:
                g.box((xx,yy,zz),(.156,.171,.046),zinc)
            g.box((.5*w*t,yy-.221*s,h*.5),(.443,.27,h+.05),r.choice(brick))
        # Capped hollow clay units sitting onto the pan tiles with natural jog.
        for j in range(n):
            xx=(j+.5)*(w+.72)/n-w*.5-.36
            bias=.61*sin(j*.466)+.747*cos(j*.213)
            if j%4==1:g.beam((xx,front,h-.143),(xx,front-s*.787,h-.048),.097,.146,pine)
            for k in range(kmax):
                q=k/kmax;v=(k+1.024)/kmax
                flake=sin(11.*v+2.361*sin(j*.427))*.91+bias+.904*cos(v*3.24-j*.187)
                j1=max(0,min(len(tile)-1,int(r.gauss(4.7,1.9)+flake)))
                height=h+1.555+.009*cos(j*1.87)+r.uniform(-.004,.003)
                tip=v*front
                if k==kmax-1:tip+=s*r.uniform(-.033,.029)
                if r.random()>.012:
                    g.rod((xx,q*front,height-q*1.398),(xx+r.uniform(-.011,.011),tip,height-v*1.398),.078,tile[j1],7 if near else 5,.098)
        # Side openings below the horizontal lintel. Small panes of different exposure.
        g.box((w*.5*s,0,.374),(.241,d+.033,.748),r.choice(brick))
        g.box((w*.5*s,0,.744),(.268,d+.077,.074),base)
        nside=round(d/4.) if work and d>4.41 else 1
        for j in range(nside):
            cy=d*((j+.5)/nside-.5)
            W=min(1.603,d/nside*.48);H=min(1.38,.341*h);z=h*.641
            xx=(w*.5+.11)*s
            g.box((xx,cy,z),(.041,W,H),'282729')
            g.box((xx+.019*s,cy,z+.055),(.034,W-.14,H-.143),r.choice(['363634','41413c','4b4b43','46433b']))
            g.box((xx+s*.086,cy,z-.51*H),(.295,W+.283,.159),base)
            g.box((xx+s*.063,cy,z+.492*H),(.246,W+.347,.213),base)
            for k in range(5):
                y0=cy+(k-2)*W*.24
                g.box((xx+s*.071,y0,z),(.063,.042 if k%2 else .089,H),pine)
            g.box((xx+s*.081,cy,z+.063),(.068,W,.061),pine)
            if j%2 or (x>0 and s>0):
                for side in [-1.,1.]:
                    xsh=xx+s*.146
                    yw=cy+side*W*.746
                    g.box((xsh,yw,z),(.083,.454*W,H),r.choice(['625744','544e41','49493b','57523e']))
                    for k in [-1.,1.]:g.box((xsh+.074*s,yw,z+k*.361*H),(.033,.473*W,.082),pine)
        for side in [-1,1]:
            g.beam((s*(w*.5+.099),0,h+1.418),(s*(w*.5+.099),side*(d*.5+.416),h-.018),.194,.239,pine)
        # Slatted cross-vent over the ridge tie.
        if d>3.:
            xx=(w*.5+.026)*s
            g.box((xx,0.,h+.391),(.067,1.074,.436),'342e29')
            for z in [.237,.351,.455,.561]:
                g.box((xx+s*.043,0.,h+z),(.088,1.084,.047),pine)
    # Lapped ridge units, lead apron, flue and rain cowl.
    for j in range(round(w/.384)+2):
        u=-w/2-.411+.384*j
        g.rod((u,0,h+1.556),(u+.389,0,h+1.566),.174,r.choice(tile),9,.212)
    x1=w*r.uniform(-.23,.326);y1=-.181*d
    g.box((x1,y1,h+1.514),(.533,.61,1.947),endwall)
    g.box((x1,y1,h+2.472),(.722,.792,.16),base)
    g.cyl(x1,y1,h+2.482,h+2.893,.202,tile[0],10,.17)
    g.cyl(x1,y1,h+2.848,h+2.936,.236,tile[8],10)
    g.cyl(x1,y1,h+2.933,h+2.944,.165,'Recess',10)
    if work:
        g.box((0,d*.502-.139,.834),(w-.03,.081,1.733),pine)
        for j in range(5):
            u=w*.433*(j/2-1)
            g.beam((u,d*.489,h-.053),(u,-d*.5,h-.086),.161,.196,pine)
        for t in range(7):
            p=blend(-w/2,w/2,(t+.5)/7)
            rel=r.uniform(-.094,.126)
            for l in range(5):
                g.box((p,d*.331,.114+.216*l),(w*.115,d*.178,.187),r.choice([pine,tile[4],base]),rel)
    return base
def blinds(g,x,z0,z1,w,rng,close):
    # Lightweight geometry in front of older detached elevations.
    tint=rng.choice(['595746','634e3c','63594d','5a5b44','535747','7c6145','6a6556'])
    curt=rng.choice(['a39b87','b5aa95','ad9c80','907f65','7c766a','7f7a67'])
    h=z1-z0
    g.box((x,-.076,z1+.031),(w+.219,.221,.137),'b7a28a')
    if rng.random()<.577:
        L=(.128+.642*rng.random())*h
        g.box((x,-.087,z1-L/2),(w-.034,.073,L),tint)
        g.box((x,-.147,z1-L),(w+.086,.092,.126),'776043')
    elif rng.random()<.648:
        s=rng.choice([-1,1])
        for t in [s,-s]:
            g.box((x+.485*w*t,-.081,z0+h*.49),(w*.079,.089,h),tint)
        g.box((x+s*.276*w,-.071,z0+h*.526),(w*.354,.056,h*.926),curt)
        if close:g.box((x,-.09,z0+h*.504),(.061,.062,h),tint)
    if close:
        g.box((x,-.114,z0-.082),(w+.264,.217,.172),'c7af92')
        if rng.random()<.261:
            for t in [-1,1]:
                g.box((x+.731*w*t,-.168,z0+h*.485),(w*.421,.111,h*1.066),tint)

