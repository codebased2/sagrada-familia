"""CASA DE LLUM | La primera pedra. Original music in four movements.
The ascending open fifth in the first stone returns in the glass, with the third
delayed until the lights come up. The two D resolutions correspond to the stone
and the keystone. Note classes are concert-pitch MIDI numbers.
"""
from orfeu import *
def compose(s):
    play=s.note
    def arch(first,last,pitches,amp=-34.,push=0.,end=-2.,lead=.0,bright=False):
        # Each part has breathing room. Only two violin desks rise above C5.
        for j,(part,key,offset,pos) in enumerate(zip(('bass','cello','alto','vln','vln'),pitches,(0.,1.4,1.1,2.1,3.2),(.087,.301,-.105,-.293,.255))):
            if key is None:continue
            r=s.r.uniform(-.031,.033)
            curve=[(.0,-4.-1.21*push),(.213+r,-2.-.38*push),(.49+r,-.48),(.76+r,push),(.949,end), (1.,end-4)]
            lim=2 if j==3 and bright else (2 if j==4 and not bright else 1)
            play(part,first+lead+offset*.415+s.r.normal()*.257,last+s.r.uniform(-1.11,.69),key,
                 amp+[.1,1.6,-1.21,-.41,-4.39][j]+.319*s.r.normal(),pos+r,
                 rise=.174,tail=.373 if last-first>29 else .274,vel=lim,curve=curve,track='choir',boost=28.+j*13,detune=s.r.normal()*2.48)
    def phrase(label,events,level,pan,**kw):
        for ev in events:
            at,end,k,add=ev[:4]
            p=pan if len(ev)<5 else ev[4]
            play(label,at,end,k,level+add,p,**kw)
    def loom(a,b,notes,amp,pace=1.,sw=.22,ground=False,dying=0.):
        # 3+3+2. Leave unvoiced subdivisions open to the sound of the site.
        spacing=(b-a)/len(notes)
        for j,key in enumerate(notes):
            if key==None:continue
            at=a+(j+.043*(j%2))*spacing+.191*s.r.normal()
            wt=[.0,-6.,-3.8,-.18,-5.,-3.7,-1.63,-4.32][j%8]
            vol=amp+wt+.622*s.r.normal()+dying*j/len(notes)
            if ground and j%8 in (0,3,6):
                play('pizz',at,at+spacing*pace*2.04,key,vol+1.61,.157+sw*.53*math.sin(j*1.7),drift=.031,tail=.151,high=5380)
                if j%8==0:play('harp',at+.51,at+2.931*spacing,key+12,vol-5.5,-.127,high=7127)
            else:
                h='harp' if j%5 in (0,1,4) else 'keys'
                play(h,at,at+(3.791 if h=='harp' else 3.07)*spacing*pace,key,vol,sw*math.cos(j*1.94)-.05,drift=.021,tail=.246,high=7821 if h=='harp' else 4732)
    def mass(at,key,mute,amp,open=False):
        for j,k in enumerate(key):
            track='pedal' if j==0 else 'pipe'
            v=2 if j in (0,3,4) and open else 1
            play(track,at+j*.417+s.r.uniform(-.492,.21),mute+s.r.uniform(-1.,1.),k,amp+[.0,-.41,-1.14,-1.22,-2.6,-4.12,-5.7][j],
                 track='orgue',pan=[.0,.122,-.162,.231,-.24,.16,-.12][j],vel=v,boost=26.79+12*j,high=7184,
                 rise=.289 if open else .477,tail=.416,curve=[(0,-4.),(.317,-1.127),(.61,.0),(.861,-1.),(1.,-2.)])
    def impact(f,amp,ratio=-.19):
        play('drum',f,f+42,None,amp,octaves=ratio,track='drums',boost=26,high=1843)
    def swell(f,amp,size='Median',rate=.0):
        play('cymbal',f,f+39,None,amp,sub=size,octaves=rate,pan=-.149,boost=239,high=10236)
    # I. Terra. Two stone masons. The rope and one distant fifth precede
    # the first chord. The pitched mallet gradually takes over the pulse.
    play('bass',4,105,26,-35.,pan=.071,rise=.998,tail=.742,high=1120,boost=26)
    play('harp',10.5,82,57,-38.25,pan=.064,tail=.87,high=3904)
    play('harp',33.1,98,64,-40.01,pan=.119,tail=.89,high=5492)
    play('keys',53.01,139,50,-28.6,pan=-.106,tail=.698,high=3392)
    play('keys',53.6,133,57,-34.143,pan=-.159,tail=.619,high=3928)
    impact(53.63,-31.61,-.38)
    arch(53,137,[38,45,52,None],-35.472,1.1)
    arch(102,182,[None,None,53,64],-39.31,1.8)
    arch(137,206,[34,41,50,65],-35.16,1.4)
    phrase('harp',[(71,133,62,0.),(87.7,142,69,-1.),(112.8,167,76,-.6),(120.7,184,77,1.1),(146.2,196,76,-1.2),(171,224,74,-2.)],-32.3,.179,high=7224)
    loom(71,137,[38,57,62,45,None,64,50,69],-38.3,ground=True)
    loom(137,203,[34,53,57,41,62,65,50,69],-36.5,ground=True)
    # The apse appears against open fields, then the Eixample arrives.
    arch(203,269,[31,43,58,62,69],-34.31,1.8)
    arch(254,326,[33,45,55,64,69],-34.08,1.83)
    phrase('cello',[(167,218,53,-.3),(202,246,58,.134),(233,264,57,.3),(251,289,52,-.4),(276,335,50,-.19)],-32.3,.272,tail=.31)
    loom(203,270,[31,55,58,43,None,62,50,58],-36.,ground=True)
    impact(186.33,-35.)
    loom(270,334,[33,52,57,45,55,64,49,69],-34.6,ground=True,dying=1.79)
    play('keys',318.35,359,61,-36.78,high=3730)
    # The façade and the first of the spires. The lower harp line describes
    # the curve between the tips of the towers in contrary motion.
    arch(321,397,[38,50,57,65,76],-32.24,2.3,bright=True)
    arch(390,454,[34,41,57,62,74],-32.56,2.31)
    arch(448,507,[29,48,57,65,72],-32.14,1.37)
    loom(334,397,[38,57,65,45,69,76,50,77],-33.56,ground=True)
    loom(397,456,[34,53,62,41,69,65,50,74],-33.81,ground=True)
    loom(456,513,[29,57,65,41,69,72,48,76],-34.32,ground=True)
    phrase('vln',[(313,358,69,-1.2),(343,383,74,.5),(368,407,76,.11),(385,428,77,1.1),(417,469,76,-.5),(447,504,72,-1.1),(482,530,69,-1.7)],-32.346,-.294,vel=2,tail=.54)
    phrase('keys',[(334,409,50,.0),(350,406,57,-1.),(373,448,64,.2),(381,445,65,2.),(411,462,64,-1.),(439,495,62,.0),(469,511,60,1.3),(493,531,57,1.),(507,540,53,-2.7)],-31.411,-.182,high=5410)
    for at,v in [(326,-30.9),(374,-33.9),(397,-32.13),(440,-32.9),(471,-32.3),(509,-29.2)]:impact(at,v,.097*math.sin(at*7.4))
    for at,v in [(219,-46.),(248,-44.),(326,-42.),(397,-40.),(456,-39.)]:play('anvil',at,at+24,None,v,pan=.28,octaves=-.71-.12*math.cos(at*.416),high=5409)
    swell(457.3,-38.34)
    play('bells',477,558,69,-32.973,pan=.082,tail=1.18)
    play('bells',505,544,62,-32.34,pan=-.091,tail=.743)
    arch(492,532,[36,43,55,64],-35.37,1.6,end=-9.)
    play('gonghit',510,566,None,-39.91,octaves=-.73,high=1186)
    # II. Cendra, 1936. The echo of the missing note dies away in the room.
    # Keep the restoration distinct from the workbench.
    play('keys',562.781,640,50,-35.84,high=2419)
    play('keys',576.21,638,57,-31.61,high=3200)
    play('harp',592.114,650,64,-34.232,high=6047)
    arch(568,637,[38,45,57,64],-34.931,2.741)
    arch(631,699,[36,43,52,60,67],-33.747,2.767)
    loom(576,640,[38,57,62,45,65,64,53,69],-36.81,ground=True,dying=2.31)
    loom(640,704,[36,55,64,43,67,72,52,76],-35.1,ground=True,dying=1.982)
    for f,k in [(607,38),(640,36),(670,43),(704,34),(738,36),(768,38)]:
        impact(f,-32.81+(f-607)*.014,-.147)
    arch(696,746,[34,41,50,65,74],-32.682,1.79,bright=True)
    arch(736,781,[36,43,52,67,76],-31.91,1.851)
    arch(771,819,[38,45,53,69,77],-31.07,1.48,bright=True)
    loom(704,760,[34,57,62,41,65,69,50,74],-33.23,ground=True)
    loom(760,811,[36,55,60,43,64,67,53,72],-32.642,ground=True)
    loom(811,836,[57,62,65,69],-33.97,ground=False,dying=-6.)
    phrase('vln',[(607,645,62,.0),(630,679,69,.4),(660,714,72,.0),(699,756,74,1.),(737,781,76,.7),(769,823,77,.1),(804,833,76,-2.)],-32.412,-.231,vel=2,tail=.394)
    play('bells',793,847,69,-34.,tail=.797,high=4613)
    swell(807,-36.41,'Median',-.042)
    # III. Bosc. After the crane disappears, allow the room to answer. The
    # organ changes the third, the fifth stays on A. No clock for two bars.
    mass(843.4,[29,48,57,60,67,72],912,-31.938,True)
    mass(896.3,[36,43,52,60,67,74],957,-34.052)
    mass(958,[34,53,57,62,69],1017,-35.117)
    phrase('harp',[(850,921,77,-1.),(882,941,76,-1.),(901,960,74,.0),(929,982,72,-1.1),(949,1012,69,.0),(973,1036,74,-.1),(989,1047,76,-2.2)],-33.4,.131,high=7923)
    arch(858,935,[29,41,57,65,72],-37.421,2.)
    arch(929,989,[36,48,55,64,69],-36.661,1.44)
    phrase('cello',[(940,991,53,-.4),(974,1039,57,.246),(1012,1051,62,1.331)],-33.42,.351,tail=.449)
    # IV. Estel. The tower is completed by hand. The figure of the stone
    # skips up one octave in the glass and lands back at the original pitch.
    loom(974,1029,[46,53,57,50,62,65,53,69],-36.4,ground=True,dying=1.647)
    arch(993,1058,[34,50,57,65,74],-33.31,2.196)
    arch(1052,1101,[33,45,52,64,76],-33.5,1.167)
    loom(1029,1085,[33,57,62,45,64,69,52,76],-34.9,ground=True)
    impact(1029.,-32.9,-.076)
    play('harp',1069.31,1139,69,-32.346)
    play('harp',1083.97,1148,76,-32.776)
    play('bells',1094.1,1172,86,-31.783,tail=1.139,pan=-.063)
    play('keys',1094.96,1179,74,-29.917,tail=1.163,high=6110)
    arch(1093,1149,[38,45,57,66,76],-32.9,.682)
    mass(1093.,[38,45,57,62,69],1136,-38.194)
    arch(1139,1187,[31,43,55,59,74],-32.119,1.658)
    arch(1177,1228,[33,45,52,64,73],-31.919,1.761,bright=True)
    loom(1116,1169,[38,57,62,45,66,69,50,76],-34.4,ground=True)
    loom(1169,1219,[33,57,61,45,64,69,52,73],-34.014,ground=True)
    for i,f in enumerate((1116,1145,1163,1197,1219,1249,1271,1295)):
        impact(f,-32.63+.731*i,-.083-i*.016)
    play('keys',1197.44,1267,50,-28.813,high=4900)
    play('keys',1198.06,1259,57,-34.315,high=4914)
    arch(1195,1250,[38,45,54,62,69],-31.602,2.3,bright=True)
    arch(1243,1280,[36,43,55,64,72],-31.778,2.731)
    arch(1270,1315,[31,43,50,59,74],-30.641,3.434,bright=True)
    arch(1305,1371,[33,45,52,64,73],-30.203,2.135)
    phrase('vln',[(1199,1240,69,.734),(1220,1259,74,1.311),(1246,1295,76,.4),(1272,1319,79,.96),(1306,1352,81,1.237),(1334,1381,76,-.354),(1366,1434,74,-.62)],-30.697,-.261,vel=2,tail=.437)
    loom(1219,1271,[38,57,62,45,66,69,54,76],-32.31,ground=True)
    loom(1271,1321,[31,55,62,43,67,71,50,79],-32.747,ground=True)
    loom(1321,1369,[33,57,61,45,64,69,52,76],-32.146,ground=True)
    swell(1295,-35.821,'Long',.164)
    mass(1282.,[31,43,59,62,71],1328,-33.829,True)
    mass(1318.141,[33,52,57,61,69,76],1375,-33.618,True)
    # Dawn. Allow the architecture and one long note to finish the film.
    swell(1367.3,-33.84,'Median',.178)
    impact(1369.37,-26.894,-.357)
    arch(1365,1425,[26,50,54,62,69],-30.467,-1.141,end=-5.2)
    mass(1368.,[38,45,54,62,69,74],1411,-32.48,True)
    play('bells',1369.,1452,74,-30.233,pan=-.012,tail=1.431)
    play('harp',1369.16,1451,50,-28.195,high=4417)
    play('harp',1374.84,1450,57,-32.827)
    play('harp',1380.81,1458,64,-33.915)
    play('keys',1393.34,1465,74,-31.249,high=4498)
    return s
if __name__=='__main__':
    s=compose(Session(18820319))
    out=sys.argv[1] if len(sys.argv)>1 else 'A'
    for k,x in s.tracks.items():
        print(k,len([e for e in s.events if e['track']==k]),float(db(np.max(abs(x)))),float(db(rms(x))),flush=True)
        file('mix'+out+'/'+k+'.wav',x)
    (ROOT/('mix'+out)/'score.json').write_text(json.dumps(s.events,indent=1,ensure_ascii=False))
