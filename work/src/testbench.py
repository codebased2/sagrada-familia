import sys,os
sys.path.insert(0,os.path.dirname(__file__))
from stage import *
g=Geo();g.box((0,0,-.5),(84,84,1),'Site soil')
g.make('Ground','Works')
for n in range(6):
    g=Geo()
    for i in range(58):
        start=i*2-46
        g.roughblock(start+n%2,1.,n*.68+.35,1.995,2,.678,.032,CUT if (n+i)%3 else NAT,.01)
    for i in range(9):
        g.lancet(i*3-12,0,4.08,2.2,5,'Glass',EARLY)
    g.make('Course','Works',12+n*3,arrival=.45)
g=Geo()
for i in range(1650):
    g.sphere((R.uniform(-24,24),R.uniform(-14,17),R.random()*.029),(.19*R.random(),.086,.05),R.choice([NAT,CUT,DARK]),7,4,.22)
g.make('Rubble','Works')
camera('Tessera',1,1440,lambda t:((4+t,-7,1.52),(0,0,2.45),39),stop=3.2)
basic_sky()
finish('Trial','41,42',41)

