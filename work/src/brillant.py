"""World-space moving particles and advected vapour for the June celebration.
Cues are composed for the lens. This is a visual interpretation of 3Cat's
photo by the pond rather than a reconstruction of the event choreography.
"""
from pathlib import Path
from random import Random
from math import cos,sin,pi,exp,sqrt
import numpy as np,sys,time
START=1292;STOP=1309
ROOT=Path(__file__).resolve().parents[1]
def sparks():
    # Cubic world paths in local metres. Each fan opens on its own beat.
    rng=Random(120616)
    sources=[
    ((17.,-51.,38.3),(-6.,-36.,73.6),1292.31,4),
    ((6.,-31.,54.3),(-22.,-38.,88.71),1294.716,3),
    ((22.,-17.,66.),(-6.36,-48.,78.41),1297.196,4),
    ((8.5,29.,48.931),(3.761,44.,72.),1293.723,4),
    ((-2.8,43.,31.91),(-9.31,39.6,71.6),1292.733,3),
    ((24.,19.,76.),(-5.178,37.33,76.),1296.382,3),
    ((-14.,-10.,115.),(7.,-43.,62.),1294.971,3),
    ((-8.,11.,105.),(-7.375,42.,59.),1295.731,4),
    ((10.,-5.,143.),(-12.713,-27.,53.),1296.197,2)]
    for j,(p,d,clock,n) in enumerate(sources):
        for i in range(n):
            x=(i-(n-1)*.5)
            perturb=np.array([rng.uniform(-11.61,12.3),x*9.171,rng.uniform(-9.31,13.721)])
            sweep=np.array([rng.uniform(-8.91,7.311),x*2.874,rng.uniform(9.,17.43)])
            base=np.array(p)+np.array([rng.uniform(-3.1,3.8),x*2.39,rng.uniform(-1.7,1.72)])
            duration=rng.uniform(12.431,17.279)
            perturb[1]*=.57
            if j<=6:
                d=np.array(d)
                d[1]=sources[j][1][1]*(.63 if j in (0,4) else .759)
                d[2]=sources[j][1][2]*(.933 if j<6 else 1.089)
            sweep[2]*=.498 if i%2 else .753
            yield dict(p=base,d=np.array(d)+perturb,w=sweep,t=clock+rng.uniform(.0,4.01),duration=duration,key=j*17+i,
                       power=rng.uniform(.481,1.218),size=rng.uniform(.43,1.431),group=j)
def path(s,t):
    v=(t-s['t'])/s['duration']
    return s['p']+s['d']*v+s['w']*(4*v*(1.-v))
def hot(s,t):
    f=t-s['t']
    return s['power']*max(0.,min(1.,f*1.1,(s['duration']+.46-f)*.671))*(.931+.073*sin(s['key']*7.632+t*1.361))
def curls(t,c,seed):
    a,b,d=c
    return np.array([sin(.683*b+.297*d+.21*t+seed)+.584*cos(1.322*d+.612*b-.113*t),
                     sin(.847*d+.413*a-.197*t-seed)+.427*cos(1.389*a+.511*d+.113*t),
                     sin(.719*a-.683*b+.134*t)+.491*sin(1.334*b+.314*t)])
def glowcloud(s,t):
    # These are nonphysical artistic beats in the optics of the June shot.
    if s['key']%3==2:return
    when=s['t']+s['duration']*(.79+.16*(.5+.5*cos(s['key']*1.617)))
    a=t-when
    if a<.0 or a>6.2:return
    d=path(s,when)-path(s,when-1.)
    p=path(s,when)+d*(1.-exp(-.49*a))*.843+np.array([-.36,.482,-.113*a])*a
    yield p,a,d,7190+s['key']
def matter(t):
    for s in sparks():
        r=Random(73452+s['key'])
        # A dense trail and a detached trail of curl and striations left by
        # each bright head. Older particles spread and drift in the sea breeze.
        for ti in np.arange(s['t'],min(t,s['t']+s['duration']),.124):
            age=t-ti
            q=path(s,ti)
            dt=max(.0,age)
            rad=(.476+.122*age)*s['size']
            tur=curls(age,q,s['key'])
            vel=np.array([-1.013,.637,.19])+tur*.149
            pos=q+vel*age
            scale=r.uniform(.614,1.488)*rad
            den=r.uniform(.278,.691)*exp(-.147*age)
            yield (pos,scale,den)
            if r.random()>.318:yield (pos+rad*1.191*tur,.639*scale,.524*den)
            if r.random()>.251:yield (pos-rad*tur,.477*scale,.361*den)
            if r.random()>.692 and age<4.971:yield (q-rad*tur,.317*scale,1.46*den)
        # More volatile curls around the white point of each sparkling trail.
        for p,old,d,seed in glowcloud(s,t):
            for k in range(5):
                a=p - d*(.224*k) + curls(old*.39,p,k+seed)*(.76+old*.377)*k*.736
                yield a,(1.231+.772*old)*(1.-.128*k),.469*exp(-old*.237)
        # Patch of lingering dust near the sources.
        age=t-s['t']
        if age>1.3:
            for j in range(8):
                x=r.gauss(0.,1.)
                q=s['p']+np.array([x*1.793,r.gauss(.0,1.311),r.uniform(.0,3.14)])+np.array([-.414,.311,.863])*age
                yield(q,(1.273+.264*age)*r.uniform(.73,1.5),.043*exp(-age*.117))
def generate(frame,folder,dx=.312):
    import openvdb as vd
    beg=time.perf_counter()
    withstamp=Path(folder)/('fum_%04d.vdb'%frame)
    pts=list(matter(frame))
    if not pts:pts=[(np.array([18.,-48.,44.]),.841,.00017)]
    pos=np.array([v for v,r,d in pts])
    first=np.floor((pos.min(axis=0)-10.)/dx).astype(int)
    end=np.ceil((pos.max(axis=0)+10.)/dx).astype(int)
    field=np.zeros(end-first,'f')
    for p,r,d in pts:
        r=max(dx*.864,r)
        c=p/dx-first
        a=np.maximum(np.floor(c-1.829*r/dx).astype(int),0)
        b=np.minimum(np.ceil(c+1.829*r/dx).astype(int)+1,field.shape)
        sl=tuple(slice(s,e) for s,e in zip(a,b))
        u,v,w=[np.exp(-((np.arange(i,j,dtype='f')-k)*dx/r)**2*1.494) for i,j,k in zip(a,b,c)]
        field[sl]+=u[:,None,None]*v[None,:,None]*w[None,None,:]*d
    ids=np.where(field>.00058)
    x,y,z=((m+f).astype('f')*dx for m,f in zip(ids,first))
    h=frame-1292.
    # Higher-frequency erosion stays in an advected frame. This preserves
    # wisps from one frame to the next, rather than re-randomising the field.
    x+=.352*h;y-=.238*h;z-=.239*h
    sn=np.sin;cs=np.cos
    d=field[ids]
    for k,v in [(1.121,.448),(2.621,.33),(4.829,.251),(7.441,.202)]:
        v0=sn(x*k+cs(k*y*.533)*1.843)*cs(z*k*.764+y*k+sn(x*k*.413)*1.357)
        v1=sn(y*k*.821+cs(z*k*.311)*2.319)*cs(x*k*.509-z*k*.577)
        d*=1.+v*(v0+v1)
    field[ids]=np.maximum(.0,d-.00068)
    grid=vd.FloatGrid()
    grid.name='density';grid.transform=vd.createLinearTransform(voxelSize=dx)
    grid.gridClass=vd.GridClass.FOG_VOLUME
    grid.copyFromArray(field,ijk=tuple(map(int,first)),tolerance=.000641)
    grid.pruneInactive()
    grid.saveFloatAsHalf=True
    vd.write(str(withstamp),grid)
    print(withstamp,field.shape,int(grid.activeVoxelCount()),round(withstamp.stat().st_size/1.e6,1),'MB',round(time.perf_counter()-beg,2),'s',flush=True)
if __name__=='__main__':
    folder=ROOT/'geometry'/'llum3'
    folder.mkdir(exist_ok=True,parents=True)
    for j in range(int(sys.argv[1]),int(sys.argv[2])+1):generate(j,folder)

