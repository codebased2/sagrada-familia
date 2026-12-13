"""La ciutat. Field recordings, matched material impacts, hand-synchronised
city and building activity. Keep source offsets with each event. Separate
the optional CC BY documentary cues from the all-CC0 cut of the soundtrack.
"""
import orfeu,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"finish"))
from guio import timeline,FPS,idx
from vol import warp,extended
takes=extended()
towards=warp()
END=120.
orfeu.LEN=idx(END)*orfeu.F
from orfeu import *
def at_frame(f,key=None):
    if f<0:return 1.+float(towards(-f))*FPS
    ref=takes[key] if key else next((takes[k] for k in timeline if takes[k]["points"][-1][0]>=f),takes["DH14"])
    x=np.asarray(ref["points"])[:,0]
    return float(1.+ref["start"]+np.interp(f,x,np.arange(len(x))))
def at_second(t):return 1.+float(towards(t))*FPS
def cut(s,doc=False):
    def scene(k,start,end,at,lev,pan=.0,width=1.,rate=1.,fade=(.091,.17),lo=55.,hi=9000.,track='vida',curve=None,offset=0.,reverse=False,seconds=None):
        m=json.load(open(ROOT/'fields'/(str(k)+'.json')))
        assert 'zero/1.0/' in m['license'] or doc and 'licenses/by/' in m['license']
        t=STRIKES[str(k)]['length']
        dur=seconds if seconds is not None else (at_frame(end)-at_frame(start))/24.
        assert dur>0.,(k,dur,start,end)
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
        s.place(track,x,at_frame(start),lev,pan,width,offset,ref,dict(source=k,original=start,clipIn=round(at,6),ratio=rate,flip=reverse))
    def sync(k,at,peak,lev,pan=.0,rate=1.,pre=.109,post=.531,hi=9400.,lo=46.,track='work',width=.78):
        begin=peak-pre
        scene(k,at,at+24*(pre+post)/rate,begin,lev,pan,width,rate,(min(.066,pre/rate*.76),min(.499,.68*post/rate)),lo,hi,track,offset=pre/rate,seconds=(pre+post)/rate)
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
        s.place('weight',x,at_frame(at),v,axis,.137,meta=dict(source='inertia',length=d))
    # The first stone. Start on the timber, not with an opening logo.
    scene(845257,1,196,45.912,-45.125,pan=-.239,width=1.19,fade=(.119,1.71),lo=684.,hi=8916.)
    scene(581287,1,88,6.49,-40.833,pan=.361,width=.708,fade=(.201,1.1),lo=98,hi=1764)
    scene(438350,1,54,22.981,-36.074,(.016,.376),.629,.812,(.044,.218),91,5813,'work')
    scene(394222,2,57,.562,-38.94,(-.032,-.137),.558,.629,(.227,.169),71,4961,'work')
    scene(812116,1,74,3.411,-37.64,-.538,.69,.938,(.143,.471),134,3821,'work')
    scene(802689,34,74,19.116,-32.35,.182,.877,.737,(.401,.33),71,7285,'work')
    sync(703248,52.6,.101,-30.612,.092,.527,pre=.091,post=.646,hi=4372.)
    sync(843339,53.11,3.211,-27.49,-.127,.729,post=.711,hi=3982.)
    sync(487084,55.33,17.88,-36.547,.19,.797,post=.45)
    weight(52.89,-24.932,1882)
    weight(89.1,-28.729,1883)
    sync(843339,89.2,6.175,-32.76,.04,.798,post=.58,hi=4131.)
    scene(581284,58,258,50.081,-49.251,pan=.082,fade=(1.01,1.81),lo=671,hi=8329)
    scene(437103,71,158,8.313,-40.156,(.382,-.141),.517,.913,(.517,.715),88,3279)
    # The pulse is first played by the tools, then passed to the low strings.
    for f,pv,lev,pan in [(70.7,14.36,-32.41,-.383),(86.94,14.91,-35.48,-.286),(102.84,15.38,-35.116,-.197),(111.73,8.42,-38.,-.139),(136.89,19.57,-35.42,.124),(169.29,22.73,-39.,.322)]:
        sync(675978,f,pv,lev,pan,rate=.82+.071*math.sin(f*1.21),post=.394,hi=5971)
    scene(170614,76,108,3.156,-43.821,(.343,.152),.759,.579,(.169,.261),143.,6914,'work')
    scene(812116,111,183,17.916,-39.84,.16,.917,.986,(.341,.622),133,4982,'work')
    scene(479797,154,235,6.016,-41.611,(.339,-.472),.863,.932,(.633,.873),118,3524)
    scene(581287,157,272,46.01,-36.61,(-.113,.163),1.128,1.,(1.034,.713),85,2034)
    scene(480048,181,234,11.871,-35.358,(.411,.312),.734,.813,(.197,.912),51,3493,'work')
    scene(487084,186,240,12.997,-35.877,-.146,.53,.876,(.17,.69),113,5138,'work')
    # Stone car crossing the lens. A different set of bearings passes below
    # the platform as the load rises.
    # Wheel/rail transients. Crossings of the 5.43 m fishplates by
    # the front and trailing axles, 1.096 m apart in the Blender take.
    for i,(when,hit,pitch,db0,az) in enumerate([
      (280.971,10.9407,.848,-29.61,-.137),(295.256,9.9967,.79,-30.31,.027),
      (308.286,10.94,.903,-36.619,.217),(310.176,10.509,.834,-37.018,.232),
      (316.631,9.9967,.91,-40.847,.341),(318.176,10.509,.857,-41.671,.329)]):
        sync(437078,when,hit,db0,az,pitch,pre=.0317,post=.132,lo=89.,hi=4128.-357*i)
        weight(when,db0-1.671,1251+i,.236,az)
    scene(480042,258,313,25.685,-34.31,(-.518,.421),.74,.749,(.321,.521),53,4987,'work')
    scene(437078,265,307,9.773,-36.47,(-.067,.346),.68,.933,(.171,.33),48,2346,'work')
    scene(231851,273,300,.127,-37.83,(-.317,.195),.614,.933,(.071,.127),86,4621,'work')
    sync(487084,270.15,20.216,-35.88,-.311,.546,post=.233,hi=6132)
    scene(394222,286,328,11.712,-39.01,(.178,-.313),.742,.756,(.422,.283),98,6614,'work')
    scene(438350,298,349,26.596,-37.12,-.391,.782,.941,(.266,.897),79,3678,'work')
    scene(812116,308,405,30.876,-38.41,(-.387,.009),.69,1.077,(.481,.776),187,5381,'work')
    scene(581287,319,489,9.942,-38.551,(.216,-.172),1.106,.821,(1.56,1.39),84,2019)
    scene(845257,324,433,61.071,-48.861,pan=.43,width=1.02,fade=(.81,1.11),lo=841,hi=8731)
    # Joinery sequence.
    scene(170614,391,437,22.781,-39.983,(.53,-.266),.871,.571,(.239,.691),211,6952,'work')
    scene(438350,389,449,45.822,-37.18,(.129,-.037),.967,.83,(.31,.653),90,4183,'work')
    for j,f in enumerate((394.96,407.2,414.21,420.45,429.13,442.77)):
        sync(389692,f,[1.5,2.2,5.96,5.43,4.77,1.09][j],-38.34+(j%3),pan=-.361+.084*j,rate=.39+.031*(j%2),pre=.064,post=.169,hi=7973.)
    scene(675978,408,465,17.856,-36.32,.217,.687,.813,(.412,.791),119,5587,'work')
    scene(581287,442,529,47.891,-37.447,(.151,-.193),1.166,.864,(.98,.457),88,2891)
    scene(13583,482.67,526.79,12.592,-34.194,-.161,.871,.872,(.148,.671),135,2832)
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
    scene(394222,605,650,6.903,-41.48,(.256,-.168),.862,.699,(.339,.572),131,4714,'work')
    if doc:
        scene(60575,590,700,48.731,-37.071,.126,1.02,.952,(.823,1.27),87,3918)
    else:
        scene(812116,582,673,36.691,-38.189,.263,.953,.927,(.991,1.11),103,4472,'work')
    sync(802689,626,17.834,-33.472,-.056,.823,post=.817,hi=4271)
    weight(629,-33.16,1957)
    scene(581287,653,735,12.769,-39.174,(.273,-.085),.832,.753,(1.084,1.379),121.,1191.)
    scene(325150,669,752,9.71,-42.137,-.167,.952,1.,(.861,.98),174,3184)
    scene(487084,702,759,15.432,-35.934,-.027,.937,.726,(.097,.516),117,4843,'work')
    scene(675978,725,805,6.214,-35.538,(.234,-.21),.74,1.121,(.32,.783),134,5282,'work')
    scene(394222,739,790,.837,-44.17,.127,.961,.819,(.51,.713),78,4231,'work')
    scene(170614,757,816,8.842,-41.991,(-.41,.217),.531,.492,(.428,.832),203,6182,'work')
    sync(487084,771.51,20.21,-34.29,.329,.773,post=.467)
    weight(808.12,-31.449,2003,axis=-.128)
    weight(812.17,-30.918,2004,axis=.143)
    sync(675978,808.067,9.861,-32.312,-.128,.632,post=.616,hi=6471.,track='llosa')
    sync(487084,812.083,17.881,-34.761,.143,.674,post=.86,hi=5927.,track='llosa')
    # As the ceiling closes, the last hammer blow and footsteps pass through
    # an artificial IR derived from the published octave-band decay.
    scene(241715,813,1024,28.543,-33.618,.0,1.116,1.,(1.379,.831),86,6534,'interior',curve=[(0,-3.),(.24,1.24),(.699,-.26),(1.,-1.61)])
    scene(325150,900,1015,13.174,-41.687,(.142,-.273),.838,1.,(.867,.871),226,4631,'interior')
    for f,t,l,p in [(895,2.6,-38.73,-.34),(903.38,3.4,-36.988,.38),(914.51,1.88,-38.4,.214),(922.74,.29,-39.74,.08),(965.28,.85,-42.013,-.08)]:
        sync(231851,f,t,l,p,.984,pre=.081,post=.231,hi=5723.,lo=81.,track='llosa')
    # A fingertip, a tiny double shutter and the room return on the black frame.
    noise=np.random.default_rng(112014)
    w=np.zeros(round(.238*R),'f')
    for lag,tone,level0,width0 in [(0,1021,.48,.0061),(.0086,1780,.27,.004),(.0653,1746,.718,.0047),(.0812,1145,.318,.0027)]:
        t=np.arange(round(.07*R),dtype='f')/R
        burst=.469*np.sin(2*math.pi*tone*t)*np.exp(-t/.0035)
        burst+=filt(noise.standard_normal(len(t),dtype='f'),339,6891,2)
        burst=burst*np.exp(-t/width0)*(1.-np.exp(-t/.000473))
        w[round(lag*R):round(lag*R)+len(t)]+=level0*burst
    s.place('llosa',w,at_frame(973.),-22.92,.031,.17,ref=float(np.max(np.abs(w))),meta=dict(source='shutter'))
    # From stained glass to the new tower, looking out at the Mediterranean.
    scene(679517,1006,1212,74.321,-37.96,-.064,1.171,1.,(.461,1.272),89.,4942.)
    scene(581287,1011,1119,46.921,-38.917,(.0,-.196),.846,.859,(.729,1.033),118,1384)
    scene(170614,1009,1045,14.911,-39.612,.234,.671,.634,(.157,.477),157,6201,'work')
    sync(843339,1029,6.175,-32.291,-.041,.682,post=.397,hi=4543)
    weight(1029,-29.719,2018)
    sync(487084,1036.66,13.34,-38.12,.21,.841,post=.42)
    sync(487084,1066.79,20.21,-35.284,.013,.43,post=.393,hi=3177.)
    scene(581287,1064,1116,20.262,-34.934,(-.25,.11),1.137,.712,(1.248,1.51),68.,1773.)
    scene(155859,1066,1103,43.027,-40.419,(.246,.051),.863,.804,(.91,.7),147,2789,'work')
    scene(170614,1068,1093,3.371,-41.292,(.212,-.085),.586,.791,(.184,.15),142,6919,'work')
    sync(487084,1083.9,17.88,-32.35,-.145,.911,post=.536)
    sync(389692,1087.24,4.77,-40.214,.091,.413,post=.307,hi=4591.)
    if doc:scene(268242,1091,1159,74.98,-35.143,-.063,.875,1.,(.196,1.146),53,4472)
    scene(581287,1111,1286,7.852,-36.419,(-.107,.14),1.049,.813,(.543,1.107),95.,2713.)
    scene(394222,1118,1151,12.142,-44.9,.263,.733,.659,(.217,.449),104,5721,'work')
    sync(487084,1133.8,24.51,-34.32,-.13,.943)
    # Echo the rope and mineral sounds from the first 70 frames.
    scene(394222,1163,1200,1.183,-40.219,-.329,.573,.746,(.233,.251),123,4927,'work')
    scene(802689,1174,1200,18.953,-33.871,.291,.737,.931,(.446,.281),141,4912,'work')
    sync(487084,1181.73,10.59,-37.829,.347,.764,post=.311)
    sync(843339,1196.73,3.21,-28.374,.012,.774,post=.51,hi=4197)
    weight(1197.06,-25.987,2024)
    sync(487084,1199.75,23.32,-34.432,-.192,.91,post=.246)
    # Live sets. In the negative cue numbers below, the magnitude is the
    # exact time in seconds in the finished film. Positive values are tied to
    # original object keys and can follow an editorial retime.
    scene(438161,1,116,.63,-38.69,(-.19,.124),.968,.991,(.087,.93),83.,4591)
    scene(321571,54,102,2.171,-39.57,(.348,.061),.693,1.,(.416,.507),151,7007,'work')
    scene(438161,94,193,9.178,-40.19,(.078,-.273),.776,.947,(1.211,1.446),109,3681)
    scene(667665,48,64,53.21,-38.068,.205,.428,.721,(.064,.224),256,6442,'work')
    for t,hit,db,pan in [(81.,10.53,-36.6,-.152),(89.,28.27,-37.2,-.10),(97.5,26.83,-36.799,-.051),(123.,10.04,-36.12,.165)]:
        sync(321571,t,hit,db,pan,.797,.063,.31)
    scene(395788,179,238,133.71,-38.43,(-.364,-.02),.831,1.,(.732,.893),74,4637,'work')
    scene(438161,242,342,4.51,-39.137,(.06,.337),.942,1.,(.963,1.793),113,2863)
    scene(650696,310,404,6.93,-37.524,(.317,-.043),.914,1.,(.356,.963),104,3673)
    scene(675455,326,385,7.13,-39.244,.237,.759,.89,(.213,.753),171,7098,'work')
    scene(395788,391,484,100.167,-39.11,(-.11,.213),.924,.946,(.83,1.172),73,3913)
    scene(199282,448,511,2.3,-39.71,-.263,.871,.744,(.561,1.339),104,4456,'work')
    scene(479797,479,526,5.191,-41.363,(-.343,.589),.895,1.,(.477,.419),103,3089)
    scene(321571,517,526.781,12.006,-41.15,.129,.931,.93,(.338,.184),191,6888,'work')
    sync(843339,527.051,6.175,-38.876,.259,.656,post=1.516,hi=5298.)
    sync(487084,539.4,15.33,-40.477,-.147,.438,post=.993,hi=5824.)
    scene(650696,581,624,7.01,-39.01,(.134,-.45),.881,1.,(.75,.85),79,3848)
    scene(675455,606,678,21.78,-39.337,(-.06,.23),.892,.934,(.83,1.25),173,6419,'work')
    scene(679517,615,779,148.97,-41.463,(-.18,.303),1.178,1.,(1.246,1.429),77,1796)
    scene(835132,657,704,1.435,-37.45,.217,.81,.762,(.433,.768),58,3827,'work')
    scene(725861,695,808,11.44,-37.64,(-.074,.166),.96,.927,(.613,1.232),52,4101)
    scene(199282,737,786,26.742,-36.603,(-.218,.193),1.076,.892,(.734,.679),128,4645,'work')
    scene(155859,766,842,87.03,-37.001,(.35,-.099),1.026,.813,(.879,.55),89,4492)
    scene(241715,877,1008,66.894,-40.36,(-.25,.157),.965,.994,(.912,.962),106,4907,'interior')
    scene(155859,1017,1052,18.411,-36.37,(.113,-.334),.915,.913,(.467,.852),64,5318,'work')
    scene(835132,1046,1087,7.023,-36.271,.17,.938,.743,(.692,.801),84,3241,'work')
    scene(199282,1061,1089,32.918,-35.193,(.319,.068),.71,.769,(.281,.448),216,6193,'work')
    scene(869048,1086,1123,46.771,-40.157,(.083,-.231),1.091,.974,(.82,.934),91,3738)
    scene(13583,1094,1135,17.782,-33.114,.114,1.09,.862,(.142,1.44),83,3871)
    scene(675455,1115,1143,54.181,-39.481,(.2,-.1),.971,.94,(.312,.73),117,5342,'work')
    scene(667665,1163,1198,55.82,-36.69,(-.361,.139),.757,.831,(.15,.328),151,7557,'work')
    # Seven actual sling landings, each with a different piston or chain sound.
    scene(686013,-85.23,-96.68,32.483,-38.421,pan=.213,width=1.013,rate=1.,fade=(.783,1.264),lo=84.,hi=3581.)
    scene(170614,1217,1256,22.291,-37.312,(.211,-.111),.77,.542,(.312,.57),179.,4923.,'work')
    scene(155859,1219,1311,36.751,-37.463,pan=(-.006,.255),width=.849,rate=.871,fade=(.722,.84),lo=68,hi=3372)
    scene(581287,1219,1310,31.967,-38.851,(.34,-.11),1.106,.877,(.931,1.216),79,2941)
    scene(797655,1220,1278,1.04,-38.113,(-.217,.197),.837,.819,(.772,.629),112,6311,'work')
    scene(835132,1271,1312,5.316,-36.19,(-.18,.317),.84,.91,(.315,.615),77,4116,'work')
    for j,(f,hit,db,pan) in enumerate([(1231.,17.133,-34.144,-.167),(1239.1,14.017,-35.418,-.06),(1248.16,10.59,-36.27,.17),(1256.35,11.17,-34.96,-.051),(1265.45,20.21,-35.492,-.244),(1281.,17.88,-33.939,.209),(1306.2,24.51,-32.78,.117)]):
        sync(487084,f,hit,db,pan,.712-.067*math.cos(j*3.97),post=.493,hi=5043)
        weight(f+.125,db+1.513,1988+j,d=.481,axis=pan*.44)
    sync(843339,1306.39,3.211,-30.94,.168,.619,post=.986,hi=4257)
    # June in the park. Introduce the crowd before the water comes into view.
    scene(325150,-94.131,-102.117,2.28,-35.913,.064,1.147,1.,(.861,1.219),164,6381)
    scene(869048,-95.344,-100.78,15.06,-36.38,-.132,1.043,1.,(.443,1.166),85,5983)
    sync(750684,-97.635,.521,-28.617,-.298,.841,pre=.334,post=.935,hi=6861.)
    sync(878690,-98.02,8.33,-26.901,.286,.969,pre=.34,post=1.612,hi=5821)
    sync(613669,-98.436,2.96,-24.83,-.219,1.054,pre=.261,post=1.719,hi=6517.)
    sync(878690,-99.141,26.45,-26.137,.142,.853,pre=.271,post=1.614,hi=5833.)
    weight(-98.493,-27.763,2027)
    scene(198320,-98.181,-102.814,6.57,-31.384,.117,.936,1.051,(.514,2.337),182,6509)
    scene(875903,-98.668,-102.437,.356,-35.672,-.13,.816,.817,(.143,1.912),264,4903)
    # The last image dissolves toward dawn. The bell in 1925 recalls the
    # first tower, this time across the neighbourhood.
    scene(679517,-100.131,-115.974,16.371,-39.994,.154,1.081,1.,(1.362,1.822),83,4518)
    scene(686013,-101.353,-114.754,87.577,-38.914,-.114,1.14,1.,(1.379,1.862),91,5176)
    scene(650696,-100.761,-106.749,39.256,-40.629,.174,.896,.831,(.435,1.042),98,4885)
    scene(845257,-108.032,-115.381,63.141,-45.671,.254,1.114,.968,(1.571,.996),673,7732)
    scene(13583,-108.264,-115.358,22.424,-34.369,-.168,.947,.814,(.618,1.621),115,3462)
    return s
if __name__=='__main__':
    s=cut(Session(2026))
    out=sys.argv[1] if len(sys.argv)>1 else 'B'
    for k,x in s.tracks.items():
        print(k,len([e for e in s.events if e['track']==k]),float(db(np.max(abs(x)))),float(db(rms(x))),flush=True)
        file('mix'+out+'/'+k+'.wav',x)
    (ROOT/('mix'+out)/'fx.json').write_text(json.dumps(s.events,indent=1,ensure_ascii=False))

