"""Ingest verified Freesound files and audition them at a common level."""
from mesura import *
import sys
def add():
    voice=ROOT/'strikes.json'
    d=json.load(open(voice))
    for p in sorted((ROOT/'fields').glob('*.mp3')):
        if p.stem not in d and p.with_suffix('.json').is_file():
            f=field(p);d[p.stem]=f
            print(p.stem,round(f['length'],2),' '.join(str(l[0]) for l in f['hits'][:4]),flush=True)
    voice.write_text(json.dumps(d))
def screen(args):
    import soxr
    a=[]
    sr=24000
    for k in args:
        stem,pos,span=k.split(',')
        with sf.SoundFile(ROOT/'fields'/(stem+'.mp3')) as f:
            f.seek(round(float(pos)*f.samplerate))
            sm=f.read(round(float(span)*f.samplerate),dtype='float32',always_2d=True).mean(axis=1)
            y=soxr.resample(sm,f.samplerate,sr)
            fade=np.linspace(0.,1.,num=300)
            y=y/np.max((np.abs(y).max(),7.*np.sqrt(np.mean(y**2))))
            y[:300]*=fade;y[-300:]*=fade[::-1]
            a.extend((y,np.zeros(7212,'f')))
    sf.write(ROOT/'audition.wav',np.concatenate(a),sr)
if __name__=='__main__':
    if len(sys.argv)==1:add()
    else:screen(sys.argv[1:])

