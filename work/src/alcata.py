import sys,os
sys.path.insert(0,os.path.dirname(__file__))
from estel import *
from gloria import *
from common import *
def study():
    first=1296
    stone();llevant()
    if 'wall' in args:waiting(first,1440)
    portico(first,1440);skylights(first,1440)
    campaniles('G',first,False)
    if 'full' in args:
        from gloria import joints,chapels
        joints(first,1440);chapels(first,1440)
    cameras=[
        ('Alçat',1296,1369,(0,-1402.,59.67),(0,-56.,59.67),207.113),
        ('Vistes',1370,1381,(51.,-162.,44.),(0.,-56.,51.74),16.92),
        ('Nàrtex',1382,1391,(4.471,-94.513,12.101),(1.,-57.,19.744),17.593),
        ('Vitrall',1392,1400,(37.,-100.,32.81),(1.,-56.,36.514),24.64),
        ('Alçat complet',1401,1440,(0,-1402.,59.67),(0,-56.,59.67),207.113)]
    for s,a,b,p,q,l in cameras:
        camera(s,a,b,lambda t:(p,q,l),stop=0)
    sunlight([(1296,1,-44.,23.41,5.887,'ffebd1',1.193,.236),
    (1440,1,-24.462,19.616,6.351,'ffdbb8',1.183,.244)])
    sc.frame_start=1296;sc.frame_end=1440
    finish(option('take','GloriaA'),'1331,1352,1370,1382,1392,1401',1401)
if __name__=='__main__':study()
