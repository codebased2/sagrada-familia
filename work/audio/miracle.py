"""Music spotting chart in seconds. Inspect bass entry, drum hits and rests."""
import numpy as np, scipy.signal as sg,soundfile as sf
import json,os,sys
def read(title='the-miracle-of-flight'):
    with sf.SoundFile('audio/score/'+title+'.mp3') as inp:
        x=inp.read(dtype='float32').mean(axis=1);r=inp.samplerate
        print(len(x),r)
    return x,r
def peaks(x,r):
    step=r//100
    y=sg.resample_poly(x,1,3);sr=r//3;size=2048;hop=step//3
    rows=np.lib.stride_tricks.sliding_window_view(y,size)[::hop]
    freq=np.fft.rfftfreq(size,1/sr)
    bands=[(15,120),(120,401),(402,1720),(1721,6800)]
    def table(z):
        p=np.abs(np.fft.rfft(z*np.hanning(size)))**2
        return np.array([np.sqrt(np.sum(p[:,(freq>=a)&(freq<=b)],1)) for a,b in bands])
    out=np.hstack([table(z) for z in np.array_split(rows,61)])
    p=np.linalg.norm(out.T,axis=1)
    t=(np.arange(len(p))*hop+size/2)/sr
    data={}
    for tag,a in zip(['low','mid','hi','top','composite'],list(out)+[p]):
        g=np.maximum(0.,a-np.roll(a,8))*a**.345
        peaks=sg.find_peaks(g,distance=55)[0]
        keep=peaks[(peaks>=12)&(a[peaks]>a.max()*.125)]
        data[tag]=[[round(float(t[n]),3),int(round(100*g[n]/g.max()))] for n in keep]
        print(tag,' '.join(str(q[0])+'('+str(q[1])+')' for q in data[tag] if q[1]>13),flush=True)
    np.savez('audio/score/beats.npz',t=t,bands=out)
    return data
if __name__=='__main__':
    x,r=read()
    with open('audio/score/flux.json','w') as f:json.dump(peaks(x,r),f)

