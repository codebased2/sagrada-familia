"""Wear mask in metric site coordinates. Ruts, dust and the swept service road on Sardenya."""
import numpy as np, cv2
from scipy.interpolate import CubicSpline
from pathlib import Path
rng=np.random.default_rng(2163)
n=3072
res=n/128.
def field(k):
    return cv2.resize(rng.normal(size=(k,k)).astype('f'),(n,n),interpolation=cv2.INTER_CUBIC)
def ip(p):
    return np.round((p*np.array([1.,-1.])+64.)*res).astype('i').reshape((-1,1,2))
roads=[
 [(-62,-26),(-54,-26),(-50.71,-19),(-49.71,-12),(-49.99,7),(-49.86,22),(-46,34),(-41,40),(-29,44),(-8,46),(8,45),(30,44),(32,51)],
 [(-51,-34),(-49.5,-30),(-48.94,-22),(-49.6,-16),(-49.9,-5),(-49.4,8),(-49.8,22),(-47,28),(-44,30),(-38,31),(-32,29),(-29,23),(-25,18),(-22,12),(-21.31,-14),(-21.4,-20),(-18,-24),(-15,-28),(-14,-40),(-14,-57)],
 [(-51,23),(-45,27),(-33,27),(-26,23),(-21,15),(-18,4),(-12,-3),(2,-4),(22,-5),(36,-5),(51,-1),(57,.3)],
 [(-51,-19),(-48,-25),(-41,-27),(-30,-26),(-15,-24),(-7,-20),(-6,-13),(-2,-8),(11,-6),(20,-8)],
 [(-15,-57),(-15,-34),(-14,-21),(-17,-15),(-18,-9),(-22,3),(-23,16),(-28,24),(-32,30),(-34,41)],
 [(44.8,41),(44.2,33),(44.9,23),(46,11),(45,2),(44,-11),(44,-22),(42,-34),(40,-44),(36,-49),(28,-50)]
]
wide=np.zeros((n,n),'f');fine=wide.copy();dust=wide.copy()
for j,knots in enumerate(roads):
    spl=CubicSpline(np.arange(len(knots)),knots)
    t=np.arange(0,len(knots)-1,.003);p=spl(t)
    d=spl(t,1);d=d/np.linalg.norm(d,axis=-1)[:,None]
    normal=np.c_[d[:,1],-d[:,0]]
    cv2.polylines(wide,[ip(p)],False,1.,round(res*3.6))
    for i in range(5):
        bias=rng.uniform(-.847,.849)+rng.uniform(-.522,.376)*np.sin(t*rng.uniform(.384,1.52)+rng.uniform(-2,3))
        sign=rng.choice([-1.,1.])
        width=rng.uniform(.762,1.044)
        for s in [1.,-1.]:
            q=p+(width*s+bias)[:,None]*normal
            cv2.polylines(fine,[ip(q)],False,rng.uniform(.29,.81),int(rng.uniform(.131,.291)*res))
            if not i%2:
                cv2.polylines(dust,[ip(q)],False,rng.uniform(.16,.6),int(rng.uniform(.273,.491)*res))
wide=cv2.GaussianBlur(wide,(0,0),31.)
dust=cv2.GaussianBlur(dust,(0,0),5.)
fine=cv2.GaussianBlur(fine,(0,0),.771)
t=np.clip(.64+field(37)*.172+field(114)*.17+field(440)*.118+field(n)*.061,0.,1.)
broad=np.clip(.351+field(19)*.276+field(98)*.181+field(673)*.139,0.,1.)
m=np.clip((.53*wide+.363*dust+.472*fine)*t,0.,1.)
# Scuff marks are encoded as colour and are loaded as a data map in Blender.
out=np.stack([.371*broad,m,np.clip(.611-.68*fine+.27*dust,0.,1.)],-1)
cv2.imwrite(str(Path('surf/pati.png')),np.ascontiguousarray(np.rint(out[:,:,::-1]*255).astype('uint8')))

