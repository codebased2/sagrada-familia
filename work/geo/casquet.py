"""Close the seven vertical splits in the registered front with a family of ruled solids.
u and h in the traced outlines are intercepts in the 38.51m calibration plane.
Depth and angular position are in the photogrammetry frame BEFORE the ICGC registration.
Each stone gets a returned outer face, complete bedding surfaces and its own laying time.
Only the inspected multi-view measurements on the front can alter the silhouette slightly.
"""
from micra import *
from scipy.ndimage import gaussian_filter1d
rng=np.random.default_rng(3622)
a=Frustum(64)
d=np.load(dst/(a.key+'-result.npz'))
xx,qq,nn=(d[k] for k in ('x','q','n'))
trusted=(qq>.493)&(nn>=3)
# The very dark marks on these elevations are either deep cuts or wall joints.
# Retain their higher spatial frequencies as normals. Limit displacement to the smaller cuts.
patina=cv2.imread(str(place/'high.png'),0).astype('f')/255.-.502
def at(m,uv):
    return map_coordinates(m,(uv[...,1]*m.shape[0]-.5,uv[...,0]*m.shape[1]-.5),order=1,mode='constant',cval=0)
def trace(x,y,z):
    k=(x-a.C[0])/(a.base-a.C[0])
    return np.stack(np.broadcast_arrays(x,a.C[1]+(y-a.C[1])*k,a.C[2]+(z-a.C[2])*k),2)
def plane(v):
    v=a.coords(v)
    return (v[...,:2]+.5)/[a.w,a.h]
def chrono(z,region):
    return np.interp(z,[10,16,21,25,27,30,33,36,39,43],[291,303,309,316,323,337,349,366,381,407])+region
series=[]
def loft(tag,profile,center,dated,sectors=116,rows=14,interval=.424,style='side',shift=.0):
    # h, outermost x, half width, depth at centre of section, fractional chisel relief
    pts=np.array(profile)
    zmin,zmax=pts[0,0],pts[-1,0]
    splits=np.linspace(zmin,zmax,round((zmax-zmin)/interval)+1)
    profiles=lambda c,t:np.interp(t,pts[:,0],pts[:,c])
    for row,(z0,z1) in enumerate(zip(splits,splits[1:])):
        zrow=np.linspace(z0+.003,z1-.003,rows+1)
        zrow[1]=z0+.016;zrow[-2]=z1-.016
        z=zrow[:,None]
        phi=np.arange(sectors)[None,:]*(np.pi*2/sectors)
        co,si=np.cos(phi),np.sin(phi)
        w=profiles(2,z)
        front=profiles(1,z)
        rear=profiles(3,z)
        fil=profiles(4,z)
        # Slightly angular masonry bearing, with bedding joints recessed from the outside.
        face=cosine=co
        groove=np.zeros_like(z)+phi*0.
        inside=1.
        if style=='side':
            face=co*(1.-.043*np.cos(phase:=7.*phi)**2)
            face=face+.039*co
            groove=fil*np.abs(np.cos(5*phi))**3
        elif style=='rib':
            face=co*(1.+.164*si**2)
            groove=fil*(.62*np.cos(9.*phi)-.873*np.sin(5*phi)**2)
        elif style=='key':
            face=co*(1.-.35*si**2)
            groove=fil*(.48*np.cos(11.0*phi)+.51*np.cos(5.*phi))
        elif style=='staff':
            groove=fil*np.cos(6*phi+.314*z)
        # Vertical flush headers, lipped edges. Rotate the bond from bed to bed.
        joint=np.zeros((rows+1,sectors))
        joint[[0,-1],:]=.022
        nw=max(4,round(2.*np.pi*float(np.mean(w))/.926))
        s0=int(rng.integers(0,sectors))
        for t in np.linspace(0,sectors,nw,endpoint=False):
            k=(int(t)+s0)%sectors
            joint[:,k]+=.019
        x=rear+(front-rear-joint)*face+groove*co
        u=center+si*(w-joint*.738+groove*.486)
        # Back is set out plumb on the facade datum, not along a camera ray.
        Xc=rear+(front-rear)*.77
        V=trace(Xc,center,z)+np.stack(np.broadcast_arrays(x-Xc,u-center,0.),axis=-1)
        proj=plane(V)
        sn=np.broadcast_to(ease((co-.096)/.54),x.shape)
        value=at(patina,proj)
        delta=at(xx,proj)-x
        mask=at((trusted*qq).astype('f'),proj)*ease(1.-(abs(delta)-.082)/.272)
        measured=np.clip(delta,-.242,.242)
        w0=gaussian_filter(mask,(1.18,1.22),mode=['nearest','wrap'])
        delta=gaussian_filter(measured*mask,(1.18,1.22),mode=['nearest','wrap'])/np.maximum(.118,w0)
        xshift=sn*(delta*ease(w0*3.31)*.596+value*(.137+fil*.94)*.81)
        # Keep bedding surfaces coplanar.
        xshift[[0,-1]]*=.338
        V[...,0]+=xshift
        V[...,1]+=si*sn*value*.081
        PR=plane(V)
        G=sn*ease((z-19.27)/.85)
        PR[...,1]=1.-PR[...,1]
        UV=np.concatenate((PR,G[...,None]),2).reshape(-1,3)
        W=place_vertices(V.reshape(-1,3))
        # cap as fans, no boundary edges left after welding
        vc=W.reshape(rows+1,sectors,3)[[0,-1]].mean(axis=1)
        tc=UV.reshape(rows+1,sectors,3)[[0,-1]].mean(axis=1);tc[:,2]=0.
        n=len(W)
        V=np.vstack((W,vc));UV=np.vstack((UV,tc))
        j=np.arange(n,dtype='i').reshape(-1,sectors)
        k=np.roll(j,-1,axis=1)
        q=np.stack((j[:-1],k[:-1],k[1:],j[1:]),2).reshape(-1,4)
        X=np.vstack((q[:,[0,1,2]],q[:,[0,2,3]],np.c_[k[0],j[0],k[0]*0+n],np.c_[j[-1],k[-1],j[-1]*0+(n+1)]))
        start=dated(z1)
        m=np.tile((np.mod((np.arange(sectors)-s0)%sectors*nw//sectors,nw).astype(int)),rows)
        mat=rng.choice([0,0,1,1,2,2,3,3,4,5,3],size=nw)
        index=np.r_[mat[m],mat[m],np.full(sectors*2,3)]
        series.append((tag,start,V,UV,X,index))
def assemble():
    # The canopy above each side gable narrows to a small stem and then flares again.
    left=[(22.78,40.041,1.784,37.705,.033),(23.68,40.49,1.849,37.313,.014),(24.176,40.562,1.837,37.418,.046),(24.77,40.58,1.76,37.4,.024),(25.16,40.319,1.633,37.502,.086),(25.41,40.163,1.261,37.849,.123),(25.8,40.12,.74,37.881,.019),(27.47,39.911,.854,37.413,.041),(27.9,39.99,1.26,37.44,.073),(28.187,39.933,1.392,37.238,.042),(29.52,39.811,1.401,37.221,.037),(30.39,39.368,1.248,37.128,.164),(31.21,39.121,1.227,36.891,.128),(31.67,39.13,1.179,36.909,.073),(32.209,38.981,1.034,36.976,.027),(34.352,38.676,.936,36.822,.019),(35.399,38.179,.854,36.722,.018),(37.814,38.153,.836,36.587,.007),(38.11,37.992,.807,36.579,.002),(38.421,37.736,.484,36.587,.008),(38.678,37.321,.224,36.664,.006)]
    right=[(22.677,39.417,1.994,37.829,.089),(24.18,39.473,1.822,37.582,.137),(25.577,39.523,1.624,37.656,.229),(27.385,39.348,1.513,37.616,.217),(28.944,39.416,1.446,37.531,.168),(29.587,39.612,1.201,37.823,.133),(30.688,39.487,.867,37.612,.074),(31.41,38.842,.741,36.763,.053),(32.488,38.657,.674,36.749,.012),(33.472,38.619,.61,36.768,.012),(34.394,38.711,.592,36.729,.031),(35.87,38.658,.53,36.67,.021),(37.861,38.561,.486,36.669,.038),(38.199,38.182,.381,36.751,.029),(38.493,37.858,.184,36.611,.038)]
    loft('Esperança',left,-11.213,lambda z:chrono(z,-.9) if z<25.68 else 527.3+(z-25.681)*.235)
    loft('Fe',right[:7]+[(30.897,39.225,.634,37.755,.137),(31.34,38.742,.381,37.585,.038)],11.615,lambda z:chrono(z,3.11) if z<26.72 else 515.3+(z-26.72)*.432)
    # Apostolic ribs and the principal foliate canopies on the four drums.
    for i,(center,offset) in enumerate([(-14.693,.17),(-7.062,4.73),(7.821,4.58),(14.774,.0)]):
        mid=i in (1,2)
        apex=(39.794 if mid else 35.216)+(.25 if i in (0,1) else .0)
        values=[(-17.481,38.594,1.081,36.47,.062),(-13.622,38.726,1.033,36.522,.14),(-10.91,38.558,.932,36.773,.103),(-7.911,38.327,.831,36.747,.093),(-7.22,38.493,.658,36.911,.171),(-6.55,38.62,.439,37.216,.098),(-4.951,38.574,.436,37.147,.106),(-4.357,38.538,.559,37.191,.079),(-4.11,38.597,.931,37.161,.147),(-3.373,38.781,1.133,37.152,.084),(-2.782,38.794,1.18,37.117,.016),(-2.435,38.638,1.039,37.126,.082),(-2.22,38.484,.677,37.156,.087),(-1.91,38.405,.407,37.38,.096),(-1.22,38.419,.196,37.619,.023),(-.776,38.402,.357,37.512,.106),(-.313,38.371,.196,37.463,.079),(0.,37.85,.052,37.516,.003)]
        rib=[(z+apex,x-(.238 if i in (1,2,3) else .0),w,rear,profile) for z,x,w,rear,profile in values]
        rib[0]=(20.034,*rib[0][1:])
        start=1.53*(i-1.51)
        loft('Baldaquí %d'%i,rib,center,lambda z:chrono(z,start),100,12,.413,'rib')
    key=[(33.564,40.116,2.385,37.483,.056),(34.353,40.283,2.399,37.617,.074),(35.512,40.497,2.436,37.731,.217),(36.537,40.39,2.405,37.879,.239),(37.352,40.394,2.216,37.91,.203),(38.251,40.217,2.538,37.976,.193),(39.234,40.314,2.366,37.651,.191),(39.913,40.459,2.265,37.598,.177),(40.532,40.416,2.251,37.615,.125),(41.608,40.213,2.127,37.279,.128),(42.41,39.781,2.096,37.652,.156),(43.435,39.535,2.111,37.667,.141),(44.22,39.436,1.971,37.701,.243),(45.047,39.219,1.814,37.775,.142),(45.288,39.022,1.759,37.319,.038)]
    loft('Caritat',key[:13]+[(43.05,39.378,2.09,37.551,.261),(43.547,38.967,1.949,37.513,.079)],.281,lambda z:chrono(z,1.415) if z<39.512 else 514.01+(z-39.512)*.411,164,16,.41,'key')
    pos=[];tex=[];tri=[];ma=[];time=[];solid=[]
    n=0
    for tag,start,v,uv,f,m in series:
        pos.append(v);tex.append(uv);tri.append(f+n);ma.append(m);time.append(np.full(len(f),round(start),dtype='i'));solid.append([tag,float(start),n,len(v)])
        n+=len(v)
    v=np.vstack(pos);uv=np.vstack(tex);f=np.vstack(tri)
    print('Gables •',len(series),'bedded solids',v.shape,f.shape)
    np.savez(place/'casquet.npz',v=np.float32(v),high=np.float32(uv),f=np.int32(f),m=np.int32(np.hstack(ma)),when=np.hstack(time))
    import json
    (place/'lifts.json').write_text(json.dumps(solid,indent=1))
if __name__=='__main__':assemble()

