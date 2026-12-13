"""12  •  The 710, the last panel, the palmwork. 2024–25."""
import sys,os
sys.path.insert(0,os.path.dirname(__file__))
from estel import *
from ajust import *
from vora import terminal
from tetramorf import symbols
from manto import de_deu
from muntatge import raising
FIRST,LAST=1162,1218
SUN=[
 (1162,2,-63.372,15.148,5.534,'ffe6c4',1.124,.239),
 (1166,1,-126.077,34.114,6.729,'fff1dd',.929,.315),
 (1170,1,-172.635,27.683,5.467,'ffe9ca',.981,.337),
 (1174,0,-154.711,25.733,6.215,'ffddab',.629,.256),
 (1179,2,-113.621,14.241,5.391,'ffc270',.534,.177),
 (1180,2,-92.114,5.154,6.206,'ffc476',.632,.248),
 (1193,2,-92.071,5.19,6.164,'ffc275',.607,.224),
 (1200,2,-92.003,5.209,6.143,'ffc27b',.609,.218),
 (1201,1,-7.883,36.313,6.73,'fff1df',.856,.308),
 (1206,1,-52.421,46.739,6.928,'fff3df',.756,.303),
 (1211,2,-96.31,46.117,6.113,'ffecd0',.85,.317),
 (1215,2,-142.31,28.217,5.713,'ffdfac',.868,.267),
 (1218,2,-173.46,13.272,4.874,'ffd08e',.91,.198)]
def railcam(t):
    p,q,l=frenet([
        (1180,-.967,3.399,139.524,.116,-.134,140.117,29.616),
        (1185,-.617,3.281,139.746,.107,-.027,140.163,29.078),
        (1190,-.069,3.222,140.142,.063,.0,140.172,29.427),
        (1195,.503,3.114,140.378,.026,.0,140.039,30.072),
        (1198,.815,3.038,140.422,.006,.04,139.932,30.743),
        (1200,.994,2.986,140.392,-.047,.076,139.886,30.992)],t)
    return world(*p),world(*q),l
def chambers():
    shot=lambda cap,table,F:camera(cap,table[0][0],table[-1][0],lambda t:frenet(table,t),stop=F)
    shot('12a  •  Una nova grua a la nau',[
        (1162,-98.913,-39.442,99.134,.0,-3.781,119.373,34.913),
        (1167,-101.859,-26.367,104.413,.0,-6.118,119.742,33.771),
        (1173,-103.713,-9.117,112.764,.0,-9.373,122.411,32.627),
        (1179,-102.713,7.611,123.438,.0,-9.913,126.941,32.122)],6.164)
    cam=camera('12b  •  A la junta',1180,1200,railcam,stop=11.049,focus=lambda t:prop(1180+20*t,[(1180,2.462),(1189,2.437),(1195,2.411),(1200,2.424)]))
    shot('12c  •  Ceràmica i palmes',[
        (1201,34.131,-8.614,128.678,1.784,-4.869,145.807,30.643),
        (1204,34.992,-4.951,132.635,1.443,-2.311,148.417,32.907),
        (1208,35.734,.017,137.471,.718,-.544,148.572,34.073),
        (1212,35.186,5.582,142.392,.0,.0,148.197,36.453),
        (1218,33.761,14.637,149.571,.0,.0,149.717,38.567)],5.728)
def litho():
    first,last=FIRST,LAST
    stone();llevant()
    cut='cut' in args
    if not cut:skyline(first,last)
    bases(first,last);ties(first,last);spine(first,last)
    lanterns(first,last,'X' if cut and 'others' not in args else None)
    raising(first,last)
    if not cut or 'others' in args:
        de_deu(first,last,None)
        symbols(first,last)
    terminal(first,last)
    closing(first,last)
    from bastida_alta import scaffold
    scaffold(first,last)
    chambers()
    look(first,last,SUN,[(1162,-.181),(1179,-.012),(1180,.068),(1185,.111),(1187,.171),(1191,.437),(1198,.534),(1200,.582),(1201,-.146),(1218,-.109)],
        [(1162,.141),(1179,.13),(1180,.171),(1191,.156),(1200,.191),(1201,.154),(1218,.137)])
    from contra import optical
    optical(1180,1200,SUN,world,PERSONAL)
    from pols import speed,MAP12
    speed(MAP12,1145,1218)
    finish(option('take','CotaA'),'1162,1176,1181,1195,1201,1217',1195)
if __name__=='__main__':litho()
