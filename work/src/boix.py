"""Carved lower drum and base of one of the crypt's composite piers.
Centimetre relief and individual chisel marks. A common, rounded boundary at the eight attached shafts.
Computes rest coordinates for the close-up and a reduced stone equivalent."""
from pathlib import Path
import numpy as np
from scipy.ndimage import zoom
from skimage.measure import marching_cubes
from numpy import sin,cos,sqrt,minimum,maximum,abs,exp
p=Path(__file__).resolve().parent.parent
def soft(a,b,d):
 q=maximum(d-abs(a-b),0)
 return minimum(a,b)-q*q/(4.*d)
def join(a,b,d):return -soft(-a,-b,d)
def radius(z,profile):
 return np.interp(z,*np.array(profile).T).astype(np.float32)
def spindle(x,y,z,kind):
 # Region of the receding orders, sized from the modelled masonry schedule.
 t=np.arctan2(y,x)
 if kind==0:
    # A dressed hollow roll around the pedestal, a torus, a fillet and a bed.
    rr=sqrt(x*x+y*y)
    r=radius(z,[(.0,1.003),(.017,1.023),(.056,1.023),(.077,.992),(.091,.993),(.107,.979),(.111,.961),(.131,.969),(.154,.965),(.172,.948),(.181,.931),(.19,.929),(.199,.942),(.231,.895),(.237,.903),(.252,.879)])
    return rr-r+.012*cos(12*t)+.0052*sin(24*t)
 r=.683
 # Slightly irregular incised lobes on the turned central shaft. No square edges between the lobes.
 prof=radius(z,[(0.,.671),(.016,.689),(.078,.688),(.115,.656),(.14,.646),(.155,.676),(.197,.673),(.229,.648),(.263,.668),(.42,.675),(.464,.673)])
 cortex=sqrt(x*x+y*y)-prof
 for j in range(8):
    ang=j*np.pi/4
    base=r*(.379 if j%2==0 else .209)
    tx,ty=.946*r*cos(ang),.946*r*sin(ang)
    rr=sqrt((x-tx)**2+(y-ty)**2).astype(np.float32)
    o=radius(z,[(.0,1.437),(.011,1.495),(.047,1.494),(.066,1.442),(.073,1.38),(.094,1.283),(.113,1.237),(.122,1.232),(.134,1.184),(.139,1.113),(.156,1.106),(.168,1.236),(.183,1.297),(.207,1.297),(.221,1.226),(.228,1.071),(.249,1.059),(.265,1.111),(.28,1.049),(.291,1.005),(.412,.999),(.465,.999)])*base
    cortex=soft(cortex,rr-o,.014)
 return cortex
def volume(kind,pitch,name):
 H=.253 if not kind else .466
 margin=1.108
 x,y,z=[np.arange(a,b,pitch,dtype='f') for a,b in [(-margin,margin),(-margin,margin),(-.047,H+.047)]]
 org=np.array([x[0],y[0],z[0]],'f')
 size=np.array([len(x),len(y),len(z)])
 X=x[:,None,None];Y=y[None,:,None];Z=z[None,None,:]
 f=spindle(X,Y,Z,kind)
 rng=np.random.default_rng(7782+kind)
 def noises(sigma):
    S=np.maximum(np.ceil(size*pitch/np.array(sigma)),2).astype(int)
    return zoom(rng.standard_normal(S,dtype='f'),size/S,order=1,prefilter=False)
 # Spur marks around a hand-finished roll, with occasional knocked arrises.
 f=join(f,maximum(-Z,Z-H),.015)
 n1=noises([.045,.055,.069])
 n2=noises([.011,.009,.015])
 n3=noises([.036,.025,.004])
 theta=np.arctan2(Y,X)
 marks=maximum(.0,cos(X*110+Y*31+Z*103+1.371*n1))**9
 f+=n1*.0018+n2*.00154+n3*.00102+marks*.00213*maximum(0,1.-.47*n1)
 for j in range(217 if kind else 71):
    i=rng.integers(0,8);a=i*np.pi*.25
    if rng.random()<.67:z0=rng.choice([.0,H,.046,.067,.188] if kind else [0,.054,H,.193])
    else:z0=rng.uniform(0,H)
    if kind:
        b=a+rng.uniform(-1.482,1.464)
        d=.683*(.379 if i%2==0 else .209)
        r0=np.interp(z0,[0.,.05,.15,.20,.28],[1.445,1.5,1.1,1.29,1.])*d
        x0=.64612*cos(a)+r0*cos(b);y0=.64612*sin(a)+r0*sin(b)
    else:
        a=rng.random()*np.pi*2
        r0=np.interp(z0,[0,.055,.131,.192,H],[1.018,1.019,.962,.932,.898])
        x0=r0*cos(a);y0=r0*sin(a)
    point=np.array([x0,y0,z0])
    w=rng.uniform(.008,.036);h=w*rng.uniform(.273,.903)
    sl=tuple(slice(max(0,int(t0)),max(1,int(t1)+1)) for t0,t1 in zip((point-org-w*1.8)/pitch,(point-org+w*1.8)/pitch))
    u=X[sl[0]]-x0;v=Y[:,sl[1]]-y0;t=Z[:,:,sl[2]]-z0
    nick=w-np.sqrt((u*.72)**2+(v*.95)**2+(t*(w/h))**2)
    f[sl]=join(f[sl],nick,.0031)
 v,F,n,val=marching_cubes(f,0.,spacing=(pitch,)*3,allow_degenerate=False)
 v+=org
 if (np.cross(v[F[:,1]]-v[F[:,0]],v[F[:,2]]-v[F[:,0]])[:,2]*(v[F[:,0],2]-.061)).sum()<0:F=F[:,::-1]
 np.savez_compressed(p/'surf'/(name+'.npz'),v=v.astype('f'),f=F.astype('i'))
 print(name,len(v),len(F),v.min(0),v.max(0),flush=True)
if __name__=='__main__':
 volume(1,.00743,'dovella')
 volume(0,.00821,'tor')

