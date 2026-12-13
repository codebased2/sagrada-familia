import sys,os
sys.path.insert(0,os.path.dirname(__file__))
from stage import *
from castlib import *
names=sorted(n.stem for n in C.glob('*.npz'))
sub=option('sub')
if sub:names=[n for n in names if sub in n]
cols=7;rows=math.ceil(len(names)/cols)
for i,n in enumerate(names):
    x=(i%cols-(cols-1)/2)*2.04;z=(rows-i//cols-1)*2.18
    ob=put(n,'Inventory',(x,0,z),-.12)
    d=asset(n)[1]
    if d[2]<max(d[:2]):ob.scale=(1.81/max(d),)*3
    print(i+1,n,np.round(d,3))
    font=D.curves.new(n,'FONT');font.body=n[:25];font.align_x='CENTER';font.size=.136
    label=obj(n,font,'Inventory');label.location=(x,-1.0,z-.16);label.rotation_euler.x=pi*.5;font.materials.append(mat(' label','fafafa',.8,0,.7))
ct=rows*2.18/2-.25
cam=camera('Wardrobe',1,5,lambda t:((0,-30,ct),(0,0,ct),45),stop=None)
cam.data.type='ORTHO';cam.data.ortho_scale=14.45
g=Geo();g.box((0,1.7,0),(35,.09,65),'333538');g.make('seamless','Inventory')
basic_sky(1,-80,35,3.6,'fff7eb',16,.43)
check(2,1792,5,'mint',height=round(rows*280))

