"""Shot 11. Above Barcelona. Crossover from the sunlit aisle to the apse,
the tensioned stone panels, Marian crown and Evangelists. 2016—2023."""
import sys,os
sys.path.insert(0,os.path.dirname(__file__))
from cimboris import *
from machina import frenet
from pedres import llevant
from ponent import stone
from vidre import naveout
from air import veil,horizon
from brisa import breeze,silhouette
from together import combined
HISTORIA=[
    (1013,1,-145.,26.71,5.721,'ffe4ba',.976,.294),
    (1022,0,-167.,14.4,5.717,'ffcc90',.871,.235),
    (1029,2,-183.,15.76,5.373,'ffc27d',1.111,.267),
    (1030,1,-5.21,28.27,6.912,'ffe4bf',.754,.354),
    (1038,1,-5.681,28.231,6.837,'ffdfb3',.723,.338),
    (1050,1,-6.319,27.243,6.523,'ffdaaa',.719,.351),
    (1051,1,-24.,29.313,6.739,'ffeed4',.754,.341),
    (1058,1,-27.66,28.351,6.588,'ffebcb',.755,.324),
    (1064,1,-32.43,27.427,6.559,'ffedca',.763,.311),
    (1069,1,-37.57,25.116,6.457,'ffeaca',.791,.311),
    (1074,1,-42.62,24.787,6.392,'ffe8c4',.836,.308),
    (1075,1,-44.13,24.526,6.431,'ffeac1',.824,.312),
    (1081,1,-86.353,24.281,6.243,'ffe3bc',.861,.292),
    (1086,2,-128.452,17.477,6.026,'ffd59d',.937,.24),
    (1090,2,-149.213,11.223,5.021,'ffb874',1.041,.206),
    (1094,2,-155.823,6.724,3.327,'ffa961',1.184,.163),
    (1096,2,-158.734,4.835,2.198,'ff9d56',1.262,.129),
    (1103,4,-166.886,1.014,.063,'ef744d',1.792,.037),
    (1107,4,-171.124,.538,.023,'ed6941',2.312,.029),
    (1115,4,-177.,.561,.013,'ec673d',2.463,.024),
    (1116,0,9.,14.91,5.231,'ffdeb4',.906,.337),
    (1124,1,-21.,30.746,6.781,'ffe4b9',.976,.32),
    (1128,1,-32.295,36.09,6.847,'fff2d3',.902,.296),
    (1129,2,-156.26,25.81,6.152,'ffdbb4',.931,.287),
    (1138,2,-175.834,17.66,5.741,'ffce92',.877,.281),
    (1144,2,-184.342,13.66,5.188,'ffc080',.788,.253),
    (1145,1,-55.52,26.41,6.451,'ffdc97',.911,.374),
    (1152,1,-71.77,38.15,6.198,'ffedcf',.98,.359),
    (1161,2,-143.,21.447,6.162,'ffd294',.848,.274)]
def tilt(steps):
    def path(t):
        p,(a,b,h),lens=frenet(steps,t)
        q=V(p)+V((cos(radians(a))*cos(radians(b)),sin(radians(a))*cos(radians(b)),sin(radians(b))))*h
        return p,q,lens
    return path
def montage():
    def shot(title,table,tstop=5.64,look=0):
        return camera(title,table[0][0],table[-1][0],tilt(table) if look else lambda t:frenet(table,t),stop=tstop)
    shot('11a   Cap a la llum',[
        (1013,-95.26,32.63,50.231,-25.,4.97,77.166,34.918),
        (1017,-101.31,46.71,65.621,-18.9,5.862,76.399,33.691),
        (1022,-102.713,64.06,78.791,-11.36,7.357,73.927,32.646),
        (1026,-88.144,74.364,89.143,-5.567,12.453,69.092,35.617),
        (1029,-73.836,80.712,96.196,-2.267,14.167,66.374,38.941)])
    shot('11b   Pedres a l’aire',[
        (1030,14.483,51.331,95.613,5.708,36.034,91.204,39.392),
        (1033,12.67,48.979,94.773,3.711,32.721,89.561,42.857),
        (1037,10.111,45.436,90.347,3.491,30.182,85.434,39.771),
        (1040,8.029,44.237,87.422,3.453,29.982,83.523,39.867),
        (1043,5.941,43.377,86.121,3.38,29.986,82.998,40.129),
        (1046,3.327,43.428,86.142,3.326,29.916,83.014,39.571),
        (1050,-.549,44.233,88.124,3.161,30.018,83.612,38.179)],4.825)
    shot('11c   Aturada',[
        (1051,-26.318,86.434,117.313,.226,22.371,78.322,26.624),
        (1059,-11.613,111.224,113.845,.0,15.271,79.081,25.733),
        (1067,7.233,123.816,100.917,.041,13.98,85.414,28.273),
        (1071,13.316,121.091,99.061,.059,14.731,87.028,28.855),
        (1074,16.425,116.501,97.49,.061,14.947,87.086,28.973)])
    shot('11d   El mantell i l’estel',[
        (1075,22.158,74.117,95.711,.719,23.878,121.479,32.128),
        (1081,34.861,64.974,112.715,.192,23.676,125.167,35.174),
        (1085,39.738,53.791,124.631,.633,24.843,128.704,38.413),
        (1086,40.64,51.243,127.416,.793,25.471,129.081,39.221)],4.521)
    # Cut from the shaft's crown to the star on its separate flight,
    # holding the moving star in the upper middle of a long-lens frame.
    shot('11d II   Estel suspès',[
        (1087,30.393,31.677,145.228,4.579,43.023,130.748,54.392),
        (1089,30.321,31.141,144.351,5.114,36.471,135.333,50.051),
        (1091,29.934,30.624,142.996,2.663,30.651,137.189,45.344),
        (1093,29.182,30.134,141.221,.814,25.733,136.992,42.072),
        (1095,28.187,29.263,139.976,.254,24.221,136.284,41.317),
        (1098,26.183,26.487,138.334,.187,23.824,134.723,42.792),
        (1101,23.517,23.341,137.734,.166,23.612,134.271,43.773),
        (1106,22.078,17.478,136.612,.139,23.563,134.572,46.207),
        (1110,21.632,14.037,135.977,.119,23.548,134.677,47.747),
        (1115,21.247,12.917,135.719,.12,23.55,134.721,48.314)],3.771)
    shot('11e   L’ala de Lluc',[
        (1116,70.31,44.11,138.16,4.31,12.138,118.07,32.05),
        (1120,61.386,43.526,139.124,6.571,13.487,122.41,32.75),
        (1125,46.219,43.914,136.136,8.741,12.772,126.853,35.47),
        (1128,40.411,44.622,131.474,9.413,12.323,128.136,36.773)],5.145)
    shot('11f   El lleó',[
        (1129,-30.233,33.645,135.833,-11.123,11.273,127.916,34.164),
        (1134,-28.941,30.114,135.437,-11.963,11.937,131.312,31.449),
        (1137,-27.644,27.866,133.911,-11.312,11.368,130.717,31.429),
        (1141,-26.394,25.561,130.545,-11.123,11.273,129.643,32.411),
        (1144,-26.041,23.216,128.62,-11.123,11.273,129.277,33.079)],4.676)
    shot('11g   Quatre testimonis',[
        (1145,29.836,-61.937,141.113,6.217,-9.433,127.987,33.176),
        (1150,21.493,-66.322,137.241,4.117,-8.872,126.414,35.651),
        (1156,9.821,-71.689,131.937,1.748,-7.813,123.936,36.781),
        (1161,-.887,-75.013,128.113,.312,-6.894,123.798,37.172)],5.207)
def skyline(first=1013,last=1161):
    parc(2023)
    if "vista" in args:
        from mediterra import farshore
        farshore()
    apse(new=True)
    campaniles('N',first,True);nativity(first,True)
    from passio import passion
    campaniles('P',first,True);passion(first,True)
    from treball import patina
    patina()
    naveout(first,True)
    from sagristia import sacristies
    sacristies(first,last)
    from coberta import services
    services(first,last)
    from mallorca import waiting
    waiting(first,last)
def look(first,last,sky,expo,shutter):
    sunlight(sky)
    atmosphere(glow=.108,haze=.921)
    breeze(sc,first,last);silhouette(sc)
    sc.cycles.diffuse_bounces=3
    veil(sc,.824,(.462,.579,.73,1));horizon(sc,(.483,.576,.703,1),.20);combined(sc)
    sc.frame_start=first;sc.frame_end=last
    anim(sc.view_settings,'exposure',expo)
    anim(sc.render,'motion_blur_shutter',shutter)
def build():
    first=1013;last=1115 if 'estel' in args else 1161
    llevant();stone()
    if 'cut' not in args:skyline(first,last)
    bases(first,last);ties(first,last)
    spine(first,last)
    hook=lanterns(first,last)
    from muntatge import raising,climb_start
    raising(first,last);climb_start(first,last)
    from manto import de_deu
    de_deu(first,last,hook)
    from tetramorf import symbols
    symbols(first,last,hook)
    from llums import homes,blue_hour
    if 'cut' not in args:homes(first,last)
    montage()
    look(first,last,HISTORIA,[(1013,-.213),(1029,-.109),(1030,-.207),(1050,-.181),(1052,-.126),(1068,-.141),(1074,-.143),(1075,-.14),(1089,-.207),(1095,-.093),(1099,.084),(1101,.126),(1106,.231),(1115,.245),(1116,-.147),(1129,-.201),(1141,-.17),(1144,-.112),(1145,-.051),(1161,-.105)],
        [(1013,.132),(1029,.131),(1030,.161),(1043,.159),(1050,.167),(1051,.144),(1069,.197),(1074,.361),(1075,.151),(1085,.132),(1087,.083),(1091,.098),(1094,.166),(1101,.135),(1106,.121),(1115,.157),(1116,.119),(1128,.129),(1137,.153),(1144,.162),(1145,.116),(1161,.129)])
    blue_hour(sc)
    if 'estel' in args:
        from pols import PANEL,speed
        tau=next(n for n in sc.node_tree.nodes if n.type=='MATH' and n.operation=='MULTIPLY' and n.inputs[1].default_value<-2.)
        anim(tau.inputs[1],'default_value',[(1013,-1.86),(1048,-1.572),(1051,-1.536),(1074,-1.777),(1086,-1.523),(1098,-1.612),(1115,-2.024)])
        for m in list(sc.timeline_markers):
            if m.frame>1115 or m.frame<1030:sc.timeline_markers.remove(m)
        sc.camera=next(m.camera for m in sc.timeline_markers if m.frame==1030)
        speed(PANEL,1013,1115)
    finish(option('take','EstelA'),'1016,1034,1042,1058,1069,1099,1114',1041)
if __name__=='__main__':build()

