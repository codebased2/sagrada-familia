"""Stone poundings. Close sleepers use one of five scanned individual
pebbles. Smaller chips share worn rounded profiles with occasional broken
edges, not inward-facing faces. All radii in metres."""
from common import *
from scanned import prop_group
from random import Random
def pebbles(cat):
    parts=prop_group('namaqualand_stones_01')[0]
    out=[]
    for o in sorted(parts.objects,key=lambda ob:ob.name):
        v=np.empty(len(o.data.vertices)*3,'f');o.data.vertices.foreach_get('co',v)
        v=v.reshape(-1,3).astype('d')
        m=np.asarray(o.matrix_world)
        v=v@m[:3,:3].T+m[:3,3]
        v-=.5*(v.min(0)+v.max(0))
        size=np.ptp(v,axis=0)
        v/=max(size)*.5
        me=o.data.copy();me.name='Fragment • '+o.name
        me.vertices.foreach_set('co',np.ascontiguousarray(v,dtype='f').ravel())
        me.update()
        out.append(me)
    return out
def stones(g,cat,rng):
    fragments=pebbles(cat)
    h=Random(16771215)
    tones=[pbr('Graveta '+str(i),col,'rock_face_03' if i%2 else 'sandstone_cracks',.294+.031*i,.411,.00276,.775,.535,.00057)
       for i,col in enumerate(['857463','8a745f','907767','c0a786','917761','997866','836957','a28161','514d42','4e423c'])]
    count=0
    # Avoid coincident larger fragments at the working end of the track.
    taken={}
    for i in range(6932):
        x=46.576+rng.gauss(0,.749);y=rng.uniform(-29.36,-15.41)
        r=rng.uniform(.008,.056)*(1. if i%6 else 1.537)
        rng.randrange(6)
        angle=rng.random()*T
        # The project-wide stream for the rest of the yard remains aligned.
        for j in range(105):R.random()
        close=(46.953<x<48.561 and -26.979<y<-22.185)
        rail=min(abs(x-46.576+k*.402) for k in (-1,1))
        wood=abs((y+28.615+.336)%.672-.336)
        if rail<.071 or (wood<.12 and abs(x-46.576)<.663):continue
        if close and r>.024:
            ij=(floor(x/.104),floor(y/.104))
            floorz=.0
            for dx in [-1,0,1]:
                for dy in [-1,0,1]:
                    for xx,yy,zz,r0 in taken.get((ij[0]+dx,ij[1]+dy),()):
                        d=(xx-x)**2+(yy-y)**2
                        if d<((r+r0)*.743)**2:
                            floorz=max(floorz,zz+.637*sqrt(max(.0,(r+r0)**2-d)))
            if floorz>.047:r*=.391
            else:
                me=h.choice(fragments)
                ob=obj('Graveta • el carril %03d'%count,me,cat)
                ob.rotation_euler=(h.uniform(-.49,.49),h.uniform(-.44,.44),angle)
                ob.scale=(r*h.uniform(.92,1.316),r*h.uniform(.826,1.198),r*h.uniform(.829,1.187))
                ob.location=(x,y,-.017+r*.378+floorz)
                show(ob,264,335)
                taken.setdefault(ij,[]).append((x,y,floorz,r))
                count+=1;continue
        a=h.uniform(.791,1.476);b=h.uniform(.517,1.09);c=h.uniform(.531,.976)
        n=7 if r<.027 else 9
        basis=[(u+.153*sin(2*u+.45)+h.uniform(-.068,.068),h.uniform(.815,1.153)) for u in circle(n)]
        sh=h.uniform(-.327,.327);sx=h.uniform(-.182,.182)
        def local(u,t):
            k,t0=basis[u]
            rr,z=t
            return (r*a*(t0*rr*cos(k)+z*sh),r*b*(t0*rr*sin(k)+sx*z),r*c*z*(1+.107*sin(3*k+angle)))
        profile=[(.49,-.884),(.819,-.662),(.982,.127),(.913,.534),(.639,.843),(.151,.921)]
        g.frame((x,y,-.016+r*.321),angle)
        g.strip([[local(u,t) for u in range(n)] for t in profile],h.choice(tones),True,True,True)
    g.frame()
    note('Scan • grans de pedra',count)

