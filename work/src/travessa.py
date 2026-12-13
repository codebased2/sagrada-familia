"""Western portal. Support the centre spandrel across the future bronze doors,
with a bearing on the outer walls and shores arriving together with the pour."""
import os,sys
sys.path.insert(0,os.path.dirname(__file__))
import common
from rodar import openfile
openfile(common.option('from','07_Passio'))
from stage import *
cat='06 • Passió/34   Estintolament'
s=D.objects['Relleus de ponent • 021']
for c in channels(s):print('ACT',c.data_path,[(round(t.co.x,2),round(t.co.y,2)) for t in c.keyframe_points][:6])
first=next(round(t.co.x) for c in channels(s) if c.data_path=='hide_render' for t in c.keyframe_points if t.co.y<.5)
sc.frame_set(631)
print('POUR',first,s.data.materials[0].name,flush=True)
m=s.data.materials[0]
iron=mat('Passió • puntal','584943',.527,.453)
wood=D.materials.get('Timber') or D.materials.get('Formwork') or mat('Pont de fusta','815236',.84)
mat2=D.materials.get('Formwork') or mat('Taulell de fusta','9e7a58',.86)
# A continuous reveal is recessed 44 mm. Dressing on the front at the
# lowest bed separates the cold joint and its temporary form.
g=Geo()
g.box((-30.295,.0,7.724),(1.806,7.867,.688),m)
g.box((-31.194,.0,8.006),(.112,7.813,.128),m)
g.box((-31.223,.0,7.428),(.109,7.827,.087),m)
g.make('Llinda interior • suport',cat,first-1,bevel=.015)
g=Geo()
for y in (-3.006,-1.525,.0,1.525,3.006):
    for x in [-29.651,-31.051]:
        g.rod((x,y,.163),(x,y,7.072),.073,iron,12)
        for z in (.167,7.02):
            g.box((x,y,z),(.371,.329,.073),iron)
        for z in (2.19,4.318,6.621):g.rod((x-.013,y-.166,z),(x-.013,y+.166,z),.092,iron,8)
    g.beam((-31.366,y,7.124),(-29.335,y,7.124),.15,.162,wood)
    for z in (2.24,4.47):
        g.beam((-31.16,y,z),(-29.49,y,z),.124,.101,mat2)
        g.beam((-31.06,y,z+.042),(-29.636,y,z+2.234),.103,.121,wood)
for x in [-29.558,-30.341,-31.135]:
    g.beam((x,-3.518,7.271),(x,3.518,7.271),.219,.161,wood)
for j in range(24):
    g.box((-30.371,(j-11.5)*.294,7.367),(2.146,.289,.056),mat2 if j%3 else wood)
g.make('Puntals de la llinda',cat,first-4,654,bevel=.006)
for k in range(3):
    g=Geo()
    for j in range(7):
        y=2.61*(k-1)+(j-3)*.368
        g.box((-31.302,y,7.761),(.073,.359,.786),wood if j%3 else mat2)
        for z in [7.501,7.967]:
            g.rod((-31.341,y,z),(-31.392,y,z),.024,iron,8)
    for z in [7.501,7.967]:
        g.box((-31.399,(k-1)*2.61,z),(.126,2.602,.093),wood)
    g.make('Taulons en retirada %d'%k,cat,first-3,628+k*2,bevel=.004)
finish(option('take','PassioP'),'609,626,631,637,649,659',631)
