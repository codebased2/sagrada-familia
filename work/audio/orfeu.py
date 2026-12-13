"""A small offline scoring stage. Frame 1 is the beginning of the first
exposure. All event times are frame numbers, with floating point offsets in
frames. Render to 48 kHz so there are exactly 2000 samples per exposure.
The sample library is the CC0 VSCO 2 Community Edition.
"""
import numpy as np
from scipy.signal import butter,sosfilt,oaconvolve
from pathlib import Path
import soundfile as sf,soxr,sys,json,math,functools
from functools import lru_cache
from mesura import db,tone
ROOT=Path(__file__).resolve().parent
ROLL=json.loads((ROOT/'roll.json').read_text())
STRIKES=json.loads((ROOT/'strikes.json').read_text())
R=48000
F=2000
LEN=1440*F
def num(f):return int(round((f-1.)*F))
def gain(d):return 10.**(np.asarray(d)/20.)
def rms(x):return np.sqrt(np.mean(np.square(x),dtype='d')+1.e-16)
def file(path,x):
    path=ROOT/path
    path.parent.mkdir(parents=True,exist_ok=True)
    sf.write(path,np.asarray(x,dtype='f'),R,subtype='FLOAT')
def taper(x,a=.005,b=.04):
    a=int(a*R);b=int(b*R)
    for n,t in [(a,0),(b,1)]:
        if n>0:
            n=min(n,len(x))
            u=np.linspace(.0,1.,n,dtype='f')
            fade=(np.sin(u*(math.pi/2.))**2).reshape((-1,)+(1,)*(x.ndim-1))
            if t==1:x[-n:]*=fade[::-1]
            else:x[:n]*=fade
    return x
def filt(x,lo=0,hi=0,n=2):
    if lo and hi:
        sos=butter(n,[lo,hi],fs=R,btype='bandpass',output='sos')
    elif lo:sos=butter(n,lo,fs=R,btype='highpass',output='sos')
    elif hi:sos=butter(n,hi,fs=R,btype='lowpass',output='sos')
    else:return x
    return sosfilt(sos,x,axis=0).astype('f')
def shape(x,curve):
    u,v=zip(*curve)
    y=np.interp(np.arange(len(x)),np.multiply(u,len(x)-1),v)
    x*=gain(y).reshape((-1,)+(1,)*(x.ndim-1))
    return x
def stereo(x,pan=0.,spread=1.):
    if x.ndim==1:x=x[:,None]
    if x.shape[1]!=2:x=np.repeat(x,2,axis=1)
    if spread!=1:
        dry=x.mean(axis=1,keepdims=True)
        x=dry+(x-dry)*spread
    if type(pan) in (list,tuple):
        p=np.linspace(pan[0],pan[1],len(x),dtype='f')
        # Distance and perspective. Keep the equal-power sum as the cart passes.
        a=(p+1.)*.25*math.pi
        x=x*np.column_stack((np.cos(a)*1.41421356,np.sin(a)*1.41421356))
    elif pan:
        a=(1.+pan)*.25*math.pi
        x=x*np.array([math.cos(a)*1.41421356,math.sin(a)*1.41421356],dtype='f')
    return x
def ramp_f(x,curve):
    u,v=zip(*curve)
    x*=gain(np.interp(np.arange(len(x)),[num(i) for i in u],v)).astype('f').reshape((-1,)+(1,)*(x.ndim-1))
    return x
@lru_cache(57)
def load(name):
    a,sr=sf.read(ROOT/'orchestra'/name,dtype='float32',always_2d=True)
    return a,sr
def resample(x,sr,rate):
    if sr==R and abs(rate-1.)<1.e-6:return x.copy()
    return soxr.resample(x,sr*rate,R,quality='HQ')
def mixin(out,x,k,scale=1.):
    i=max(0,-k);m=max(k,0);n=min(len(out)-m,len(x)-i)
    if n>0:out[m:m+n]+=x[i:i+n]*scale
def normal(x,seconds=.11,relative=.15):
    # Mean of the loudest fraction of 110 ms windows. Normalising the RMS of
    # an entire percussive tail makes the attack vary with its sampled length.
    m=min(len(x),max(1,round(R*seconds)))
    e=np.mean(x[:len(x)//m*m].reshape(len(x)//m,-1)**2,axis=1)
    return np.sqrt(np.sort(e)[-max(1,round(relative*len(e))):].mean()+1.e-15)
def spectral(tail,early,peak,rt,slope):
    # Independent-octave diffuse exponentials with a common propagation delay.
    # rt here is T20 extrapolated to a 60 dB drop. No phase-coherent repetition.
    r=np.random.default_rng(tail)
    n=int((max(rt)*.914+early)*R)
    t=np.arange(n,dtype='f')/R
    a=np.clip(t-early,.0,None)
    hall=np.zeros((n,2),dtype='f')
    for hz,tau,color in zip([63,125,250,500,1000,2000,4000,8000,16000],rt,slope):
        noise=r.standard_normal((n,2),dtype=np.float32)
        sub=filt(noise,hz/1.414,min(21300.,hz*1.414),2)
        if hz<530:
            sub[:,1]=.616*sub[:,1]+.787*sub[:,0]
        envelope=(1.-np.exp(-a/peak))*np.exp(-6.907755*a/tau)
        sub*=envelope[:,None]
        hall+=gain(color)*sub/math.sqrt(tau)
    # Mix discrete first reflections independently of the diffuse field.
    hall/=np.linalg.norm(hall,axis=0,keepdims=True).clip(1.e-10)
    prop=np.zeros_like(hall)
    for i,ratio in enumerate([.633,.979,1.38,1.537,1.98,2.68,4.24]):
        delay=int(R*ratio*early)
        pan=r.uniform(-1.,1.)
        amp=.463*math.exp(-ratio*.541)*(-1. if i in (1,2,5) else 1.)
        for j,k in enumerate((-1.,1.)):
            prop[delay-round(k*pan*R*.00032),j]=amp*(1.+.364*k*pan)
    hall+=filt(prop,62,7412)
    hall/=np.linalg.norm(hall,axis=0,keepdims=True).clip(1.e-10)
    return taper(hall,.0002,.19)
def acoustic(x,ir):
    # Stereo-to-stereo reflection field. The common part stays in the middle.
    dry=x*.64+x.mean(1,keepdims=True)*.36
    return np.stack([oaconvolve(dry[:,j],ir[:,j],mode='full')[:LEN] for j in range(2)],axis=1)
class Session:
    def __init__(self,seed):
        self.r=np.random.default_rng(seed)
        self.tracks={}
        self.events=[]
    def __getitem__(self,name):
        if name not in self.tracks:self.tracks[name]=np.zeros((LEN,2),np.float32)
        return self.tracks[name]
    def place(self,track,x,at,lev,pan=0.,width=1.,offset=.0,ref=None,meta=None):
        y=stereo(x,pan,width)
        if ref is None:ref=normal(y)
        out=self[track]
        k=num(at)-round(R*offset)
        d=gain(lev)/max(ref,1.e-8)
        mixin(out,y,k,d)
        if meta is None:meta={}
        self.events.append(dict(track=track,frame=round(float(at),4),dur=round(len(x)/R,5),gain=round(lev,3),peak=float(db(y.max()*d)),**meta))
    def note(self,ins,at,end,midi,amp,pan=None,rise=None,tail=None,vel=1,drift=.0,track=None,boost=None,curve=None,detune=0.,octaves=.0,sub=None,high=0):
        if end<=at:raise ValueError((ins,at,end,midi))
        wind=ins in ('cello','bass','alto','vln','pipe','pedal')
        if pan==None:pan={'keys':-.163,'harp':.236,'bass':.101,'cello':.284,'alto':-.096,'vln':-.331,'pizz':.182,'bells':-.046}.get(ins,.0)
        if track is None:track={'pizz':'wood','keys':'felt','harp':'felt','bells':'chime'}.get(ins,'choir' if wind else 'drums')
        if rise==None:rise=.121 if wind else .0013
        if tail==None:tail=.354 if wind else .394 if ins in ('keys','harp','bells') else .152
        rng=self.r
        delay=rng.normal()*.0082 if wind else rng.normal()*.0038
        pos=[(k,v) for k,v in ROLL.items() if v['group']==ins and (sub==None or sub in k)]
        if midi is not None:
            def diff(t):
                key,q=t
                return (abs(midi-q['approx'])+.017*(q['approx']<midi)+(17. if ins in ('pipe','pedal') else .309)*(vel!=q['vel'])+.09*min(3.,max(.0,q['rise']-.314)))
            k,v=min(pos,key=diff)
        else:k,v=pos[int(rng.integers(len(pos)))]
        cents=np.clip(v.get('tuning') or 0.,-18.,18.)*(.66 if ins=='keys' else .93)
        if ins=='bells':cents*=.21
        rate=2.**(((midi-v['approx'] if midi is not None else .0)+detune*.01+(.0 if midi is None else -.01*cents)+drift*rng.normal())/12.+octaves)
        y,sr=load(k)
        # Preserve the attack, but compensate for the distance between the
        # bow touching and the note speaking. Keep the tail of long sustains.
        offset=(min(v['onset']+.135,.7*v['rise']+.3*v['onset']) if wind else v['onset'])/rate
        if ins=='cymbal':offset=v['time']/rate
        length=(end-at)/24.+offset
        raw=y[:int(math.ceil(sr*rate*length))+3]
        x=resample(raw,sr,rate)
        if boost!=None:x=filt(x,boost,high)
        elif high:x=filt(x,0,high)
        x=x[:max(1,int(length*R))]
        ref=normal(x,.141 if wind else .093,.291 if wind else .042)
        taper(x,rise,min(.57*len(x)/R,tail))
        if curve is not None:shape(x,curve)
        if wind and curve is None:shape(x,[(0,-2.8),(.23,-.7),(.59,.11),(.87,-.81),(1,-2.4)])
        self.place(track,x,at+24*delay,amp,pan,.862 if wind else .793,offset,ref,dict(source=k,pitch=midi,ratio=round(float(rate),6)))
