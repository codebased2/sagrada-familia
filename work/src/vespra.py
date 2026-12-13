"""Small groups and open paths across the light. Two separate full-stride tracks
use their own calibrated displacement. Camera-facing walkers do not share a mesh."""
from vidre import *
from public import guest
from silenci import observe

def visit3():
    # Main foreground walk toward the choir and parallel, opposite return.
    from performance import play
    play(PEOPLE,(-13.327,-31.072,-.001),-1.886,'travessa',1.646,922,1020,922,88)
    play(PEOPLE,(-14.893,-22.193,.003),-.421,'reposa',1.619,929,1019,933,79)
    guest('leisure',(-11.716,-27.711,.006),.127,1.794,965,'745241',311,.804,17.742)
    from vivian import visitor
    visitor((-13.027,-34.758,-.0015),-1.736,1.688)
    guest('talk',(-13.626,-20.322,.004),1.647,1.663,979,'415372',313,.918,65.171)
    for k,p in enumerate([
        ('old-woman-with-cane',-17.921,-25.411,-2.437,1.547,.359),
        ('man-in-winter-coat',-17.44,-25.971,-1.922,1.808,.385),
        ('young-man-in-leather-jacket',-12.625,-20.266,-1.342,1.796,.102),
        ('middle-aged-man',-12.956,-21.169,-2.621,1.783,.175),
        ('man-in-sweater',-10.176,-14.617,-1.927,1.793,.115),
        ('man-in-denim-jacket',-19.603,-22.933,.352,1.672,.119),
        ('man-in-bomber-jacket',-17.389,-36.248,-1.854,1.769,.572),
        ('woman-in-winter-coat',-16.826,-35.816,-1.371,1.511,.189),
    ]):
        name,x,y,a,h,b=p
        observe(name,x,y,a,h,k+321,b)
    from bancs import seated
    seated([(-1,27,1,-.301,'sitw','4a3946',-.149,1.34),
            (-1,26,0,.351,'sitn','47614b',.119,1.331),
            (-1,25,1,.347,'sitb','665745',-.311,1.385),
            (-1,20,1,.152,'sitb','4b6071',-.322,1.376),
            (1,16,0,-.207,'sitw','7a3c39',.147,1.342)])
def windows():
    # Mixed daylight and the concealed halogens in each triangular bell. In the
    # long shot they behave like practicals reflected by the soffit of the gallery.
    for j,y in enumerate(NAVE_Y):
        if not j:continue
        for s in [-1,1]:
            lamp('Passera • llum rebotada','AREA',(s*19.918,y,14.456),(s*22.881,y,6.671),69.47,'ffecba',2.634)
            for k in [-1,1]:
                p=(s*20.016,y+2.053*k,14.576)
                q=(s*22.558,y+k*3.61,5.931)
                lamp('Tros de llum','AREA',p,q,36.053,'ffe3ae',1.296)
    for s in [-1,1]:
        lamp('Llum del creuer','AREA',(s*23.42,2.391,13.911),(s*8.469,-12.294,3.834),2472.671,'ffac61' if s<0 else '337cff',7.094)
        lamp('Altres finestres','AREA',(s*10.0,19.211,28.081),(s*11.631,-20.801,4.18),3811.029,'d1dbff',9.859)

