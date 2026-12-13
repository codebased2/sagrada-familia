"""Plaça de Gaudí, June 2026. A low lens across the real park axis."""
import sys,os
sys.path.insert(0,os.path.dirname(__file__))
from rodar import openfile,clear_cameras
import common
openfile(common.option('from','CreixE'))
from matinada import *
from eixos import roadbase
from machina import frenet
from stage import finish
ETA=roadbase(126.,.0)+.2138
FIRST,LAST=1278,1295
def axis(x,y,z,az,elev,lens):
    a,b=radians(az),radians(elev)
    p=V((x,y,z+ETA))
    target=p+V((-cos(a),sin(a),tan(b)))*146.
    return p,target,lens
def test():
    for f,entry in enumerate([
      (143.211,-15.162,1.421,2.117,18.54,14.931),
      (146.133,-11.378,1.946,2.553,19.614,15.694),
      (143.596,-14.021,.877,3.121,16.136,13.416),
      (147.113,-7.247,1.323,.22,18.563,15.987),
      (143.685,11.389,.421,-3.845,12.113,12.153),
      (144.173,4.754,.692,-1.956,18.633,15.344),
      (143.614,-9.812,.803,2.19,18.636,14.965),
      (141.711,-17.118,1.374,2.539,19.842,15.417),
      (145.623,-5.226,1.434,.347,18.317,14.675),
      (148.153,.732,1.267,-.167,18.572,15.317),
      (144.121,-10.677,.482,1.883,16.741,13.43),
      (140.711,-15.171,1.871,4.133,20.371,15.425),
      (139.911,-17.113,1.861,4.151,21.414,16.67),
      (138.113,-11.738,1.346,4.166,20.613,15.582),
      (146.321,-8.347,.587,1.331,17.916,14.812),
      (142.351,-16.991,1.849,4.177,20.113,15.92),
      (141.287,-14.137,1.338,2.447,19.179,15.437),
      (145.311,-9.143,1.644,2.114,18.955,15.471)],1278):
        camera('13d   Contracamp %d'%f,f,f,lambda t:axis(*entry),stop=5.29)
def bank():
    camera_path=[
        (1278,133.196,-16.627,.397,6.163,19.264,12.615),
        (1282,132.116,-16.542,.455,6.223,20.925,12.942),
        (1288,130.052,-16.225,.636,6.169,23.822,13.637),
        (1295,128.721,-16.032,.749,6.111,25.119,13.987)]
    def shot(t):
        p,q,l=frenet([(*row[:6],.0,row[6]) for row in camera_path],t)
        return axis(*p,q[0],q[1],l)
    camera('13d   Festa de la llum',1278,1295,shot,stop=6.71)
def build():
    clear_cameras(FIRST,LAST)
    facanes(True,3.617)
    from claraboia import reveals,alcoves,trees
    reveals();alcoves();trees()
    sc.frame_start=FIRST;sc.frame_end=LAST
    bank()
    from pols import speed,MAP13
    speed(MAP13,1278,1309)
    from riba import riba
    riba()
    finish(option('take','EstanyA'),'1278,1281,1284,1287,1290,1292,1295',1294)
if __name__=='__main__':build()
