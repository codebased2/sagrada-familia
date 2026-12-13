"""Offline mix. Print in stereo with phase-coherent gain, a true-peak
lookahead and a separate dialogue-free music and effects pair at mix level.
Input files are float32, project timebase is 24/1 and 48 kHz.
"""
from orfeu import *
from scipy.ndimage import maximum_filter1d,uniform_filter1d
from scipy.signal import sosfilt
import pyloudnorm as pyln
meter=pyln.Meter(R)
def level(x):return float(meter.integrated_loudness(x))
def coeff(x):return float((x[:,0]@x[:,1])/(np.linalg.norm(x[:,0])*np.linalg.norm(x[:,1])+1e-14))
def tp(x):
    y=soxr.resample(x,R,R*4,quality='VHQ')
    return np.max(np.abs(y).reshape(-1,4,2),axis=(1,2))
def peak_limiter(x,ceiling):
    # A short anticipatory window, 50 ms release bridge. Every channel
    # follows the same 4x peak so the stereo image stays centred.
    peaks=tp(x)
    gain0=ceiling/np.maximum(peaks,ceiling)
    low=1.-maximum_filter1d(1.-gain0,size=675,origin=62)
    slow=1.-maximum_filter1d(1.-np.sqrt(gain0),size=2675,origin=896)
    knee=uniform_filter1d(low,size=346)
    full=uniform_filter1d(slow,size=769)
    g=uniform_filter1d(np.minimum(knee,full),size=139)
    return x*g[:,None],g
def shave(x,mark=-13.,thresh=.392):
    tap=gain(mark);p=np.maximum(abs(x).max(axis=1),1.e-7)
    m=maximum_filter1d(p,size=788)
    g=uniform_filter1d(np.minimum(1.,(tap/m)**thresh),size=549)
    return g[:,None]*x
def matrix(label,out):
    def read(k):
        x,r=sf.read(ROOT/('mix'+label)/(k+'.wav'),always_2d=True,dtype='float32')
        assert r==R and len(x)==LEN and np.isfinite(x).all()
        return x
    def space(k):return sf.read(ROOT/'space'/(k+'.wav'),always_2d=True,dtype='float32')[0]
    arch=space('temple');city=space('yard');stage=space('hall')
    bows=read('choir')
    keys=read('felt')*gain(3.1)
    drums=read('drums')*gain(.6)
    bells=read('chime')*gain(2.931)
    plucks=read('wood')*gain(.243)
    organ=read('orgue')*gain(.79)
    site=read('vida')*gain(1.74)
    tools=shave(read('work'),-15.,.53)*gain(.532)
    step=read('llosa')*gain(2.764)
    stone=read('weight')*gain(1.137)
    inside=read('interior')*gain(2.67)
    # The close Foley and the stone get a short, hard reflection from the
    # yard. The last two tools in the tower bleed into the new acoustic.
    street=acoustic(tools+stone*.571+site*.117,city)
    foot=acoustic(step,arch)
    fx=(tools+stone+site+inside+step*.716+foot*.799+street*.346)
    fx=ramp_f(fx,[(1,1.69),(67,1.07),(152,.68),(245,.1),(267,.793),(400,.62),(454,.48),(525,-1.1),(529,1.46),(571,1.061),(579,.5),(769,.713),(802,.71),(842,.31),(915,.196),(951,.4),(1002,.561),(1043,.639),(1177,1.273),(1210,.751),(1278,.224),(1300,-1.235),(1318,-1.091),(1421,.741),(1441,.861)])
    hall=acoustic(bows*.823+keys*.794+plucks*.728+drums*.647+bells*.893,stage)
    air=acoustic(organ*.916+bells*.531+keys*.103,arch)
    # A moment of absence through the workshop. The reverberation remains
    # after the final high note. Do not build a continuous pad under it.
    program=bows+keys+plucks+drums+bells+organ*.803+hall*.467+air*.691
    program=ramp_f(program,[(1,1.15),(49,1.26),(87,1.144),(176,1.592),(255,.463),(330,.12),(457,-.157),(517,.183),(526,-3.116),(532,-9.199),(557,-6.723),(571,-1.461),(584,.3),(752,.024),(802,.0),(825,-2.186),(840,-3.591),(849,1.137),(882,.971),(959,1.681),(1009,1.156),(1084,.939),(1096,1.861),(1149,.616),(1206,.117),(1266,-.81),(1294,-1.971),(1324,-1.641),(1354,-1.117),(1369,-.928),(1386,-1.402),(1411,-.341),(1436,-.821)])
    fx=taper(filt(fx,31.),.012,.549)
    program=taper(filt(program,26.),.159,.976)
    # Balance the short, dense section without pulling up the deliberate
    # silences or narrowing a left-to-right movement in the sound field.
    stereo_mix=program+fx
    print('dry',level(program),level(fx),level(stereo_mix),db(abs(stereo_mix).max()),flush=True)
    frames=np.sqrt(np.mean(stereo_mix.reshape(1440,-1)**2,axis=1))
    d=20.*np.log10(np.maximum(frames,1.e-7))
    strength=uniform_filter1d(maximum_filter1d(d,size=10,origin=2),size=13)
    offset=np.maximum(strength+21.7,0.)*.381
    g0=gain(-np.interp(np.arange(LEN),np.arange(1440)*F+1000,offset)).astype('f')
    stereo_mix*=g0[:,None]
    original=level(stereo_mix)
    desired=-16.54
    scale=gain(desired-original)
    mix,light=peak_limiter(np.float32(stereo_mix*scale),gain(-2.16))
    peak=float(db(np.max(tp(mix))))
    applied=min(-1.84-peak,desired-level(mix))
    mix*=gain(applied)
    final=g0*scale*light*gain(applied)
    print('mixed',level(mix),'true peak dBTP',float(db(np.max(tp(mix)))),'ceiling gain dB',np.min(db(light)),'percent limited',float(np.mean(light<.96)*100),'corr',coeff(mix),flush=True)
    assert abs((program+fx)*final[:,None]-mix).max()<.0001
    target=ROOT/('print'+out)
    target.mkdir(exist_ok=True)
    sf.write(target/'estereo.wav',mix,R,subtype='PCM_24')
    for k,x in [('musica',program),('ciutat',fx)]:
        file(target/(k+'.wav'),x*final[:,None])
    frames=np.sqrt(np.mean(mix.reshape(1440,-1)**2,axis=1))
    rec=dict(rms=db(frames).tolist(),level=level(mix),tp=peak+applied,gain=[float(i) for i in db(final[::F])])
    (target/'bus.json').write_text(json.dumps(rec))
    for x in [program*final[:,None],fx*final[:,None],mix]:
        dbx=db(np.sqrt(np.mean(x.reshape(30,-1)**2,axis=1)))
        print('2 sec RMS',' '.join(str(int(np.round(q))) for q in dbx))
    for a,b in [(1,71),(270,326),(527,576),(804,844),(844,933),(933,1013),(1094,1116),(1163,1201),(1278,1310),(1310,1369),(1369,1441)]:
        seg=mix[num(a):num(b)]
        print(a,b-1,'LUFS %6.2f dBFS %6.1f corr %.2f'%(level(seg),float(db(abs(seg).max())),coeff(seg)))
if __name__=='__main__':matrix(*sys.argv[1:3])
