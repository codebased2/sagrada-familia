"""One 29-frame travelling close-up, 30 November 2022.
The crane is simulated in the original timeline then resampled, including
the luff, bridle shape and camera. The city remains at the November state.
"""
import sys,os
sys.path.insert(0,os.path.dirname(__file__))
from estel import *
from tetramorf import symbols,lio
from manto import de_deu
from viatge import main_crane
from pols import speed,MAP11
FIRST=1133;LAST=1144
SUN=[
 (1133,1,-156.751,24.373,6.761,'ffeccc',.568,.173),
 (1138,1,-158.572,24.161,6.591,'ffe6c3',.594,.169),
 (1144,1,-159.841,23.818,6.447,'ffe1b8',.601,.157)]
def marker():
    table=[
    (1133,-24.976,21.176,134.512,-11.911,14.227,136.879,37.142),
    (1135,-25.641,21.686,134.673,-11.639,12.822,134.723,39.421),
    (1138,-26.743,22.948,135.184,-11.451,11.836,131.713,41.239),
    (1141,-28.117,24.537,135.311,-11.28,11.583,129.881,43.061),
    (1144,-29.316,26.087,134.769,-11.12,11.412,129.693,41.719)]
    camera('11e  •  Evangeli de Marc',FIRST,LAST,lambda t:frenet(table,t),stop=6.7)
def impression():
    first=FIRST;last=LAST
    stone();llevant()
    if 'cut' not in args:
        skyline(first,last)
        bases(first,last);ties(first,last);spine(first,last)
    lanterns(first,last)
    from muntatge import raising,climb_start
    raising(first,last)
    de_deu(first,last,None)
    p,a=record('M',M_LIFT,M_FACE)
    hook=main_crane(p,a,first,last)
    symbols(first,last,hook)
    from cingos import braces
    braces()
    marker()
    look(first,last,SUN,[(1133,-.391),(1138,-.351),(1144,-.321)],[(1133,.218),(1137,.317),(1141,.326),(1144,.362)])
    tau=next(n for n in sc.node_tree.nodes if n.type=='MATH' and n.operation=='MULTIPLY' and n.inputs[1].default_value<-2.)
    tau.inputs[1].default_value=-1.532
    speed(MAP11,1116,1144)
    finish(option('take','LleoA'),'1116,1118,1121,1127,1133,1137,1142,1144',1138)
if __name__=='__main__':impression()

