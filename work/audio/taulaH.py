"""Casa de Llum. Two passages of Scott Buckley's The Miracle of Flight cut
against one physical break. Wind, city tone, labour, strikes and IR returns
carry across the optical cuts. Stereo 48 kHz, integer frames, 24 fps.
"""
from paisatgeH import *
from taula import shave,peak_limiter,level,tp,coeff
from scipy.ndimage import maximum_filter1d,uniform_filter1d
def ride(a,points):
    x,y=zip(*points)
    x=towards(x)
    # Interpolate in dB at a 1.5 kHz control rate, then linear sample ramps.
    s=np.arange(0,len(a)+32,32)
    k=gain(np.interp(s,np.asarray(x)*R,y))
    a*=np.interp(np.arange(len(a)),s,k).astype('f')[:,None]
    return a
def impulse(k):return sf.read(ROOT/'space'/(k+'.wav'),always_2d=True,dtype='float32')[0]
def play():
    track=ROOT/'score/the-miracle-of-flight.mp3'
    a,sr=sf.read(track,always_2d=True,dtype='float32')
    a=soxr.resample(a,sr,R,quality='VHQ')
    def sec(t):return round(t*R)
    # The drop over the workshop leaves only the short reflections.
    into=.527;cut=33.527;pick=34.95;off=86.40
    openMusic=np.zeros((LEN,2),'f')
    clip=a[sec(into):sec(into)+sec(cut)].copy()
    openMusic[:len(clip)]=taper(clip,.29,.197)
    focus=openMusic.copy()
    ride(focus,[(0,-85),(30.91,-75),(32.63,-4),(33.45,-.27)])
    hush=acoustic(filt(focus,93,4624),impulse('hall'))
    bloom=acoustic(filt(focus,98,4210),impulse('temple'))
    op=ride(openMusic+np.float32(hush*.463+bloom*.272),[
    (0,9.378),(4.3,9.214),(6.6,8.364),(9.2,7.21),(17.6,7.076),(21.53,6.06),(27.53,5.741),(30.05,5.867),
    (31.83,5.673),(33.28,4.991),(33.51,.548),(34.78,-1.667),(36.31,-9.676),(37.59,-32.)])
    # The second phrase is unbroken from the damaged models to the last chord.
    stem=np.zeros((LEN,2),'f')
    start=sec(pick)
    stem[start:]=taper(a[sec(pick+off):sec(pick+off)+LEN-start].copy(),2.016,1.938)
    dark=filt(stem[:sec(38.3)],0.,1661.)
    daylight=np.linspace(.0,1.,sec(38.3)-sec(35.36),dtype='f')
    daylight=np.sin(daylight*np.pi*.5)**2
    stem[:sec(35.36)]=dark[:sec(35.36)]
    stem[sec(35.36):sec(38.3)]=dark[sec(35.36):]*(1.-daylight[:,None])+stem[sec(35.36):sec(38.3)]*daylight[:,None]
    ride(stem,[(34,-18.45),(35.19,-13.6),(36.342,-6.897),(37.49,-.92),(39.6,-1.062),(42.74,-.416),
      (45.38,-.897),(46.88,.229),(51.36,-.074),(54.11,-.237),(55.67,-.156),
      (57.28,-.02),(60.62,.33),(62.72,-.749),(66.71,-.865),(68.41,.177),(72.67,-.653),
      (76.712,.37),(80.19,-.31),(83.41,-.471),(86.82,.167),(89.44,.613),(91.826,.211),
      (95.666,.551),(97.477,-2.813),(99.441,-2.29),(101.731,.746),(106.98,1.128),
      (109.577,1.273),(111.724,2.611),(114.72,2.111),(115.99,.0)])
    return np.float32(op+stem)
def matrix(label,out):
    def read(k):
        x,r=sf.read(ROOT/('mix'+label)/(k+'.wav'),always_2d=True,dtype='float32')
        assert r==R and len(x)==LEN and np.isfinite(x).all()
        return x
    program=play()
    arch=impulse('temple');city=impulse('yard')
    site=shave(read('vida'),-18.,.634)*np.float32(gain(1.711))
    tools=shave(read('work'),-16.,.629)*np.float32(gain(.941))
    ride(tools,[(0,.0),(73.812,.0),(74.131,-5.663),(74.294,-6.91),(74.681,.0),(75.887,.0),(76.042,-1.074),(76.21,.0)])
    step=read('llosa')*np.float32(gain(2.366))
    stone=read('weight')*np.float32(gain(1.921))
    inside=read('interior')*np.float32(gain(3.517))
    street=acoustic(tools+stone*.549+site*.139,city)
    foot=acoustic(step+inside*.136,arch)
    fx=(tools+stone+site+inside+step*.799+foot*.69+street*.328)
    fx=ride(fx,[(0,1.73),(2.37,.791),(3.26,1.428),(5.37,.986),(8.511,1.459),(14.58,1.846),
       (18.391,2.129),(20.45,1.899),(26.1,1.218),(29.46,2.11),(32.391,.21),
       (33.491,4.114),(34.834,4.485),(36.67,2.343),(37.823,3.195),(41.135,2.69),
       (45.96,3.148),(49.411,2.856),(52.964,3.473),(55.233,3.84),(57.614,4.236),
       (61.71,4.439),(64.77,4.683),(67.5,2.813),(71.0,2.948),(75.882,2.471),(77.71,3.882),
       (81.1,2.743),(84.963,4.79),(87.568,3.698),(90.404,3.519),(93.82,3.41),
       (96.7,3.931),(98.21,4.075),(100.231,3.191),(103.62,2.957),(106.11,2.37),
       (108.2,3.196),(110.37,3.382),(112.268,3.714),(114.269,2.381),(116.,-1.227)])
    # A crane squeal swells from 5.3 to 5.8 kHz. Duck the top of the site
    # recording while preserving the movement and body under the strings.
    from scipy.signal import sosfiltfilt,butter
    seg=fx[42*R:45*R]
    soft=sosfiltfilt(butter(5,3680.,fs=R,output="sos"),seg,axis=0)
    wet=np.interp(np.arange(len(seg))/R,[0.,.822,.984,1.442,1.719,3.],[0.,0.,.904,.904,0.,0.])
    seg+=np.float32((soft-seg)*wet[:,None])
    ride(fx,[(0.,0.),(41.489,0.),(41.812,-2.654),(42.182,-2.516),(42.637,0.)])
    fx=np.float32(taper(filt(fx,31.),.019,.836))
    program=np.float32(taper(filt(program,21.),.1,.537))
    # The high mallet in the score comes a beat after the chain. Curb only the attack.
    excerpt=program[round(82.067*R):round(82.377*R)]
    padding=filt(excerpt.copy(),3542.)
    y=np.arange(len(excerpt))/R
    excerpt-=padding*(.314*np.exp(-((y-.145)/.0487)**2))[:,None]
    stereo_mix=program+fx
    print('dry',level(program),level(fx),level(stereo_mix),db(abs(stereo_mix).max()),flush=True)
    frames=np.sqrt(np.mean(stereo_mix.reshape(LEN//F,-1)**2,axis=1))
    d=20.*np.log10(np.maximum(frames,1.e-7))
    strength=uniform_filter1d(maximum_filter1d(d,size=11,origin=2),size=19)
    offset=np.maximum(strength+19.47,0.)*.277
    g0=gain(-np.interp(np.arange(LEN),np.arange(len(offset))*F+1000,offset)).astype('f')
    stereo_mix*=g0[:,None]
    original=level(stereo_mix)
    desired=-16.2
    scale=gain(desired-original)
    mix,light=peak_limiter(np.float32(stereo_mix*scale),gain(-2.21))
    peak=float(db(np.max(tp(mix))))
    applied=min(-1.97-peak,desired-level(mix))
    mix*=gain(applied)
    final=g0*scale*light*gain(applied)
    print('mixed',level(mix),'true peak dBTP',float(db(np.max(tp(mix)))),'ceiling gain dB',np.min(db(light)),'percent limited',float(np.mean(light<.96)*100),'corr',coeff(mix),flush=True)
    assert abs((program+fx)*final[:,None]-mix).max()<.0001
    target=ROOT/('print'+out)
    target.mkdir(exist_ok=True)
    sf.write(target/'estereo.wav',mix,R,subtype='PCM_24')
    for k,x in [('musica',program),('ciutat',fx)]:file(target/(k+'.wav'),x*final[:,None])
    frames=np.sqrt(np.mean(mix.reshape(LEN//F,-1)**2,axis=1))
    rec=dict(rms=db(frames).tolist(),level=level(mix),tp=peak+applied,gain=[float(i) for i in db(final[::F])])
    (target/'bus.json').write_text(json.dumps(rec))
    for x in [program*final[:,None],fx*final[:,None],mix]:
        dbx=db(np.sqrt(np.mean(x.reshape(60,-1)**2,axis=1)))
        print('2 sec RMS',' '.join(str(int(np.round(q))) for q in dbx))
    for k in timeline:
        a,b=[takes[k][x] for x in ['start','stop']]
        seg=mix[a*F:b*F]
        print(k,'%.2fs LUFS %6.2f dBFS %6.1f corr %.2f'%(a/FPS,level(seg),float(db(abs(seg).max())),coeff(seg)))
if __name__=='__main__':matrix(*sys.argv[1:3])

