"""Shaft access and tag line contact for the 2021 Mary assembly."""
from cimboris import *
from muntadors import crew,keep,posed
from tetramorf import protective
from viatge import off,pickup
from random import Random
from muntatge import batch
from performance import play
Z=V((0.,0.,1.))
def contact(p,a):
    trajectory=pickup(p,a)
    for s in [-1.,1.]:
        def solve(palm,seed,root):
            # Hook eye at the top corner of the HEB. Keep the glazed bed
            # clear of the twist in the line as it follows the wearer's palm.
            frames=list(range(1029,1051))
            c=[]
            t1=1048 if s<0 else 1049
            for f in frames:
                t=f
                x,y,z,an=[prop(t,[(k[0],k[i]) for k in trajectory]) for i in [1,2,3,4]]
                eye=off((x,y,z),an,s*1.432,-.084,-2.616)
                left=off(p,a,-1.,.0,.0)-V(p)
                rear=off(p,a,.0,1.,.0)-V(p)
                shift=1. if s<0. else .641
                sag=.078+.056*(palm[f]-eye).length+.181*ease((f-1042)*.6)
                t=ease((f-t1+1.)/2.186)
                target=palm[f].lerp(eye-Z*(1.594+.073*shift)+left*s*.023+rear*.147,t)
                def pose(v):
                    win=sin(pi*v)
                    # Smooth against gravity, no drift between the glove and the cut end.
                    return eye.lerp(target,v)+win*(Z*-sag+rear*(.033+.169*t*sin(v*3.324+t*.51))+left*s*(-.097+sin(f*.322+v)*.093))
                seq=[pose(j/24) for j in range(25)]
                g=Geo()
                g.pipe(seq,.019,'Rope',6)
                g.rod(eye,seq[2],.029,'rope',7)
                q=target-(Z*.414+rear*.092)
                g.pipe([target.lerp(q,v)+left*.084*sin(v*3.1415) for v in np.linspace(.0,1.,9)],.019,'Rope',6)
                for h in (-.017,.026):
                    g.rod(q+Z*h,q+Z*(h+.042),.032,'rope',6)
                c.append(g.v)
            tri=np.array([(r[0],r[j],r[j+1]) for r in g.f for j in range(1,len(r)-1)],dtype='i')
            made=posed('Maniobra • guia '+str(s),np.array(c),tri,None,None,frames[0],
                mat('Corda • burell '+str(s),'7a4523' if s>0 else 'ad6f3d',.748))
            keep(made,OBRES);show(made,frames[0],1051)
        angle=a-1.431*s
        h=1.792 if s>0 else 1.698
        i=11 if s>0 else 15
        role='lift' if s>0 else 'hammer'
        crew(off(p,a,2.001*s,.169,.043),angle,role,h,1029,1051,i,('rhand' if s>0 else 'lhand',solve))
def shaft(first,last):
    if first>1088 or last<1075:return
    rng=Random(1412)
    zinc,red,green,rail,tarp,white=batch()
    g=Geo()
    # Fix an access cradle into the shoulders of the lantern. Bracing
    # installed first, staging and outer bales follow in teams of three.
    fabric=protective()
    base=V((*XY['M'],115.711))
    tau=pi/3
    for j in range(6):
        for i in range(3):
            first0=1070+int(i*.547+j*.439)
            last0=1118-int(j*.543)-int(i==2)
            g=Geo(base)
            b=Geo(base)
            for k in range(4):
                h=j*1.916-.044
                a=(k+4*i)*pi/6.
                def pt(u,d=0.,v=0.):return V(polar(.0,.0,h+v,3.619+d,a+u*pi/6))
                for u in [.0,1.]:
                    g.rod(pt(u,.0,-.04),pt(u,.0,2.056),.032,zinc,8)
                    g.rod(pt(u,.0,-.011),pt(u,-1.427,-.51),.031,rail,6)
                    g.rod(pt(u,.0,.061),pt(u,-1.123,.072),.041,zinc,7)
                for v in [.062,.539,1.141]:
                    g.rod(pt(.0,.0,v),pt(1.,.0,v),.022,rail,7)
                g.rod(pt(.0,.0,.0),pt(1.,.0,1.916),.018,zinc,6)
                if k!=0 or j%2:
                    for l in range(4):
                        u=-(l+.5)*.281
                        g.beam(pt(.0,u,.011),pt(1.,u,.011),.294,.061,zinc if l<2 else rail)
                    g.beam(pt(.0,.0,.09),pt(1.,.0,.09),.096,.144,rng.choice([red,tarp,zinc,green]))
                    b.panel([pt(.0,.042),pt(1.,.042),pt(1.,.042,1.671),pt(.0,.042,1.671)],fabric)
                if j in (2,3,4) and (k+3*i+2*j)%5==0 and first0<last0-1:
                    p=base+pt(.574,-.634,.049)
                    play(OBRES,p,a-pi/2.,rng.choice(['whammer','vsignal','wduck','wlook']),1.742,first0,last0,first0-1.,8.111)
            g.make('Bastida • trencadís',OBRES,first0,last0)
            b.make('Xarxa • trencadís',OBRES,first0+.616,last0)

