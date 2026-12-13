"""A short automation pass on the fireworks, for small mono speakers."""
import soundfile as sf
from pathlib import Path
import numpy as np,os
p=Path(__file__).resolve().parent
out=p/'printK';out.mkdir(exist_ok=True)
m,r=sf.read(p/'printJ'/'musica.wav',dtype='float32')
c,s=sf.read(p/'printJ'/'ciutat.wav',dtype='float32')
assert r==s==48000 and m.shape==c.shape==(r*120,2)
t=np.arange(len(m))/r
def smooth(t):
    a=np.clip(t,0,1)
    return a*a*(3.-2.*a)
e=smooth((t-100.92)/.535)*(1-smooth((t-103.68)/.884))
m*=np.float32(10**(-1.167*e/20))[:,None]
assert np.abs(c+m).max()<.87
sf.write(out/'estereo.wav',m+c,r,subtype='PCM_24')
sf.write(out/'musica.wav',m,r,subtype='FLOAT')
f=out/'ciutat.wav'
if not f.exists():os.link(p/'printJ'/'ciutat.wav',f)
print('Edit complete',sf.info(out/'estereo.wav'))
