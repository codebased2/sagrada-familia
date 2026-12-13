"""Backfill from small loads. One continuous, closed volume with real banks."""
from assembly import *
from milieu import dusty
from furrows import rough_field
from random import Random
def sides(fc,nx,ny,total,m):
    # perimeter edge on the uninterrupted volume, clockwise on the bottom
    indices=list(range(nx))+[j*nx+nx-1 for j in range(1,ny)]+list(range(nx*ny-2,nx*(ny-1)-1,-1))+[j*nx for j in range(ny-2,0,-1)]
    for j,i in enumerate(indices):
        k=(j+1)%len(indices)
        fc((i,total+j,total+k,indices[k]),m)
    fc(list(reversed(range(total,total+len(indices)))),m)
    return indices
def terra(cat):
    # Late triangular pits near the stair towers are filled from the returns.
    nx=431;ny=156
    u,v=np.meshgrid(np.linspace(-1.,1.,nx),np.linspace(0,1,ny))
    x=u*28.713
    absx=np.abs(x)
    def sm(t):return np.clip(t,0.,1.)**2*(3.-2.*np.clip(t,0.,1.))
    yes=sm((absx-12.929)/1.589)
    lateral=sm((absx-20.855)/.968)
    reach=13.045+1.977*yes+9.129*lateral
    y=.927+v*(reach-.927)
    x=x+(.103*np.sin(.857*y+1.784*x)+.051*np.cos(2.4186*y+.328*x))
    y=y+.162*np.cos(.69*x+.314)+.067*np.sin(y+1.84*x)
    heave=rough_field(x+23.41,y-4.13);bank=rough_field(x*1.13+25.,y*.817+6.162)
    top=.062+.085*heave+.065*bank+.021*np.random.default_rng(3741).normal(size=x.shape)
    # Hold the finished surface under both bridge decks. Feather out into the
    # irregular lip of the old trench. There are no coplanar rectangle decals.
    top-=.133*np.exp(-((np.abs(x)-9.748)/1.681)**2)
    top-=.427*sm((2.578-y)*.66)+.637*sm((absx-25.697)/2.19)
    soil=dusty('Site soil')
    g=Geo();g.verts(np.stack((x,y,top),-1).reshape(-1,3).tolist())
    for j in range(ny-1):
        for i in range(nx-1):
            a=j*nx+i;g.fc((a,a+1,a+nx+1,a+nx),soil,True)
    skirt=sides(g.fc,nx,ny,nx*ny,soil)
    toe=np.c_[x.ravel()[skirt],y.ravel()[skirt],np.full(len(skirt),-10.681)]
    g.verts(toe.tolist())
    rng=Random(16436)
    # Roll from the actual rim. The old crypt is at 17 m north. Tipping starts
    # on the south berm and continues from both returns. A bank is always connected
    # to a piece of existing ground. No isolated centres of rising ground in the cut.
    chi=rough_field(2.943*x,3.61*y)
    grains=np.random.default_rng(25466).uniform(-.041,.066,x.shape)
    swash=.804*heave+.352*bank+.227*chi+grains
    face=.272*rough_field(2.08*x+8.,1.63*y)+.079*chi+grains
    def windrows(f):
        # The side deliveries start with the western abutment. Advance the fronts
        # along short lengths, delimited by the retaining wall and footbridges.
        a=sm((f-143.-1.319*np.sin(.481*x)-.321*x)/25.)
        b=sm((f-144.+1.237*np.cos(y*.561)+.123*y)/21.176)
        c=sm((f-153.+1.633*np.cos(y*.817)-.114*y)/16.446)
        strip=1.348*np.cos(x*.634+.663)+.539*np.sin(1.731*x)
        ua=blend(-7.561,14.241,a)-y+strip+2.16*swash
        ub=blend(-8.323,8.784,b)-x-25.924+.363*y*.15+2.27*swash
        uc=blend(-8.673,9.573,c)+x-26.043+.773*np.cos(y*.426)+1.691*swash
        # Some open ground is slightly below the crown of the edge, to receive
        # each additional load. The upper slope approaches the angle of repose.
        h=np.maximum(ua,np.maximum(ub,uc))
        spread=.55*np.maximum(.0,np.cos(3.29*x+.663*y)*.7+np.sin(y*1.193)*.114)
        z=np.minimum(.628*h+.061+face,.163+.381*heave+.202*bank+.34*spread)
        z=np.maximum(z,-10.46)
        return z
    def positions(frame):
        f=float(frame)
        z=windrows(f)
        # Compaction proceeds after rough infill, in parallel strips progressing
        # from both returns to the south kerb. Retain a few visible barrow tracks.
        comp=sm((f-165.571-.892*heave-.971*bank+.382*y-.24*absx)/7.328)
        patch=sm((f-162.326-.117*x-1.511*np.sin(y*.829)-1.91*heave)/14.1)
        z0=np.maximum(z,-10.54+(10.54+top)*patch)
        z0=z0*(1.-comp)+top*comp
        track=.053*np.exp(-((y-4.126-.617*np.sin(x*.526))/.183)**2)+.047*np.exp(-((y-6.431+.477*np.sin(x*.247))/.193)**2)
        z0-=track*comp
        return np.vstack((np.stack((x,y,z0),-1).reshape(-1,3),toe)).astype('f').ravel()
    first=137;last=179
    g.v=list(map(tuple,positions(first).reshape(-1,3)))
    o=g.make('Reblert • seccions i tongades',cat,first,187)
    o.shape_key_add(name='Base',from_mix=False)
    for f in range(first+1,last+1):
        key=o.shape_key_add(name='Tongada %03d'%f,from_mix=False)
        key.data.foreach_set('co',positions(f))
        anim(key,'value',[(f-1,0.),(f,1.)]+([(f+1,0.)] if f<last else []))

def castells(cat,at,j):
    # Boards on the actual half-lifts. Keep the stairs accessible between
    # stages and bring in the upper two floors after the lower bracing.
    c=Course('Torretes • bastida de recepció',cat,finish=191)
    a0=1.194*pi if j<0 else 1.646*pi
    da=.2*pi if j<0 else .207*pi
    for k in range(4):
        a=a0+da*k
        p,q=[polar(0,0,0,r,a) for r in (3.873,5.414)]
        start=137+(j+1)*2+k
        for level0 in range(4):
            z=-3.31+2.072*level0
            g=c(start+level0*3,at,drop=0)
            for x,y,z0 in (p,q):
                g.rod((x,y,-9.993 if not level0 else z-1.851),(x,y,z+1.433),.099,'Timber',8)
                if level0==0:g.box((x,y,-9.91),(.671,.728,.2),'Formwork')
                for i in range(3):g.hoop(x,y,z-.048+i*.052,.147,.028,'Rope',9,5)
            g.rod((p[0],p[1],z),(q[0],q[1],z+.01),.091,'Timber',7)
            if k:
                for r0 in (3.869,5.414):
                    g.rod(polar(0,0,z-2.061,r0,a-da),polar(0,0,z+.074,r0,a),.081,'Timber',7)
                    g.rod(polar(0,0,z,r0,a-da),polar(0,0,z,r0,a),.074,'Timber',7)
                for ix,r0 in enumerate((3.981,4.421,4.813,5.223)):
                    g=c(start+1+level0*3+ix//2,at,drop=.034)
                    g.beam(polar(0,0,z+.172,r0,a-da),polar(0,0,z+.173,r0,a),.374,.116,'Formwork')
                if level0==3:g.rod(polar(0,0,z+.97,5.413,a-da),polar(0,0,z+.971,5.413,a),.055,'Timber',7)
    c.build()
