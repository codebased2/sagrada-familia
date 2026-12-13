"""Small broken locks and individual hairs in the coil.
Rest coordinates in metres. Rigidly bound to the photographed visitor's head."""
from vidre import *
def roundcoil(v):
    # The original cap of the hairstyle is a pinched horizontally cut scan.
    # Relax only the tips of the knot. Keep all vertices at the hairline.
    v=v.copy()
    p=v.copy().reshape(-1,3)
    ok=(p[:,2]>1.703)&(p[:,1]>.013)
    x,y,z=p[ok].T
    t=np.clip((y-.015)/.053,0.,1.)
    t=t*t*(3.-2.*t)
    y1=.046+.826*(y-.046)
    z1=1.786+(z-1.781)*1.272+.238*(y-.057)
    x1=1.058*(x+.019)-.019-.211*(y-.048)
    p[ok,0]=x+t*(x1-x);p[ok,1]=y+t*(y1-y);p[ok,2]=z+t*(z1-z)
    return p.reshape(v.shape)
def alterhair(me):
    xyz=np.empty(len(me.data.vertices)*3,dtype='f4')
    me.data.vertices.foreach_get('co',xyz)
    p=xyz.reshape(-1,3)
    m=np.array(me.matrix_world)
    R=m[:3,:3];b=m[:3,3]
    q=roundcoil(p@R.T+b)
    me.data.vertices.foreach_set('co',((q-b)@np.linalg.inv(R).T).astype('f4').ravel())
    me.data.update()
def flyaways(hair,w,rig,cat):
    a=roundcoil(hair)
    rng=np.random.default_rng(14166)
    v=a.shape[1];u=np.linspace(0.,1.,v)
    # A few strands stand away from the surface, in groups catching the rim.
    picked=rng.integers(0,len(a),1170)
    loose=a[picked].copy()
    out=loose[:,0]-[-.016,-.082,1.712]
    out=out/np.linalg.norm(out,axis=1,keepdims=True)
    tang=np.cross(out,np.array([.242,.293,1.107]))
    roll=rng.uniform(.63,1.317,(len(out),1))
    high=np.sin(roll*u*np.pi).clip(min=0.)*rng.uniform(.0011,.0064,(len(out),1))
    wave=np.sin(2*np.pi*u)*rng.uniform(-.0032,.0032,(len(out),1))
    loose+=out[:,None,:]*high[:,:,None]+tang[:,None,:]*wave[:,:,None]
    # Locks coil in three distinct planes. Each clump has a tiny phase spread.
    n=96;each=32;N=n*each
    phi=np.repeat(rng.uniform(-np.pi,np.pi,n),each)[:,None]
    theta=np.repeat(rng.uniform(.72,1.923,n),each)[:,None]
    roll=rng.normal(0,.068,(N,1))
    ax=phi+u*theta+.045*np.sin(4*phi-u*np.pi)+roll
    rad=np.sin(np.pi*u)*.0121+.0455+np.sin(1.835*phi+.661)*.0038
    rad=rad*(1.+.042*np.sin(3.*ax+u*4.56))+rng.normal(0.,.00123,(N,1))
    x=-.0256+rad*np.cos(ax)
    y=.057+np.repeat(rng.uniform(-.021,.022,n),each)[:,None]+rng.normal(0,.00164,(N,1))+.0122*np.sin(ax*1.729+phi)
    z=1.783+.967*rad*np.sin(ax)+.058*rad*np.cos(2.*ax+phi)
    coil=np.stack([x,y,z],axis=2).astype('f4')
    radii=np.stack([rng.uniform(.000054,.000122,N)*(.135+.865*sin(pi*k)**.731) for k in u],axis=1)
    # Two thin pins catch a glint and indicate the scale of the knot.
    g=Geo()
    brass=mat('Forquetes • llautó vell','ac8662',.216,.878)
    for i in range(2):
        p=V((-.066+.004*i,.031+.002*i,1.77+.011*i));q=V((-.081,.008,1.799+.004*i))
        g.pipe([p.lerp(q,j/12.)+V((-.004*sin(pi*j/12.),.0007*sin(1.58*j),0.)) for j in range(13)],.00077,brass,6)
        g.sphere(p,(.0013,.0014,.0012),brass,7,4)
    pins=g.make('Dues forquetes',cat)
    pins.parent=rig;pins.parent_type='BONE';pins.parent_bone='Head'
    bpy.context.view_layer.update();pins.matrix_parent_inverse=pins.matrix_world.inverted()
    return np.concatenate([a,loose,coil]).astype('f4'),np.vstack([w*1.173,w[picked]*1.121,radii]).astype('f4')
