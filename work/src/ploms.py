"""Vila-Grau, Passió. Glazing laid out on separate lancets and petals.
The central rose is fitted to Triptychon (CC0). Use the visible petals of
the adjacent bay as additional templates. Other bays are interpretations.
Preserve the irregular lead lines and the radial direction in the templates.
"""
import numpy as np
from math import cos,sin,pi
def glaziers(A,k):
    uv=A['uv'];result=uv.copy();xyz=A['v']
    tr=A['f'][A['m']>=2].reshape(-1,48,3)
    # Record each bay's border and the separate centre of its fan of triangles.
    rings=np.column_stack((tr[:,:,0],tr[:,0,-1]))
    dev=xyz[rings][:,:,[0,2]]
    cent=dev[:,-1]
    assert len(tr)==55
    petals=[43,44,45,46,47,48,49,53,54,50,51,52]
    # Source clockwise around each rose. The upper arc is behind the gallery
    # in the measured photograph. Retain its coloured light in the nave.
    patterns=[[12,1,3,4,6,0,2,5,12,11,7,10],
              [2,7,5,3,11,12,10,2,6,4,3,1],
              [0,1,2,3,4,5,6,10,0,3,4,12],
              [6,2,0,12,11,10,4,0,5,10,7,1],
              [3,0,1,4,2,6,5,2,12,11,10,0]]
    # Fit the visible outer tip, central tip and half width of each extra
    # pane. Coordinate system of the measured 648 px crop of the CC0 photo.
    study={10:((103.4,85.8),(150.,85.),8.3),
           11:((109.1,117.3),(154.7,97.2),8.7),
           12:((134.3,140.2),(164.1,105.8),9.1)}
    for p,j in enumerate(petals):
        src=patterns[k][p]
        if src==p:continue
        ids=rings[j]
        norm=cent[j]-cent[42]
        norm=norm/np.linalg.norm(norm)
        side=np.array([-norm[1],norm[0]])
        band=dev[j]@norm;across=(dev[j]-cent[j])@side
        frac=.045+.91*(band-band.min())/np.ptp(band)
        width=across/max(abs(across))
        if src in study:
            a,b,r=study[src];a=np.array(a);b=np.array(b)
            tang=(a-b)/np.linalg.norm(a-b)
            loc=b+frac[:,None]*(a-b)+r*.87*width[:,None]*np.array([-tang[1],tang[0]])
            result[ids]=np.array([.114,1.-.405])+loc*(.614/648.)*np.array([1.,-3832./4097.])
        else:
            source=petals[src]
            # Both directed loops start at different corners. Pair the outer
            # tips and remap along the original lead. Keep the edge inside the rebate.
            direction=cent[source]-cent[42]
            src0=np.argmax(dev[source,:-1]@direction)
            dst0=np.argmax(band[:-1])
            iv=rings[source].copy()
            iv[:-1]=np.roll(iv[:-1],dst0-src0)
            fac=.886 if p>6 else .955
            result[ids]=uv[iv[-1]]+fac*(uv[iv]-uv[iv[-1]])
    if k!=2:
        for i,(a,b) in enumerate([(0,6),(6,12),(12,18),(18,24),(24,30),(30,36),(36,42)]):
            for j in range(a,b):
                r=(j-a+k*5+i*3)%6
                iv=rings[a+r]
                dst=rings[j]
                result[dst]=uv[iv[-1]]+(.85+.038*((i+j*k)%3))*(uv[iv]-uv[iv[-1]])
    return result

