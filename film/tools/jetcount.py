import sys, time; sys.path[:0]=['/home/claude/film']
t=time.time()
import lib
from lib import *
print('bpy', bpy.app.version_string, 'import %.1fs'%(time.time()-t))
t=time.time(); js=jet(0,0,0); print('jet %.1fs'%(time.time()-t))
for o in js: print(o.name, sum(len(p.vertices)-2 for p in o.data.polygons))
print('total', sum(len(p.vertices)-2 for o in js for p in o.data.polygons))
