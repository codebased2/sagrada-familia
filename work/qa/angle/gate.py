# The temporary kerbside ticket line is local to this still. Dimensions from the photograph.
import numpy as np, math
from math import pi,cos,sin
D=bpy.data
coll=D.collections.new('Passió  /  Accés de Sardenya');S.collection.children.link(coll)
def enllac(n,m):
 o=D.objects.new(n,m);coll.objects.link(o);return o
class Form:
 def __init__(self):
  self.verts=[];self.faces=[]
 def strip(self,rows,ends=True):
  prev=None
  for row in rows:
   i=len(self.verts);N=len(row)
   self.verts.extend(row)
   if prev is not None:
    for j in range(N):
     nxt=(j+1)%N;self.faces.append((prev+j,prev+nxt,i+nxt,i+j))
   elif ends:self.faces.append(list(range(i,i+N))[::-1])
   prev=i
  if ends:self.faces.append(list(range(i,i+N)))
 def box(self,org,dim,rot=0):
  co=Vector(org);m=Matrix.Rotation(rot,3,'Z')
  self.strip([[tuple(co+m@Vector((a*dim[0]*.5,b*dim[1]*.5,z*dim[2]*.5))) for a,b in [(-1,-1),(1,-1),(1,1),(-1,1)]] for z in (-1,1)])
 def cyl(self,xy,rings,n=16):
  self.strip([[(xy[0]+r*cos(i*pi*2/n),xy[1]+r*sin(i*pi*2/n),z) for i in range(n)] for z,r in rings])
 def tube(self,a,b,r,s=None,n=8):
  x=Vector(a);y=Vector(b);q=(y-x).to_track_quat('Z','Y')
  self.strip([[tuple(p+q@Vector((d*cos(i*pi*2/n),d*sin(i*pi*2/n),0))) for i in range(n)]for p,d in [(x,r),(y,s or r)]])
 def save(self,n,shade=.58,b=.0):
  m=D.meshes.new(n);m.from_pydata(self.verts,[],self.faces);m.update()
  o=enllac(n,m);o.color=(shade,shade,shade,1)
  if b:
   be=o.modifiers.new('Arestrictes','BEVEL');be.width=b;be.segments=2;be.limit_method='ANGLE'
  return o
PAVE=Form();G=Form();L=Form();GL=Form();B=Form();BX=Form()
PAVE.box((-59.5,0,-.921),(27.5,93.,.65))
PAVE.box((-52.2,0,-.3),(3.5,61,.44))
PAVE.save('Paviment de Sardenya',.45)
x=-55.50
for j in range(29):
 y=28.2-j*1.51
 top=2.68+.013*y
 G.box((x,y,top/2-.301),(.082,.089,top+.69))
 G.box((x,y,top+.012),(.098,.107,.045))
 if j!=28:
  G.box((x,y-.755,top-.044),(.063,1.523,.081))
  G.box((x,y-.755,.436),(.078,1.528,.063))
  G.box((x,y-.755,-.454),(.072,1.526,.117))
  for k in range(1,12):
   yy=y-k*1.51/12
   G.box((x+.007,yy,top*.5-.269),(.022,.023,top+.423))
  if j in [3,4,5,10,11,12,13,14,15,19]:
   G.tube((x+.06,y-.014,top-.114),(x+.06,y-1.498,.441),.026)
   for z in [.183,1.82]:G.cyl((x-.048,y-.037),[(z,.044),(z+.119,.044)])
  else:GL.box((x+.045,y-.755,top-.779),(.033,1.492,1.443))
G.save('Reixa modular  ·  Sardenya',.19,.007);GL.save('Paravent',.33,.006)
BX.box((x+.23,31.972,2.209),(.39,7.71,5.82))
for y in [28.23,29.4,30.6,31.8,33]:
 BX.box((x-.016,y,2.159),(.046,.047,5.831))
BX.save('Entrada lateral',.23,.01)
for xx,yy,hh in [(-53.4,19.1,9.49),(-56.41,28.414,6.682)]:
 L.cyl((xx,yy),[(-.441,.19),(.096,.19),(.11,.142),(.71,.142),(.86,.094),(hh-.72,.074),(hh-.676,.092),(hh-.633,.074),(hh,.066)])
 if hh>7:
  for k in range(2):
   z=hh-k*1.22
   L.box((xx,yy,z),(.137,1.518,.074))
   for i in [-1,0,1]:
    xa=xx+.086;ya=yy+i*.586
    L.tube((xa-.072,ya,z),(xa,ya,z+.23),.027)
    L.box((xa,ya,z+.246),(.233,.317,.267))
    L.box((xa+.133,ya,z+.263),(.035,.289,.221))
 else:
  L.cyl((xx,yy),[(hh-.334,.106),(hh-.148,.157),(hh,.171),(hh+.036,.156),(hh+.053,.12),(hh+.317,.105),(hh+.331,.004)])
L.save('Llums del recinte',.34,.006)
for j,(y,z,w,h) in enumerate([(7.055,2.38,6.723,.747),(20.036,2.61,2.607,.606),(-4.86,2.224,3.929,.677)]):
 B.box((x-.095,y,z),(.093,w,h))
 B.box((x-.15,y+w*.5-.432,z),(.032,.822,h-.048))
 if j!=1:
  tx=D.curves.new('Rètol','FONT');tx.body='Tickets';tx.size=.501;tx.extrude=.013;tx.bevel_depth=.004
  tx.align_x='CENTER';tx.align_y='CENTER'
  label=enllac('Rètol  ·  Tickets',tx);label.location=(x-.16,y+w*.5-1.991,z)
  label.rotation_euler=(pi/2,0.,-pi/2);label.color=(.031,.032,.035,1)
for y,h,w in [(30.102,3.431,1.038),(28.865,3.452,1.133),(21.101,2.91,.753),(-5.392,2.487,.873)]:
 B.box((x-.186,y,(h-.56)*.5),(.081,w,h+.56))
 B.box((x-.24,y,h-.28),(.031,w*.928,.541))
 for i in range(3):B.box((x-.24,y+.052,h-.831-i*.127),(.039,w*(.71 if i!=2 else .396),.057))
B.save('Informació i accés',.85,.007)
for j,(px,xpos,n,h,rot) in enumerate([(413,-60.78,'woman-in-sweater',1.71,-1.46),(447,-60.26,'man-in-casual-clothes',1.819,-2.384),(533,-58.121,'man-in-sweater',1.823,-.44),(652,-58.827,'old-woman-with-cane',1.642,1.31),(666,-59.423,'woman-in-winter-coat',1.723,-.051),(685,-57.88,'man-in-bomber-jacket',1.78,-.911),(857,-58.11,'chinese-woman-in-casual-clothes',1.674,1.317),(295,-56.281,'man-in-denim-jacket',1.819,2.147)]):
 f=Q.parents[1]/'cast'/'mesh'/(n+'.npz')
 with np.load(f) as mesh:
  vs=mesh['v'];fs=mesh['f'];m=D.meshes.new(n);m.from_pydata(vs.tolist(),[],fs.tolist())
  m.polygons.foreach_set('use_smooth',np.ones(len(fs),dtype=np.bool_));m.update()
 o=enllac('Visitant  ·  '+n,m)
 pp=np.array(data['cam']);matrix=np.array(data['basis'])
 ray=matrix@np.array([(px-115-383-pp[7])/pp[6],(512+pp[8]-997)/pp[6],-1])
 y=pp[1]+(xpos-pp[0])*ray[1]/ray[0]
 o.location=(xpos,y,-.59);o.rotation_euler.z=rot;o.scale=(h/np.ptp(vs[:,2]),)*3
 o.color=(.58,.57,.53,1)

