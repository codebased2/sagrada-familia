"""Actual hook, trolley, slewing and fall length driven by a single lift table.
Datum of the earlier central tower crane taken from ICGC June 2022 overflight.
Prefabricated tower panel in the upper range is sized from its own bed position."""
from cimboris import *
from performance import play
from farga import patinated
FOOT=(-.388,13.357,54.24)
RISE=2.976
def off(p,a,u,d,z):
    return V((p[0]+u*cos(a)-d*sin(a),p[1]+u*sin(a)+d*cos(a),p[2]+z))
def pickup(p,a):
    # Angle, tangential offset, radial offset and chain drop from load eye.
    g=[]
    for f,u,v,h,o in [
      (1011,8.9,-27.7,-29.27,-1.971),(1017,12.43,-30.211,-16.918,-1.517),
      (1023,7.1,-23.367,3.692,-1.012),(1027,4.792,-14.142,8.835,-.542),
      (1030,2.464,-6.195,7.551,-.481),(1033,.914,-2.617,6.892,-.283),
      (1035,.213,-.902,5.281,-.107),(1037,.071,-.214,3.902,-.026),
      (1039,.008,-.062,2.553,-.012),(1041,-.004,-.014,1.168,.003),
      (1042.5,.003,-.007,.384,-.003),(1043.25,.0,.0,.126,-.001),
      (1044,.0,.0,.0,.0),(1045,.0,.0,.0,.0),(1046,.0,.0,.004,.0),(1047,.0,.0,.014,-.001),
      (1048,.001,-.002,.042,-.002),(1050,.003,-.012,.139,-.003),(1050.39,.006,-.014,.177,-.004)]:
        x,y,z=off(p,a,u,v,h+RISE)
        g.append((f,x,y,z,o+a))
    return g
def next_load():
    # A wide fly-around. Return to the empty deck for a new load, then
    # a brief standstill in spring 2020 and the handover to the star lift.
    return [
        (1053,8.8,31.739,104.346,2.213),(1056,17.437,26.021,111.751,1.904),
        (1059,24.552,19.137,106.121,1.573),(1063,14.53,20.726,118.647,1.846),
        (1065,8.787,23.562,121.463,1.984),(1068,9.638,28.05,126.236,2.056),
        (1069,11.321,30.609,127.839,2.073),(1070,12.814,32.749,129.716,2.021),
        (1073,12.814,32.749,129.716,2.023),(1074,10.417,30.478,131.916,1.238),
        # Cut forward to late September. The lower part of the shaft is
        # already in place. Carry the smaller section in above the top rail
        # and use the vertical hoist for the last 3.83 m of travel.
        (1074.66,6.36,27.541,142.329,.424),
        (1075,5.943,27.19,142.529,.417),(1076,4.136,26.344,142.742,.329),
        (1077,2.419,25.264,142.467,.274),(1078,1.038,24.323,141.976,.183),
        (1079,.377,23.733,141.123,.088),(1080,.196,23.611,140.163,.037),
        (1081,.148,23.572,139.062,.017),(1082,.125,23.559,138.286,.007),
        (1083,.121,23.555,137.612,.0),(1083.59,.121,23.555,137.412,.0),
        (1084,.121,23.555,137.333,.0),(1084.67,.121,23.555,137.333,.0),
        (1085,.129,23.569,138.001,.006),(1086,1.129,25.647,142.644,.341)]
def startrip():
    # The stellar envelope is 7.5 m. Height here is the point at the bottom
    # of the hook-block before subtracting the lifting triangle.
    x,y=XY['M']
    return [(f,x+u,y+v,143.672+z,a) for f,u,v,z,a in [
      (1086.34,2.888,24.612,-5.879,.521),(1087,4.391,21.894,-4.153,.486),
      (1088,5.291,17.361,-1.867,.428),(1089,5.417,13.278,.573,.354),(1090,4.116,9.712,2.071,.277),(1091,2.819,6.653,2.887,.217),
      (1093,.822,1.991,3.29,.092),(1094,.253,.53,3.067,.032),(1095,.081,.124,2.601,.017),
      (1096,.024,.054,2.018,.008),(1097,.004,.012,1.387,.003),
      (1098,.001,.003,.846,.001),(1099,.0,.0,.382,.0),(1100,.0,.0,.127,.0),
      (1101,.0,.0,.0,.0),(1102,.0,.0,-.195,.0),
      (1103,.0,.0,.276,.0),(1104,.0,.0,2.336,.012),(1105,-.043,.037,4.024,.024),(1106,-.095,.131,4.939,.035),(1107,-.14,.216,5.101,.052)]]
def main_crane(p,a,first=1013,last=1140):
    from tetramorf import lio,petites
    from aliga import traj
    path=pickup(p,a)+next_load()+startrip()+[
        (1114,-1.731,24.552,148.189,.92),
        (1117,5.421,24.838,144.316,1.051),(1119,12.131,18.447,138.867,1.611),
        (1159,5.793,-4.693,141.448,.412),(1160,1.892,-5.548,139.28,.511),(1161,-4.448,-3.522,138.87,.605),(1162,-6.225,-1.292,141.804,.717)]
    # Depart on the cut for Mark. The Gospel slings clear before the lion enters.
    path=sorted(path+petites()+[q for q in lio() if q[0]>1131]+[(1132.43,-21.789,9.884,145.141,3.671),(1132.775,*lio()[1][1:]),(1144.227,*lio()[-1][1:])]+traj())
    rr=rig_controls(FOOT,path)
    # Extra controls every half frame keep intermediate line motion in sync.
    controls=[]
    for f in sorted(set([i*.5 for i in range(2023,2327)]+[row[0] for row in rr])):
        controls.append([f]+[prop(f,[(v[0],v[i]) for v in rr]) for i in [1,2,3,4]])
    enamel=mat('Grua central • ocre vell','ca7b2b',.417,.221)
    hook=tower_crane(OBRES,FOOT,149.74,69.08,1004,1162,controls=controls,color=enamel,heavy=True,load=False,climb=[(1004,116.772),(1027,126.431),(1051,131.62),(1065,142.83),(1083,149.74),(1162,149.74)])
    return hook
def hoist(g,pt):
    safety=mat('Cargol • zinc','9ea196',.397,.73)
    sign=mat('Placa • martell','ed5d1c',.368,.214)
    # Main spreader beam. White shackle paint on dark rolled H sections.
    g.box((.0,0.,-2.631),(2.864,.143,.196),sign)
    for dz in [-.121,.121]:
        g.box((.0,0.,-2.631+dz),(2.928,.209,.051),sign)
    for s in [-1.,1.]:
        for v in (-1.,1.):
            g.beam((1.319*s,.068*v,-2.621),(1.169*s,.069*v,-2.419),.1,.047,sign)
            g.rod((.0,.037*v,-.779),(s*1.158,.061*v,-2.391),.023,'Cable',12)
            g.rod((.0,.038*v,-.786),(s*.141,.041*v,-.973),.031,'Steel',8)
        for x in [.241,.903,.979,1.127,1.223,1.351]:
            g.rod((x*s,-.089,-2.637),(x*s,.09,-2.637),.021,safety,6)
        ringfv(g,s*1.156,0,-2.384,.099,.026,safety,15,1.263)
        g.rod((1.161*s,-.112,-2.469),(1.161*s,.112,-2.469),.036,safety,8)
        g.rod((1.161*s,-.102,-2.484),(1.161*s,.102,-2.484),.037,'Steel',8)
        for u in [.683,.778]:
            p=V(pt(u*s,1.,.173))
            g.rod((p.x,p.y,-2.774),(p.x,p.y,-RISE+.033),.027,'Steel',8)
            g.box((p.x,p.y,-2.845),(.178,.264,.053),sign)
            g.beam((p.x,0.,-2.701),(p.x,p.y,-2.881),.117,.099,sign)
            g.box((p.x,-.066,-2.818),(.125,.033,.059),'Cable')
    for j in range(9):
        xx=(j-4)*.068
        g.rod((xx,-.077,-2.663),(xx+.043,-.077,-2.593),.007,'e7e0c7',5)
    ringfv(g,0.,0.,-.861,.101,.026,'Steel',18,1.327)
def platform(p,a,z0):
    # Internal landing at spring of stressed row and climbing work cages.
    orange=mat('Agafador • taronja','cf5218',.483,.281)
    bright=mat('Barana • galvanitzat','a7a79d',.393,.676)
    iron=patinated('Passera de la cúpula')
    cat=OBRES
    bottom=z0-p[2]
    g=Geo(p,a)
    for s in [-1,1]:
        for i in range(4):
            g.box((s*1.221,.594+.272*i,bottom-.196),(2.473,.267,.063),bright)
            for t in [-1,1]:
                g.box((s*1.221,.594+.272*i+.129*t,bottom-.235),(2.476,.016,.085),'Steel')
        for x in [.043,.743,1.542,2.218]:
            g.beam((x*s,.46,bottom-.317),(x*s,1.572,bottom-.317),.147,.078,iron)
            g.rod((x*s,.637,bottom-1.856),(x*s,1.459,bottom-.211),.048,iron,7)
            g.rod((x*s,.512,bottom-1.864),(x*s,.533,bottom-.223),.068,iron,8)
        for x in [1.142,1.939,2.367]:
            g.cyl(x*s,1.486,bottom-.396,bottom+1.026,.035,bright,7)
        for k in range(3):
            h=bottom+.078+k*.452
            g.rod((.0,1.481,h),(2.377*s,1.481,h),.0234,bright,8)
        g.box((1.156*s,1.491,bottom-.057),(2.411,.053,.227),orange)
        # Vertical temporary buttress and safety clamps alongside the inclined panel.
        for h in [.061,.131,.512,.985,1.452,2.049,2.413,2.795,3.137]:
            x=s*(1.723-.03*h)
            g.box((x,-.237,bottom+h),(.299,.414,.068),iron)
            for u in (-1,1):
                g.rod((x+u*.112,-.467,bottom+h),(x+u*.112,-.294,bottom+h),.024,'Steel',8)
        for u in [-.106,.106]:
            g.rod((1.731*s+u,-.262,bottom+.053),(1.623*s+u,.047,bottom+3.196),.035,bright,7)
        for x in [1.132,1.423]:
            g.box((x*s,.249,bottom+.005),(.188,.217,.033),orange)
        for r in [.65,.781,1.057]:
            g.rod((s*1.539,r,bottom-.153),(s*1.54,r,bottom+.634),.061,iron,8)
    # Access ladder under the maintenance bay.
    for v in [-1.,1.]:g.cyl(v*.23,1.714,bottom-4.836,bottom+.612,.037,bright,8)
    for i in range(16):g.rod((-.247,1.711,bottom-4.723+i*.31),(.247,1.711,bottom-4.723+i*.31),.027,bright,7)
    g.make('Cistella • contraforts i collars',cat,1026,1051)
    for u,v,h,turn,role,start,duration in [(-1.037,.831,1.836,.609,'vsignal',1028,15.77),(1.143,.988,1.704,-.483,'wlook',1029,15.481)]:
        # Walk out before the loaded panel enters the guide forks. The crew
        # at the upper margins handles the final set and signal.
        sign=1. if u>0. else -1.
        play(cat,off(p,a,.091*sign,v,bottom-.168),a+turn,
             'vwalk' if sign<0 else 'wwalk',h,1029,1041,walk=off(p,a,2.297*sign,1.087,bottom-.168))
    # Deck above adjacent panel with bolt spanner and raised barrier.
    g=Geo(p,a)
    h=.064
    for s in [-1.,1.]:
        g.box((s*2.404,.223,h-.083),(1.673,.854,.112),iron)
        for x in [1.768,2.536,3.195]:
            g.cyl(x*s,-.186,-.436,1.166,.028,bright,8)
            g.cyl(x*s,.685,-.431,1.169,.028,bright,8)
            g.beam((x*s,-.097,-.131),(x*s,.573,-.881),.096,.093,'Steel')
        for v in [-.17,.673]:
            for z in [.56,1.097]:
                g.rod((1.747*s,v,z),(3.227*s,v,z),.022,bright,7)
        g.box((s*2.433,-.183,.082),(1.544,.041,.168),orange)
    g.make('Baranes superiors',cat,1029,1051)
    from maromes import contact
    contact(p,a)
def hero(g,pt,p,a,k,j,i,first,last):
    hook=main_crane(p,a,first,last)
    # Same rig through the whole shot. No double movement at handover.
    bucket=g.make('Mare de Déu • secció penjada',OBRES,1011,1045,bevel=.0061,parent=hook)
    bucket.location=(0.,0.,-RISE)
    placed=bucket.copy()
    group(GR['M']).objects.link(placed)
    placed.parent=None;placed.name='Mare de Déu • unió de les dovelles'
    placed.animation_data_clear()
    placed.location=p;placed.rotation_euler.z=a
    show(placed,1045)
    frame=Geo();hoist(frame,pt)
    frame.make('Balancí • HEB i grillons',OBRES,1011,1057,bevel=.0032,parent=hook)
    platform(p,a,HEIGHT[k][j])
    return hook

