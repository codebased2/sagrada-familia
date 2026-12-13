"""Orthographic site diagnostics from the ICGC 2022 point cloud."""
from scan_stats import *
from PIL import Image,ImageDraw,ImageFont
from scipy.ndimage import maximum_filter
from pathlib import Path
base='#f8f4e8'; grid='#e1ded5'; ink='#173f47';line='#a35b41';muted='#647373'
def tx(d,xy,t,n=15,col=ink,bold=False,anchor='lm'):
 f=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial'+(' Bold' if bold else '')+'.ttf',n)
 d.text(xy,t,font=f,fill=col,anchor=anchor)
def draw(u,v,sel,xmin,xmax,ymin,ymax,zstep,scale,cap,shift=0,units=5,radius=1,mode='h',level=None):
 # plot horizontal and vertical in metres
 width=round((xmax-xmin)*scale);height=round((ymax-ymin)*scale)
 ox=65;oy=57
 m=Image.new('RGB',(width+100,height+113),base);d=ImageDraw.Draw(m)
 tx(d,(20,21),cap,20,ink,True)
 for i in range(int(xmin),int(xmax)+1):
  if i%units==0:
   pos=round((i-xmin)*scale)+ox
   tx(d,(pos,height+oy+22),str(i),14,muted,False,'mm')
   d.line((pos,oy,pos,oy+height),fill=grid,width=1)
 for i in range(int(ymin),int(ymax)+1):
  if i%zstep==0:
   pos=round((ymax-i)*scale)+oy
   tx(d,(ox-11,pos),str(i),14,muted,False,'rm')
   d.line((ox,pos,ox+width,pos),fill=grid,width=1)
 sel=sel&usable&(u>=xmin)&(u<xmax)&(v>ymin)&(v<=ymax)
 a=np.clip(np.floor((u[sel]-xmin)*scale).astype(int),0,width-1)
 b=np.clip(np.floor((ymax-v[sel])*scale).astype(int),0,height-1)
 z=np.clip(h[sel]+5,1,180)
 if mode=='h':
  data=np.zeros((height,width),dtype=np.uint8)
  np.maximum.at(data,(b,a),z.astype(np.uint8))
  if radius>0:data=maximum_filter(data,size=1+radius*2)
  palette=np.array([[155,168,176],[126,157,163],[57,112,121],[15,67,76],[49,64,86],[136,73,55],[204,124,60],[208,159,72],[172,86,54]])
  col=np.stack([np.interp(data,[0,10,30,50,65,90,110,140,169],palette[:,i])for i in range(3)],axis=-1)
  out=np.array(m);area=out[oy:oy+height,ox:ox+width];area[data>0]=col[data>0].astype('u1')
  m=Image.fromarray(out)
 else:
  pick=np.argsort(z)
  a=a[pick]+ox;b=b[pick]+oy
  vals=np.clip(rgb[sel][pick]/256.,0,255).astype('u1')
  out=np.array(m)
  for du in range(-radius,radius+1):
   for dv in range(-radius,radius+1):
    out[b+dv,a+du]=vals
  m=Image.fromarray(out)
 d=ImageDraw.Draw(m)
 if level is None:level=z0
 tx(d,(19,oy+height+45),'ICGC · 1 June 2022 · CC BY 4.0 · local metres · Z = elevation − %.2f m'%level,13,muted)
 return m
def make():
 targets={
 'survey':draw(x,y,h>1,-65,65,-65,65,10,11,'Roof plan   /   X towards Nativity, Y towards the apse',units=10,radius=1),
 'passion_section':draw(-y,h,(x<-26)&(abs(y)<30),-30,30,0,120,10,11,'Passion   /   exterior from the southwest',units=5,radius=1),
 'nativity_section':draw(y,h,(x>26)&(abs(y)<30),-30,30,0,120,10,11,'Nativity   /   exterior from the northeast',units=5,radius=1),
 'nave_section':draw(x,h,(y<-19)&(y>-48)&(abs(x)<35),-35,35,0,75,5,15,'Transverse section   /   nave, Y −48 to −19 m',radius=1),
 'apse_section':draw(y,h,(abs(x)<11)&(y>7)&(y<60),5,60,0,150,5,10,'Apse   /   central strip, X ±11 m',radius=1),
 'centre_section':draw(x,h,(abs(y)<19)&(abs(x)<26),-30,30,40,170,10,11,'Crossing   /   four Evangelists and Jesus',radius=1),
 'west_wall':draw(-y,h,(x>-28)&(x<-20)&(y<-10),10,60,0,65,5,17,'Passion side   /   outer wall and cornice',radius=1),
 'east_wall':draw(y,h,(x>20)&(x<28)&(y<-10),-60,-10,0,65,5,17,'Nativity side   /   outer wall and cornice',radius=1),
 'apse_plan':draw(x,y,(y>17)&(h>13)&(h<80),-35,35,15,55,5,17,'Apse roof   /   map of returns between 13 and 80 m',radius=1),
 'coloured':draw(x,y,h>1,-65,65,-65,65,10,9,'Roof plan   /   recorded colours',units=10,radius=1,mode='RGB')
 }
 Path('refs/ICGC').mkdir(exist_ok=True)
 for name,m in targets.items():m.save('refs/ICGC/'+name+'.png')
 thumb=Image.new('RGB',(1200,1590),'#e9e8e3')
 for i,m in enumerate(targets.values()):
  if i==9:continue
  v=m.copy();v.thumbnail((396,520));thumb.paste(v,((i%3)*400+(400-v.width)//2,(i//3)*530+(530-v.height)//2))
 thumb.save('refs/ICGC/proof.jpg',quality=94)
if __name__=='__main__':make()
