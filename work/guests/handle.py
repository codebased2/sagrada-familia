"""Retarget the grip to a known circular path and add a mason working a plug chisel."""
from refit import *
def constrained(name, take, times, curves, label,cycle):
    baseline=solve(name,take,times)
    def sethands(q):
        for sx in ('l','r'):
            hand=q[sx+'hand'];target=curves[sx].copy()
            target[:,2]+=hand[:,2]-baseline[sx+'hand'][:,2]
            delta=target-hand
            q[sx+'wrist']+=delta*.881
            q[sx+'hand']+=delta
            # Sliding hinge at the elbow. The pole vector is outside and just behind the chest.
            a=q[sx+'shoulder'];w=q[sx+'wrist'];hand=q[sx+'hand'];e=q[sx+'elbow']
            d=unitv(w-a)
            pole=unitv(np.asarray([.68 if sx=='l' else -.68,.571,-.517]))
            n=unitv(pole-np.sum(d*pole,axis=-1,keepdims=True)*d)
            l=norm(w-a);r=np.maximum(.023,np.sqrt(np.maximum(.0,.162**2-l*l*.25)))
            q[sx+'elbow']=(a+w)*.5+.008*d+n*r*.86+(e-(a+w)*.5)*.215
    A=solve(name,take,times,constraint=sethands)
    if cycle:
        for k0 in A:
            v=A[k0]
            if isinstance(v,np.ndarray) and v.ndim and v.dtype=='f' and len(v)==len(times):
                # Same motion at the two endpoints, equivalent grip.
                v[-1]=v[0].copy()
    np.savez(output/(label+'.npz'),**A)
def crank():
 t=np.linspace(0.,np.pi*2.,25)
 N=len(t)
 times=399+np.rint(29*np.sin(t-.62)+8*np.sin(t*2+1.23)).astype(int)
 pts={}
 for sx,sign in [('l',1.),('r',-1.)]:
    a=.286*t+.838
    pts[sx]=np.stack([sign*np.ones(N)*.101,-.235-.096*np.cos(t),.64+.096*np.sin(t)],1)
 constrained('carpenter-character','26_11',times,pts,'ccrank',True)
def mason():
 t=np.arange(23);a=2*np.pi*t/22
 times=331+np.rint(7*np.sin(a-.8)).astype(int)
 N=len(t);one=np.ones(N)
 s=np.interp(t,[0,4,8,11,14,16,17,18,20,21,22],[.0,.016,.077,.147,.17,.121,.065,.0,.014,.006,.0])
 pts={'l':np.stack([one*.04,-one*.285,.449*one+.002*np.sin(a)],1),
      'r':np.stack([-one*.113-s*.162,-one*.232+.416*s,.523*one+s],1)}
 constrained('carpenter-character','26_11',times,pts,'cstrike',True)
def cup():
 t=np.array([403,402,397,394,390,382,377,373,364,363,365,366,359,349,337,334,331,328,326,325,324,324,324,323,322,324,332,341,354,372,381,387])
 n=np.arange(len(t));one=np.ones(len(t))
 pts={}
 for sx,sign in [('l',1.),('r',-1.)]:
    x0=np.interp(n,[0,7,11,19,25,31],[.171,.152,.162,.146,.15,.206])
    z0=np.interp(n,[0,5,10,14,18,21,23,26,28,31],[.522,.617,.718,.724,.666,.642,.61,.542,.536,.593])
    y0=np.interp(n,[0,6,11,19,25,31],[-.143,-.191,-.299,-.318,-.29,-.145])
    pts[sx]=np.stack([sign*x0,y0,z0],1)
 constrained('carpenter-character','26_11',t,pts,'cguide',False)
if __name__=='__main__':adjust();crank();mason();cup()
