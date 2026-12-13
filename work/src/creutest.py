"""Telephoto silhouettes at construction viewpoints and the six completed lights."""
import sys,os
sys.path.insert(0,os.path.dirname(__file__))
from creu import *
from ponent import stone
from pedres import llevant
stone();llevant()
if 'base' in args:
    from vora import terminal
    terminal(1236,1260)
    bases(1236,1260)
    lanterns(1236,1260,'X')
for k in ['foot','core','N','P','G','M','apex']:
    g=piece(k,(.041,-.015,HUBMID))
    g.make(NOMS[k],XCAT)
p=[(-8.,28.,136.87),(24.67,27.33,144.13),(-21.407,15.1,169.38),(-3.,-29.873,166.31),(25.,4.,178.674),(-14.421,-18.269,173.12),(24.671,8.302,175.966),(-28.,-13.,151.)]
if 'base' in args:p=[tuple(v*2 if i<2 else v for i,v in enumerate(q)) for q in p]
for i,pt in enumerate(p):
    target=(.0,.0,164.079 if i not in (0,1) else 163.861)
    if 'base' in args:target=(.0,.0,151.267)
    lens=(V(pt)-V(target)).length*(.562 if 'base' in args else 1.017)
    camera('Estudi • creu %d'%i,1236+i,1236+i,lambda t:(pt,target,lens),stop=8)
camera('Estudi • llum',1244,1260,lambda t:((28.,22.,153.),(.0,.0,163.38),36.5),stop=5.68)
sunlight([(1236,1,-18.614,31.573,6.713,'fff0d1',.781,.358),(1240,1,-97.,43.392,7.223,'fff5df',.898,.347),(1243,2,-163.,12.381,5.77,'ffcb8b',.964,.274),(1250,4,-182.,3.114,.626,'ff8066',1.893,.097),(1260,4,-187.,.632,.012,'ff7543',2.108,.012)])
atmosphere()
sc.view_settings.exposure=-.167
sc.render.use_motion_blur=False;sc.frame_start=1236;sc.frame_end=1260
finish(option('take','CreuA'),'1236,1238,1240,1243,1260',1238)
