"""Audio pull sheets. Register pitch against A440 rather than assuming a
single octave convention. Find the attack as well as the first sample of
each performance. Leave the beginnings of notes intact in the actual mix.
"""
from pathlib import Path
import soundfile as sf,numpy as np,re,json
from scipy.signal import find_peaks,sosfilt,butter
ROOT=Path(__file__).resolve().parent
def tone(n):return 440.*2.**((n-69.)/12.)
def pitch(name,octave):
    pcs={'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}
    return (int(name[-1])+octave)*12+pcs[name[0]]+(1 if '#' in name else -1 if 'b' in name else 0)
def parse(p):
    a,b=p.stem.split('__')
    midi=None;level=1
    if a=='Organ':
        if 'Blower' in b:return 'air',None,1
        idx=int(re.search('_(\\d{1,3})(?:_|$)',b)[1])
        ped='Pedal' in b;quiet='Quiet' in b
        group='pedal' if ped else 'pipe'
        midi=36+idx-((64 if ped else 122) if quiet else 1)
        level=1 if quiet else 2
    elif a=='Upright_Piano':group='keys';midi=21+2*int(b.split('_')[-1])
    elif a.startswith(('Cello','Viola','Violin','Solo','Harp','TB_hit')):
        group=('pizz' if b.startswith('spic') else 'cello') if a.startswith('Cello') else 'alto' if a.startswith('Viola') else 'vln' if a.startswith('Violin') else 'harp' if a.startswith('Harp') else 'bells' if a.startswith('TB_hit') else 'bass'
        n=re.search('(?:^|_)([A-G][#b]?[0-7])(?:_|$)',b)
        if not n:raise ValueError((a,b))
        midi=pitch(n[1],1 if group=='harp' else 2)
        if 'v2' in b:level=2
    else:
        group='drum' if a.startswith('BDrum') else 'ratchet' if a.startswith('Ratchet') else 'cymbal' if a.startswith('susC') else a.split('_')[0].split('1')[0].lower()
    return group,midi,level
def db(a):return np.round(20.*np.log10(np.maximum(1e-7,a)),2)
def frames(y,sr,t):
    m=int(sr*t)
    return np.sqrt(np.mean(y[:len(y)//m*m].reshape(-1,m)**2,axis=1))
def instrument(p):
    group,midi,level=parse(p)
    x,sr=sf.read(p,dtype='float32',always_2d=True)
    y=x.mean(axis=1);L=len(y)/sr
    y=sosfilt(butter(2,31,fs=sr,output='sos',btype='high'),y)
    e=frames(y,sr,.004);m=e.max()
    thresh=.096 if group in ('vln','alto','bass','cello') else .049
    onset=np.argmax(e>m*thresh)*.004
    peak=np.argmax(e)*.004
    stable=np.sqrt(np.mean(y[int(sr*onset):int(sr*(onset+min(2.,L*.63)))]**2))
    first=np.flatnonzero(e>m*.315)[0]*.004
    v=dict(group=group,approx=midi,vel=level,duration=round(L,4),rms=float(db(stable)),crest=float(db(m)),peak=float(db(abs(x).max())),onset=round(float(onset),4),rise=round(float(first),4),time=round(float(peak),4))
    if not midi:return v
    al=onset+min(.17,.15*L);b=onset+min(2.8,L*.74)
    attack=y[int(sr*al):int(sr*b)]
    fo=tone(midi);n=sr*4
    f=np.abs(np.fft.rfft(attack*np.hanning(len(attack)),n))
    high=find_peaks(f,height=f.max()*.055,distance=9)[0]
    peaks=high[np.argsort(-f[high])[:9]]
    v['peaks']=[float(t)/4 for t in peaks[:5]]
    search=[];weight=[]
    for h in range(1,8):
        hz=fo*h
        if hz>14900:break
        frame=np.arange(max(2,int(hz*4*.971)),int(hz*4*1.03))
        if not len(frame):continue
        ft=f[frame]
        if ft.max()<f.max()*.083:continue
        score=ft**2
        cents=1200*np.log2((score*frame).sum()/score.sum()/(4.*hz))
        search.append(float(cents));weight.append(ft.max()**1.27/h**.42)
    v['tuning']=round(float(np.average(search,weights=weight)),2) if weight else None
    return v
def field(f):
    y,sr=sf.read(f,dtype='float32',always_2d=True)
    xx=y.mean(axis=1)
    del y
    L=len(xx)/sr
    y=sosfilt(butter(2,47,fs=sr,output='sos',btype='high'),xx).astype('f')
    e=frames(y,sr,.01);d=np.maximum(.00001,np.diff(e,prepend=0.))
    peaks=find_peaks(d,distance=28)[0];hits=peaks[np.argsort(-d[peaks])[:21]]
    full=[]
    for i in hits:
        p0=max(.0,i*.01-.05);p1=min(L,i*.01+.12)
        x=y[int(sr*p0):int(sr*p1)]
        sp=np.abs(np.fft.rfft(x*np.hanning(len(x))))**2
        k=np.fft.rfftfreq(len(x),d=1/sr)
        full.append([round(float(i*.01),2),round(float(db(e[i]/e.max())),1),int(np.sum(sp*k)/np.maximum(1e-9,sp.sum()))])
    m=np.sqrt(np.mean(y**2))
    bins=frames(y,sr,.5)
    return dict(length=round(L,3),peak=float(db(np.abs(y).max())),rms=float(db(m)),high=float(db(e.max())),hits=full,bins=[round(float(v),1) for v in db(bins/m)])
if __name__=='__main__':
    d={}
    for p in sorted((ROOT/'orchestra').glob('*.wav')):
        d[p.name]=instrument(p)
    (ROOT/'roll.json').write_text(json.dumps(d,indent=1,ensure_ascii=False))
    a={}
    for p in sorted((ROOT/'fields').glob('*.mp3')):
        a[p.stem]=field(p)
        print(p.stem,a[p.stem]['hits'][:3],flush=True)
    (ROOT/'strikes.json').write_text(json.dumps(a,indent=1,ensure_ascii=False))
