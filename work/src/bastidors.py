"""Mobile falsework, steel towers and blockwork at different stages of the nave.
SF897EE7B9F (1996), SF70B2FD5E3, SF9C5E3AC31 (1999), SF4EE607FE4
(2000), SF274210C39 (2004), SF304558022 (2005), SF798EF51B2 (2006)."""
from vidre import *
from instants import *
from farga import patinated
from random import Random
from milieu import pot
from envellit import oak
@lru_cache(None)
def tubes():
    return [mat('Esmalt • òxid de plom','a54b27',.578,.311),
            mat('Esmalt • groc de llimona','dc9427',.557,.228),
            mat('Puntals • gris de fàbrica','79787a',.529,.465),
            mat('Puntals • galvanitzat','9c9a91',.498,.416),
            mat('Puntals • bordeus','7f3527',.521,.287),
            mat('Puntals • aigua','42645c',.553,.377)]
@lru_cache(None)
def board(mode):
    a=[('faig','bb7942'),('pi usat','927153'),('encofrat','d6792c'),('encofrat verd','658a78'),('taca','7f634e')][mode]
    return pbr('Plataforma • '+a[0],a[1],'medieval_wood',2.82,.259,.009,.695,.292,.0008)
def plate(g,x,y,z,L,W,paint,details=True,axis=0):
    # Small ribs around a pressed sheet. The underside catches the light.
    g.box((x,y,z-.031),(L-.008,W-.006,.062),paint,axis)
    if details:
        for s in [-1,1]:
            g.box((x,y+s*(W/2-.013),z-.076),(L-.006,.02,.047),paint,axis)
        for d in [L*-.433,L*.438]:
            g.rod((x+d,y-W*.5,z-.064),(x+d,y+W*.5,z-.064),.016,'Steel',6)
def trek(cat,x,y,height,A,B,end,dx=1.991,dy=2.243,start=0.,near=False,k=0,work=True,platforms=True):
    """Cuplock assemblies leave a working corridor. Toe boards at staffed levels."""
    orange,gold,zinc,light,red,green=tubes()
    rng=Random(31453+round(x*21.311+y*12.))
    line=rng.choice([orange,orange,red,zinc,light,orange,green])
    n=max(2,round(height/2.26));h=height/n
    part=Course('Torres de treball',cat)
    for i in range(n):
        z0=i*h+start
        z1=z0+h
        a=round(blend(A,B,i/(n-1)))
        b=max(a+4,round(end+(n-i-1)*.43))
        if a>=844:continue
        m=line if rng.random()<.88 else rng.choice([light,zinc,orange])
        g=part(a-1,(x,y,z0),0,b+1,0.)
        for s in [-1,1]:
            for t in [-1,1]:
                x1=s*dx/2;y1=t*dy/2
                if i==0:
                    g.box((x1,y1,.036),(.232,.261,.087),zinc)
                    g.cyl(x1,y1,.074,.414,.048,light,8)
                    g.box((x1,y1,.312),(.133,.134,.043),orange)
                    g.rod((x1,y1-.107,.31),(x1,y1+.108,.31),.014,red,6)
                g.cyl(x1,y1,-.009 if i else .311,h+.232,.0357,m,7)
                if near or i==n-1:
                    for dz in [.325,h-.19,h-.293]:
                        g.cyl(x1,y1,dz-.03,dz+.027,.056,light,8)
                        g.box((x1+s*.042,y1,dz),(.057,.126,.047),zinc)
        g=part(a,(x,y,z0),0,b,.0)
        on=(i==n-1 or ((i+k)%4==1 and i<n-2))
        deck=on and platforms
        for s in [-1.,1.]:
            g.rod((-dx*.513,s*dy/2,h-.119),(dx*.513,s*dy/2,h-.119),.033,m,7)
            g.rod((s*dx/2,-dy*.526,h-.173),(s*dx/2,dy*.526,h-.173),.031,m,7)
            t=1 if (i+k+int(s>0))%2 else -1
            g.rod((-t*dx*.5,s*dy*.499,.092),(t*dx*.5,s*dy*.496,h-.18),.024,zinc,6)
            if i%3 or near:
                g.rod((s*dx*.499,-t*dy*.498,.11),(s*dx*.499,t*dy*.498,h-.196),.0247,m,6)
            if near and i%4==0:
                # Hinged ladder and rail sockets.
                g.rod((dx*.5+.206,.197*s,-.157),(dx*.5+.154,.197*s,h-.094),.019,light,6)
        if near and i%4==0:
            for l in range(8):
                g.rod((dx*.5+.206-.007*l,-.199,l*h*.125),(dx*.5+.206-.007*l,.199,l*h*.125),.018,light,6)
        if deck:
            p=part(a+1,(x,y,z1),0,b-1,0.)
            paint=rng.choice([green,light,board(0),board(1),board(1),board(2)])
            for j in range(6):
                plate(p,.0,((j+.5)/6.-.5)*dy,.032,dx,dy/6-.014,paint,near)
            for s in [-1.,1.]:
                for t in [-1.,1.]:
                    if i==n-1:p.cyl(s*dx*.5,t*dy*.5,0,1.133,.031,m,6)
                for d in [.521,1.036]:
                    p.rod((-dx*.511,dy*.5*s,d),(dx*.511,dy*.5*s,d),.026,light,6)
                    p.rod((dx*.5*s,-dy*.511,d),(dx*.5*s,dy*.511,d),.026,m,6)
                p.box((dx*.5*s,.0,.119),(.046,dy,.177),paint)
            if i==n-1:
                for s in [-1.,1.]:
                    p.beam((s*dx*.44,-dy*.621,-.15),(s*dx*.44,dy*.621,-.15),.123,.154,gold)
            if work and b-a>6 and a<841 and (i==n-1 or (near and (i+k)%8==1)):
                j0=rng.randrange(3)
                person=rng.choice([WORK,WORK,WOMAN,'oil-rig-worker'])
                role=['tend','guide','chisel','watch','stone'][rng.randrange(5)]
                p0=(x-.103,y-.242,z1+.033)
                if role in ['tend','chisel','stone']:
                    p.box((.529,-.193,.237),(.524,.682,.414),board(1))
                    p.roughblock(.532,-.216,.604,.576,.414,.315,.018,PAS,.006)
                    p.cyl(.556,.312,.0,.472,.139,zinc,12)
                player(cat,p0,pi*.493,role,person,rng.uniform(1.612,1.821),a+2,min(b-1,a+rng.randint(9,22)),[9,11,14][j0],j0*2)
                if near and b>a+12:
                    pot(p,-.67,.372,.037,.194)
                    p.cyl(.34,.583,.033,.532,.184,orange,12)
    part.build()
def wrap(cat,x,y,w,f,h,n,seed):
    """Shored half-shells advance in turn with the steel cage."""
    orange,gold,zinc,light,red,green=tubes()
    s=-1. if x<0 else 1.
    c=Course('Motlles de doble gir',cat)
    pale=board(2)
    for k in range(4):
        z=n*.1+k*h/4.
        a=round(f+2.38*k)
        b=round(f+4.911+2.119*k)
        for j in range(4):
            shift=.203*j
            g=c(a+shift,(x,y,z),0,b+int(j==2),.0)
            r=w+.127
            u=j*pi/2+.009
            v=u+pi*.5-.016
            g.sector(0.,0.,u,v,r-.088,r,.0,h/4-.02,pale if (k+j+seed)%3 else green,7)
            for ring in [.11,h/4-.139]:
                g.sector(.0,.0,u-.006,v+.006,r-.01,r+.069,ring,ring+.065,zinc,8)
            for l in range(3):
                t=u+l*pi/6.
                g.box((r*cos(t),r*sin(t),h/8),(.129,.066,h/4),orange if l%2 else gold,t)
                for level in [.24,h/4-.279]:
                    g.rod(polar(0,0,level,r-.026,t),polar(0,0,level,r+.128,t),.032,'Steel',6)
    c.build()
def bridge(cat,x0,x1,y,z,a,b,paint=1,rail=True):
    if b<=a+1:return
    g=Geo()
    orange,gold,zinc,light,red,green=tubes()
    L=x1-x0
    for t in range(4):
        plate(g,(x0+x1)/2,y+(t-1.5)*.292,z,L,.287,board(paint),False)
    for s in [-1.,1.]:
        y0=y+.604*s
        g.beam((x0-.113,y0,z-.167),(x1+.113,y0,z-.167),.157,.213,gold)
        if rail:
            for j in range(max(2,round(L/1.752))+1):
                xx=blend(x0,x1,j/max(2,round(L/1.752)))
                g.cyl(xx,y0,z-.247,z+1.111,.029,orange,6)
            for k in [.513,1.059]:
                g.rod((x0,y0,z+k),(x1,y0,z+k),.025,zinc,6)
            g.box(((x0+x1)*.5,y0,z+.101),(L,.052,.19),board(2))
    g.make('Passera de ferrallistes',cat,a,b)
def reinforcement(cat,x,y,z,r,h,a,b,paint=None,k=0):
    steel=paint or patinated('Ferrallat • oxidació')
    g=Geo((x,y,z))
    n=int(round(16*r+9))
    rng=Random(13111+k)
    for i,angle in enumerate(circle(n)):
        ht=h-rng.uniform(0.,.281)
        p=polar(0,0,0,r,angle);q=polar(0,0,ht,r,angle)
        g.rod(p,q,.029 if r>1 else .021,steel,5)
    for j in range(int(h/.267)):
        g.hoop(0,0,j*.267,r,.017,steel,n,4)
    return g.make('Ferrallat vertical',cat,a,b)
def pilars(cat):
    rng=Random(697)
    orange,gold,zinc,light,red,green=tubes()
    for s in [-1,1]:
        for j,y in enumerate([-45.,-37.5,-30.,-22.5,-15.,-7.5,7.5,15.]):
            for u in [7.5,15.]:
                if j in [4,7] and u==15.:continue
                n=(6 if u==15. else 8) if j<4 else (12 if j in (5,6) and u==7.5 else 10)
                x=u*s
                at=fust(j,u,s)
                h=n*1.75
                wrap(cat,x,y,n*.0875,at,h,n,j)
                # First the socket is formed into the slab, then threaded bars project.
                footing=round(at-5.)
                g=Geo((x,y,.0))
                g.cyl(0,0,-.14,.086,n*.179,'Mortar',n*2,n*.171)
                for b in circle(n*2):
                    g.cyl(n*.147*cos(b),n*.147*sin(b),.065,.149,.033,'Steel',6)
                g.make('Sabata de pilar',cat,footing)
                reinforcement(cat,x,y,.072,n*.074,h*.207+1.833,footing+1,round(at+3),k=j)
                if j<4:
                    # One shoring tower for two column limbs. The interior
                    # corridor is left open on the temporary work floor.
                    alt=27.12 if u==15. else (29.167 if j%2 else 31.617)
                    end=volta(j,s,0)+(6.7 if u==15. else 14.653)
                    offset=1.914 if u==15. else 1.822
                    trek(cat,x+s*offset,y-.14,alt,at-1.21,at+16,end,2.065,3.166,near=u==7.5,k=j,work=True)
                    if u==7.5:
                        if j!=0 or s<0:
                            trek(cat,x-s*2.614,y+1.995,40.646,at+4.6,at+30.246,volta(j+1,s,2)+5.163,2.061,2.127,near=True,k=j+1,work=True)
                        bridge(cat,min(x,x-s*2.684)-.504,max(x,x-s*2.684)+.504,y+1.461,16.817,round(at+13),round(end-1),2)
                    if j<3:
                        trek(cat,x+s*1.949,y+3.69,25.133,at+2.81,at+19.12,end+2,2.39,3.453,k=1,work=False)
                elif j<=6:
                    # Multiple independent decks at the rising crossing.
                    wall=(j in [5,6] and u==7.5)
                    top=52.141 if wall else 39.413
                    dx=2.416 if wall else 2.163
                    dz=top/(25 if wall else 18)
                    E=round(837+(s>0)+(j==6)) if wall else 827+j
                    trek(cat,x+s*2.211,y,top,at-4,at+25,E,dx,2.814,k=j,near=True)
                    yy=y+(1 if y>0 else -1)*2.627
                    trek(cat,x,yy,top-dz,at-3,at+25,E-2,2.771,2.101,k=j+2,work=wall,near=False)
                    if wall:
                        trek(cat,x-s*2.121,y,37.141,at+1,at+16,E-7,1.891,2.131,k=j,work=False)
                    if wall and j==6:
                        for i in range(2):
                            z0=32.316+i*8.381
                            x0=abs(x)-2.104 if not i else abs(x)-1.371
                            a0=round(at+16+4*i)
                            if s<0:
                                bridge(cat,-x0,x0,y+1.373,z0,a0,E-4+i,2+i)
                                transit(cat,(-x0+.283,y+1.342,z0+.003),(x0-.36,y+1.329,z0+.006),a0+1,E-6+i,WORK if i else WOMAN,1.681,period=10)
                else:
                    trek(cat,x+s*2.073,y+.014,46.96,at-2,at+21,842,2.11,2.661,near=True,k=j)
    for s in [-1,1]:
        for j in range(5):
            x=22.604*s;y=NAVE_Y[j]
            side=round(lateral(s,j))
            scaffold(cat,(x+s*2.562,y,.0),-pi*.5*s,7.477,15.891,side-2,side+12,side+19,2.26,True,j%2==0,False)
            scaffold(cat,(x+s*2.527,y,.0),-pi*.5*s,7.482,31.891,732+2*j+s,752+j*2+s,766+2*j+s,2.29,True,j%3==1,False)

