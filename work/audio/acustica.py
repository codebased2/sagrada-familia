"""Calculate two independent room responses. Approximate graphical reading
of Fig. 3(a), Proceedings of Acoustics 2016 p.5 by the University of
Technology Sydney team. The authors measured decay, not this precise room IR.
The liveness of the score is a separate, much smaller hall. See production.md.
"""
from orfeu import *
from scipy.stats import linregress
def decay(ir,hz):
    x=filt(ir,hz/1.41421,hz*1.41421,4)
    e=np.cumsum((np.sum(x*x,axis=1))[::-1],dtype='d')[::-1]
    d=10.*np.log10(e/e.max()+1e-18)
    sel=np.nonzero((d<-5.)&(d>-25.))[0]
    slope=linregress(sel[::21]/R,d[sel[::21]]).slope
    return round(-60/slope,3)
def generate():
    # The first/last points at 63 and 16 kHz are extrapolations.
    target=np.array([10.56,11.28,11.94,12.63,11.37,8.31,5.12,3.02,1.44])
    bands=[125,250,500,1000,2000,4000,8000]
    wanted=target.copy()
    for repeat in range(3):
        temp=spectral(2010,.0731,.104,target,[-.96,-.56,.51,.75,.0,-1.9,-4.5,-10.7,-19.8])
        reading=np.array([decay(temp,f) for f in bands])
        print('Seated room',repeat,reading,'midband',reading[2:4].mean(),flush=True)
        target[1:-1]*=(wanted[1:-1]/reading)**1.019
    file('space/temple.wav',temp)
    file('space/hall.wav',spectral(1882,.0376,.0281,[2.351,2.643,2.712,2.637,2.452,2.234,1.791,1.379,.665],[-3.,-.8,.91,.0,-.41,-2.1,-3.7,-6.9,-10.]))
    file('space/yard.wav',spectral(1903,.02461,.033,[.91,1.08,1.116,1.015,1.026,.848,.721,.39,.29],[-.8,-.42,.1,.7,.1,-1.1,-3.4,-9.,-15.]))
if __name__=='__main__':generate()
