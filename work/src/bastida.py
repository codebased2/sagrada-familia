"""Temporary works on the Glory forecourt. Adjustable steel shore towers
under concrete beams, coffer decks, perimeter mesh, trailing dismantling
crews. The phase order is illustrative, scaled to the projected portico.
"""
from gloria import *
from performance import play
from eixos import roadbase
def strips(g,cat):
    # Intact components in the rough concrete elevation. Sort by elevation,
    # then walk along the street toward the apse side. Retain the centre
    # until the coffering of the first reverse walls can carry it.
    root=list(range(len(g.v)))
    def find(x):
        while root[x]!=x:
            root[x]=root[root[x]];x=root[x]
        return x
    for f in g.f:
        k=find(f[0])
        for j in f[1:]:root[find(j)]=k
    parts={}
    for i,p in enumerate(g.v):parts.setdefault(find(i),[]).append(p)
    def last(arr):
        a=np.array(arr);x,y,z=a.mean(axis=0)
        width=a[:,0].max()-a[:,0].min()
        if width>24:return 1322
        return 1314+min(6,max(0,round(3.634-(z-22.)*.135-x*.089)))
    times={i:last(arr) for i,arr in parts.items()}
    mats=list(g.mi)
    batches={};indices={}
    for i,face in enumerate(g.f):
        f=times[find(face[0])]
        rec=batches.setdefault(f,Geo())
        take=[]
        for v in face:
            if v not in indices:
                indices[v]=len(rec.v)
                rec.v.append(g.v[v])
            take.append(indices[v])
        rec.fc(tuple(take),mats[g.ms[i]],g.sm[i],g.uv.get(i))
    for t,part in sorted(batches.items()):
        part.make('Tancament • retirada %d'%t,cat,None,t)

def falsework():
    zinc,red,green,rail,tarp,white=batch()
    grey=mat('Sopanda • passador','807268',.416,.593)
    timber=mat('Sopanda • travesser','a07240',.639,.067)
    orange=mat('Encofrat • capçal','f3a626',.583,.114)
    net=protective()
    rng=Random(61064)
    # Two lines of screw-jack heads and stringers standing on the forecourt.
    for i in range(11):
        x=(i-5)*4.071
        f0=1312+i//3;end=1334-(i//2)
        g=Geo((x,.0,.0))
        for j,y in enumerate([-60.614,-62.717,-65.031,-66.957]):
            z=roadbase(x,y)
            for a in [-.853,.853]:
                g.box((a,y,z+.076),(.68,.521,.326),grey)
                g.cyl(a,y,z-.029,2.479,.097,red if i%4 else zinc,8,.061)
                g.cyl(a,y,1.929,2.552,.054,grey,7)
                g.box((a,y,2.476),(.261,.291,.116),orange)
                g.rod((a,y,z+.212),(-a,y,2.26),.047,rail,6)
                if j<3:
                    g.beam((a,y,1.214),(a,y-2.244,1.214),.073,.066,zinc)
            g.box((.0,y,2.619),(4.161,.293,.217),timber)
        g.make('Sopandes • Mur volat',CG,f0,end)
    # Temporary work deck in front of the concrete wall. Workers can
    # cross from the tower platforms over the new narthex without hovering.
    for j in range(10):
        x=(j-4.5)*4.21
        for u in range(2):
            rear=(u==0)
            y=-60.35 if rear else -68.331
            ht=(18 if abs(x)<9. else 13) if rear else (13 if abs(x)<9. else 10)
            floor=.0 if rear else roadbase(x,y)+.057
            for k in range(ht):
                step=2.527
                z=floor+k*step
                a=(1308 if rear else 1316)+int((k+1)*.396+j*.279)
                b=round((1315 if rear else 1330)+(ht-k)*(.473 if rear else .521)+(9-j)*.231)
                b=max(a+2,b)
                g=Geo((x,y,z))
                def post(xx,yy,h):return V((xx,yy,h))
                for t in [-.836,.836]:
                    for w in [-2.103,.0,2.103]:
                        g.cyl(w,t,-.063,step+.093,.046,zinc,7)
                        if k==0:
                            g.box((w,t,-.078),(.374,.364,.336),grey)
                            g.cyl(w,t,-.71,.121,.071,rail,7)
                    for H in [.179,1.031,step-.091]:
                        g.rod((-2.11,t,H),(2.11,t,H),.029,rail,6)
                    if (j+k)%3!=1:
                        s=1 if (j+2*k)%3 else -1
                        g.rod((-2.103*s,t,.079),(2.103*s,t,step),.036,zinc,6)
                for w in (-2.103,.0,2.103):
                    g.beam((w,-.947,.0),(w,1.073,.0),.061,.111,zinc)
                    if k%2==1:
                        s=2.47 if rear else 4.91
                        g.rod((w,.835,.0),(w,s,1.427),.061,grey,7)
                for m in [-.591,-.284,.013,.321,.625]:
                    g.box((.0,m,.057),(4.193,.289,.114),zinc if m>.0 else timber)
                g.box((.0,-.913,.144),(4.223,.071,.233),rng.choice([red,white,orange,white,rail]))
                g.make('Bastida • Mallorca • cos',CG,a,b)
                if k>1 and rng.random()<.742:
                    for p in [-1,0,1]:
                        p1,p2=(p-.5)*1.41,(p+.5)*1.41
                        d=-.877-.03*rng.random()
                        h=step-.104
                        g=Geo((x,y,z))
                        g.panel([(p1,d,.174),(p2,d,.174),(p2,d,h),(p1,d,h)],net)
                        g.make('Bastida • Mallorca • malla',CG,a,b-1)
                if b-a>=5 and k%4==1 and (j+k+u)%5 in (1,2):
                    role=rng.choice(['wduck','vlook','vsignal','vhammer'])
                    play(CG,(x-.72,y+.217,z+.119),rng.uniform(-.481,.551),role,1.731+sin(j+k)*.078,a+1,b-1,phase=rng.uniform(.0,13.),duration=14.891,loop=True)
    # Timber centring under the fan vaults is struck bay by bay from right.
    for k,(x,X) in enumerate(zip(COLUMNS,COLUMNS[1:])):
        g=Geo()
        h=FRONT[abs(k-3)][1]+1.153
        for w in [x+.937,(x+X)*.5,X-.937]:
            for j in range(4):
                y=-63.868+1.537*j
                z=blend(h,27.622,j*.304)
                g.cyl(w,y,3.163,z-.313,.089,rng.choice([grey,red,rail]),8)
                g.box((w,y,z-.295),(.318,1.871,.213),orange)
                for f in range(1,int((z-3.)/2.5)):
                    r=DECK+f*2.511
                    g.beam((w,y,r),(w,y+1.54,r+1.631),.078,.064,zinc)
                    g.rod((x+.937,y,r),(X-.937,y,r),.051,zinc,6)
        g.make('Cindri • nervadures',CG,1321+int(.367*k),1331+int(.5*(6-k)))

