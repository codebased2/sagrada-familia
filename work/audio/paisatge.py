"""La ciutat. Field recordings, matched material impacts, hand-synchronised
city and building activity. Keep source offsets with each event. Separate
the optional CC BY documentary cues from the all-CC0 cut of the soundtrack.
"""
from orfeu import *
def cut(s,doc=False):
    def scene(k,start,end,at,lev,pan=.0,width=1.,rate=1.,fade=(.091,.17),lo=55.,hi=9000.,track='vida',curve=None,offset=0.,reverse=False):
        m=json.load(open(ROOT/'fields'/(str(k)+'.json')))
        assert 'zero/1.0/' in m['license'] or doc and 'licenses/by/' in m['license']
        t=STRIKES[str(k)]['length']
        dur=(end-start)/24.
        assert at<t and at>=0,(k,at,t)
        with sf.SoundFile(ROOT/'fields'/(str(k)+'.mp3')) as a:
            sr=a.samplerate;a.seek(round(at*sr))
            y=a.read(int(math.ceil(sr*dur*rate)),dtype='float32',always_2d=True)
        if reverse:y=y[::-1].copy()
        x=resample(y,sr,rate)
        x=filt(x,lo,hi)
        if curve:shape(x,curve)
        ref=normal(x,.081,.11)
        taper(x,*fade)
        s.place(track,x,start,lev,pan,width,offset,ref,dict(source=k,clipIn=round(at,6),ratio=rate,flip=reverse))
    def sync(k,at,peak,lev,pan=.0,rate=1.,pre=.109,post=.531,hi=9400.,lo=46.,track='work',width=.78):
        begin=peak-pre
        scene(k,at,at+24*(pre+post)/rate,begin,lev,pan,width,rate,(min(.066,pre/rate*.76),min(.499,.68*post/rate)),lo,hi,track,offset=pre/rate)
    def weight(at,v,seed,d=.683,axis=0.):
        # Dull component of the impact. Two damped stone modes over a very
        # short displaced-air impulse. Constant onset polarity across the cut.
        rng=np.random.default_rng(seed)
        t=np.arange(round(d*R),dtype='f')/R
        a=rng.uniform(.921,1.024)
        x=(np.sin(math.tau*(t*46.71*a+.541*(1.-np.exp(-37.*t))))*np.exp(-7.307*t)
            +.51*np.sin(math.tau*77.83*a*t+.23)*np.exp(-11.781*t)
            +.296*np.sin(math.tau*164.18*a*t+.62)*np.exp(-24.397*t))
        hiss=filt(rng.standard_normal(len(t),dtype='f'),61.,481.,3)
        x=x+3.331*hiss*np.exp(-16.17*t)
        taper(x,.005,.163)
        s.place('weight',x,at,v,axis,.137,meta=dict(source='inertia',length=d))
    # The first stone. Start on the timber, not with an opening logo.
    scene(845257,1,196,45.912,-42.473,pan=-.239,width=1.19,fade=(.119,1.71),lo=684.,hi=8916.)
    scene(581287,1,88,6.49,-40.833,pan=.361,width=.708,fade=(.201,1.1),lo=98,hi=1764)
    scene(438350,1,54,22.981,-31.71,(.016,.376),.629,.812,(.044,.218),91,5813,'work')
    scene(394222,2,57,.562,-31.963,(-.032,-.137),.558,.629,(.227,.169),71,4961,'work')
    scene(812116,1,74,3.411,-37.64,-.538,.69,.938,(.143,.471),134,3821,'work')
    scene(802689,34,74,19.116,-32.35,.182,.877,.737,(.401,.33),71,7285,'work')
    sync(703248,52.6,.101,-30.612,.092,.527,pre=.091,post=.646,hi=4372.)
    sync(843339,53.11,3.211,-27.49,-.127,.729,post=.711,hi=3982.)
    sync(487084,55.33,17.88,-36.547,.19,.797,post=.45)
    weight(52.89,-24.932,1882)
    scene(581284,58,258,50.081,-40.731,pan=.082,fade=(1.01,1.81),lo=671,hi=8329)
    scene(437103,71,158,8.313,-40.156,(.382,-.141),.517,.913,(.517,.715),88,3279)
    # The pulse is first played by the tools, then passed to the low strings.
    for f,pv,lev,pan in [(70.7,14.36,-32.41,-.383),(86.94,14.91,-35.48,-.286),(102.84,15.38,-35.116,-.197),(111.73,8.42,-38.,-.139),(136.89,19.57,-35.42,.124),(169.29,22.73,-39.,.322)]:
        sync(675978,f,pv,lev,pan,rate=.82+.071*math.sin(f*1.21),post=.394,hi=5971)
    scene(170614,76,108,3.156,-40.441,(.343,.152),.759,.579,(.169,.261),143.,6914,'work')
    scene(812116,111,183,17.916,-39.84,.16,.917,.986,(.341,.622),133,4982,'work')
    scene(479797,154,235,6.016,-41.611,(.339,-.472),.863,.932,(.633,.873),118,3524)
    scene(581287,157,272,46.01,-36.61,(-.113,.163),1.128,1.,(1.034,.713),85,2034)
    scene(480048,181,234,11.871,-35.358,(.411,.312),.734,.813,(.197,.912),51,3493,'work')
    scene(487084,186,240,12.997,-35.877,-.146,.53,.876,(.17,.69),113,5138,'work')
    # Stone car crossing the lens. A different set of bearings passes below
    # the platform as the load rises.
    scene(480042,258,313,25.685,-30.517,(-.518,.421),.74,.749,(.321,.521),53,4987,'work')
    scene(437078,265,307,9.773,-32.74,(-.067,.346),.68,.933,(.171,.33),48,2346,'work')
    scene(231851,273,300,.127,-37.83,(-.317,.195),.614,.933,(.071,.127),86,4621,'work')
    sync(487084,270.15,20.216,-35.88,-.311,.546,post=.233,hi=6132)
    scene(394222,286,328,11.712,-33.21,(.178,-.313),.742,.756,(.422,.283),98,6614,'work')
    scene(438350,298,349,26.596,-33.917,-.391,.782,.941,(.266,.897),79,3678,'work')
    scene(812116,308,405,30.876,-38.41,(-.387,.009),.69,1.077,(.481,.776),187,5381,'work')
    scene(581287,319,489,9.942,-38.551,(.216,-.172),1.106,.821,(1.56,1.39),84,2019)
    scene(845257,324,433,61.071,-43.817,pan=.43,width=1.02,fade=(.81,1.11),lo=841,hi=8731)
    # Joinery sequence.
    scene(170614,391,437,22.781,-37.731,(.53,-.266),.871,.571,(.239,.691),211,6952,'work')
    scene(438350,389,454,46.163,-32.12,(.129,-.037),.967,.83,(.31,.653),90,4183,'work')
    for j,f in enumerate((394.96,407.2,414.21,420.45,429.13,442.77)):
        sync(389692,f,[1.5,2.2,5.96,5.43,4.77,1.09][j],-38.34+(j%3),pan=-.361+.084*j,rate=.39+.031*(j%2),pre=.064,post=.169,hi=7973.)
    scene(675978,408,465,17.856,-36.32,.217,.687,.813,(.412,.791),119,5587,'work')
    scene(581287,442,529,47.891,-37.447,(.151,-.193),1.166,.864,(.98,.457),88,2891)
    scene(13583,465,536,12.284,-37.771,.148,.896,1.024,(.298,.486),135,2682)
    # July 1936 is seen after the damage. Distant impact, a few grains on
    # plaster, then the air in the room. No sensational fire or battle scene.
    sync(703247,526.72,.115,-34.628,-.139,.583,pre=.097,post=1.319,lo=38.,hi=1234.)
    weight(526.85,-32.441,1936,d=1.213)
    scene(581287,524,594,37.431,-44.381,.082,.734,.744,(.241,.861),134.,587.)
    sync(843339,535.43,1.444,-44.7,.219,.812,post=.769,hi=4789.)
    sync(802689,550.18,9.76,-45.618,.12,.521,post=.462,hi=3852.)
    # The neighbourhood returns first. Cranes and hoists replace timber.
    scene(686013,564,762,65.393,-38.141,pan=-.063,width=1.19,fade=(.945,1.211),lo=85,hi=4329)
    scene(581285,571,662,51.451,-40.797,(.623,-.392),.711,1.,(.452,.968),74,3203)
    scene(487084,589,661,2.013,-37.652,(-.274,.24),.866,.921,(.479,.527),74,4933,'work')
    scene(394222,605,650,6.903,-36.774,(.256,-.168),.862,.699,(.339,.572),131,4714,'work')
    if doc:
        scene(60575,590,700,48.731,-37.071,.126,1.02,.952,(.823,1.27),87,3918)
    else:
        scene(812116,582,673,36.691,-38.189,.263,.953,.927,(.991,1.11),103,4472,'work')
    sync(802689,626,17.834,-33.472,-.056,.823,post=.817,hi=4271)
    weight(629,-33.16,1957)
    scene(581287,653,735,53.769,-35.417,(.273,-.085),.832,.753,(1.084,1.379),115.,1861.)
    scene(325150,669,752,9.71,-42.137,-.167,.952,1.,(.861,.98),174,3184)
    scene(487084,702,759,15.432,-35.934,-.027,.937,.726,(.097,.516),117,4843,'work')
    scene(675978,725,805,6.214,-35.538,(.234,-.21),.74,1.121,(.32,.783),134,5282,'work')
    scene(394222,739,790,.837,-33.17,.127,.961,.819,(.51,.713),78,4231,'work')
    scene(170614,757,816,8.842,-38.312,(-.41,.217),.531,.492,(.428,.832),203,6182,'work')
    sync(487084,771.51,20.21,-34.29,.329,.773,post=.467)
    sync(675978,808.92,9.861,-32.312,-.128,.632,post=.616,hi=6471.,track='llosa')
    sync(487084,817.63,17.881,-34.761,.143,.674,post=.86,hi=5927.,track='llosa')
    # As the ceiling closes, the last hammer blow and footsteps pass through
    # an artificial IR derived from the published octave-band decay.
    scene(241715,813,1024,28.543,-35.319,.0,1.116,1.,(1.379,.831),86,6534,'interior',curve=[(0,-3.),(.24,1.24),(.699,-.26),(1.,-1.61)])
    scene(325150,900,1015,13.174,-41.687,(.142,-.273),.838,1.,(.867,.871),226,4631,'interior')
    for f,t,l,p in [(927,2.6,-38.73,-.34),(938.38,3.4,-36.988,.38),(946.51,1.88,-38.4,.214),(955.74,.29,-39.74,.08),(965.28,.85,-42.013,-.08)]:
        sync(231851,f,t,l,p,.984,pre=.081,post=.231,hi=5723.,lo=81.,track='llosa')
    # From stained glass to the new tower, looking out at the Mediterranean.
    scene(686013,1006,1212,94.127,-37.96,-.064,1.171,1.,(.461,1.272),89.,4942.)
    scene(581287,1011,1119,46.921,-35.929,(.0,-.196),.846,.859,(.362,1.033),98,3584)
    scene(170614,1009,1045,14.911,-36.472,.234,.671,.634,(.157,.477),157,6201,'work')
    sync(843339,1029,6.175,-32.291,-.041,.682,post=.397,hi=4543)
    weight(1029,-29.719,2018)
    sync(487084,1036.66,13.34,-38.12,.21,.841,post=.42)
    sync(487084,1066.79,20.21,-32.498,.013,.43,post=.393)
    scene(170614,1068,1093,3.371,-36.489,(.212,-.085),.586,.791,(.184,.15),142,6919,'work')
    sync(487084,1083.9,17.88,-32.35,-.145,.911,post=.536)
    sync(389692,1087.24,4.77,-38.618,.091,.413,post=.307)
    if doc:scene(268242,1091,1159,74.98,-35.143,-.063,.875,1.,(.196,1.146),53,4472)
    scene(581287,1111,1286,7.852,-36.419,(-.107,.14),1.049,.813,(.543,1.107),95.,2713.)
    scene(394222,1118,1151,12.142,-35.897,.263,.733,.659,(.217,.449),104,5721,'work')
    sync(487084,1133.8,24.51,-34.32,-.13,.943)
    # Echo the rope and mineral sounds from the first 70 frames.
    scene(394222,1156,1200,1.183,-34.372,-.329,.573,.746,(.233,.251),123,4927,'work')
    scene(802689,1174,1211,18.953,-33.871,.291,.737,.931,(.446,.281),141,4912,'work')
    sync(487084,1181.73,10.59,-37.829,.347,.764,post=.311)
    sync(843339,1196.73,3.21,-28.374,.012,.774,post=.51,hi=4197)
    weight(1197.06,-25.987,2024)
    sync(487084,1199.75,23.32,-34.432,-.192,.91,post=.246)
    scene(686013,1199,1306,32.483,-38.421,pan=.213,width=1.013,rate=1.,fade=(.783,.554),lo=84.,hi=3581.)
    scene(170614,1217,1256,22.291,-37.312,(.211,-.111),.77,.542,(.312,.57),179.,4923.,'work')
    for f,p,v in [(1228.11,17.133,-35.114),(1244.84,14.017,-34.421),(1272.79,20.21,-32.581)]:
        sync(487084,f,p,v,-.162,.692,post=.431)
    weight(1272.89,-29.641,2026)
    # The fireworks are seen from across the lake. Offset the bursts after
    # the visible launches. Let the crowd carry past the next cut.
    scene(325150,1271,1343,2.28,-35.29,.064,1.147,1.,(.447,.893),164,6381)
    sync(750684,1296.31,.521,-31.575,-.298,.697,pre=.334,post=.935,hi=6861.)
    sync(878690,1300.86,8.33,-29.337,.286,.969,pre=.34,post=1.612,hi=5821)
    sync(613669,1303.37,2.96,-27.375,-.219,1.154,pre=.261,post=1.719,hi=6517.)
    sync(878690,1308.22,26.45,-30.482,.142,.853,pre=.271,post=1.614,hi=5833.)
    weight(1304.12,-28.934,2027)
    scene(198320,1297,1354,6.81,-35.124,.117,.936,1.051,(.441,.992),182,7143)
    scene(686013,1326,1443,87.577,-38.614,-.114,1.14,1.,(1.012,.653),91,5176)
    scene(845257,1378,1441,62.141,-40.013,.254,1.114,.968,(.715,.368),673,7732)
    return s
if __name__=='__main__':
    doc='doc' in sys.argv
    s=cut(Session(1926),doc)
    out=sys.argv[1] if len(sys.argv)>1 else 'A'
    for k,x in s.tracks.items():
        print(k,len([e for e in s.events if e['track']==k]),float(db(np.max(abs(x)))),float(db(rms(x))),flush=True)
        file('mix'+out+'/'+k+'.wav',x)
    (ROOT/('mix'+out)/'fx.json').write_text(json.dumps(s.events,indent=1,ensure_ascii=False))
