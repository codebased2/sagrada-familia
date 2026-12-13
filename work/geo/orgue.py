from vitri import *
from scipy.optimize import least_squares
pa=np.load(q/'197452340-params.npy')
def f3(x,y,fixy=None,fixz=None):
    fn=lambda p:np.array([[p[0],fixy,p[1]]] if fixz is None else [[p[0],p[1],fixz]])
    def fn2(p):return project(pa,(4010,5346),fn(p))[0,:2]-np.array([804+2400*x/906,4280+1060*y/400])
    sol=least_squares(fn2,np.array([0.,6.] if fixz is None else [0.,30.]))
    return np.round(fn(sol.x)[0],3)
for h in [29.7,30.7]:
    for x,y in [(129,317),(282,317),(233,86),(495,91),(433,324),(586,314),(368,276),(178,287),(191,347)]:
        print(x,y,f3(x,y,h))
for x,y in [(324,362),(544,363),(330,362),(103,305),(435,76)]:
    print(x,y,f3(x,y,14.65))
for y in np.arange(5.,8.8,.32):
    pts=xyz[(np.abs(xyz[:,2]-y)<.14)&(abs(abs(xyz[:,0])-3.15)<1.947)&(abs(xyz[:,1]-30.3)<2.5)]
    if pts.size>0:print('org',round(y,2),len(pts),np.percentile(pts[:,1],[0,25,50,100]).round(3))

