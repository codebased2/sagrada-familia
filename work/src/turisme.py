import sys,os
sys.path.insert(0,os.path.dirname(__file__))
from futur import *
import barcelona
import visita
import eixample
stone();llevant();barcelona._chart=True
eixample.marina("late")
visita.marina()
finale()
look(1310,1440,DAY,[(1313,-.169),(1325,-.115)],[(1310,.15)])
camera('street study',1291,1291,lambda t:((75.,-60.,33.),(58.,-14.,.0),27.248),stop=8.)
sc.frame_start=1291
finish(option("take","PortaA"),"1291,1315,1321",1291)
