from aligned import *
import scan_views as v
from scan_views import tx,ink,grid,muted,base,Image,ImageDraw
from pathlib import Path
out=Path('refs/ICGC/aligned')
out.mkdir(exist_ok=True)
def plot(name,u,w,sel,xmin,xmax,ymin,ymax,zstep,scale,cap,units=5,radius=1):
 canvas=v.draw(u,w,sel,xmin,xmax,ymin,ymax,zstep,scale,cap,units=units,radius=radius,level=z0+3)
 canvas.save(out/(name+'.png'));return canvas
def small(canvas,cap,choices,size,filename):
 ox,oy,tw,th=size
 d=ImageDraw.Draw(canvas)
 tx(d,(ox,34),cap,35,ink,True)
 tx(d,(ox,76),'Aerial LiDAR · 1 June 2022 · church-floor datum in metres · X points to Nativity and Y to the apse',20,muted)
 for source,ix,iy in choices:
  m=source.copy();m.thumbnail((tw-6,th-8),Image.Resampling.LANCZOS)
  canvas.paste(m,(ox+tw*ix+(tw-m.width)//2,oy+th*iy+(th-m.height)//2))
 d.line((ox,canvas.height-49,canvas.width-ox,canvas.height-49),fill='#b9c4b7',width=2)
 tx(d,(ox,canvas.height-26),'Data © Institut Cartogràfic i Geològic de Catalunya · CC BY 4.0 · Sheets 430583 and 431583 · The plotted dots include site equipment and scaffolds.',15,muted)
 canvas.save(out/(filename+'.png'))
def make():
 west=plot('passion',-Y,H,(X<-27)&(abs(Y)<28),-27,27,0,117,10,15,'Passion   /   looking towards +X')
 east=plot('nativity',Y,H,(X>27)&(abs(Y)<28),-27,27,0,117,10,15,'Nativity   /   looking towards −X')
 small(Image.new('RGB',(1890,2050),base),'The eight bell towers',[(west,0,0),(east,1,0)],(31,102,914,1890),'bell_towers')
 nave=plot('nave',X,H,(Y<-18.5)&(Y>-51.8)&(abs(X)<30),-30,30,0,73,5,17,'Nave   /   Y from −51.8 to −18.5 m')
 ww=plot('west_wall',-Y,H,(X<-20)&(X>-27.5),10,55,0,45,5,20,'Passion side   /   X from −27.5 to −20 m')
 ew=plot('east_wall',Y,H,(X>20)&(X<27.5),-55,-10,0,45,5,20,'Nativity side   /   X from 20 to 27.5 m')
 dc=abs(Y-np.rint(Y/7.5)*7.5)
 raw=(abs(X)>21)&(abs(X)<25.25)&(Y>-52.5)&(Y<-19)
 # For a detailed close-up, project every bay onto one ideal seven-and-a-half metre strip.
 fold=(Y+3.75)%7.5-3.75
 folded=plot('buttresses',fold,abs(X),raw&(H>4.5)&(H<28),-4,4,21,26,1,114,'Both sides folded about the pier axes   /   |X| against local Y, Z 4.5–28 m',units=1,radius=2)
 apse=plot('apse_plan',X,Y,(Y>17)&(H>12)&(H<53),-27,27,15,50,5,17,'Apse roof plan   /   Z from 12 to 53 m')
 D=np.hypot(X-.1,Y-23.5);ang=np.rad2deg(np.arctan2(X-.1,Y-23.5));m=(abs(ang)<80)&(D<27)
 radial=plot('apse_sections',D,H,m&(H>9),7,26,10,55,5,33,'Apse section   /   radius from Mary against Z',units=2)
 apse_chapel=plot('chapel_roofs',D,H,m&(H>9)&(abs(ang-np.rint(ang/(180/7))*180/7)<5),7,26,10,55,5,33,'Chapel axes   /   radius from Mary against Z',units=2)
 mary=plot('mary',X,H,(abs(Y-23.5)<12)&(Y>=23.5)&(abs(X)<13),-13,13,30,142,5,14,'Mary   /   half-tower facing the apse')
 plan=plot('roof_plan',X,Y,H>4,-55,55,-60,55,10,14,'Roof plan   /   the full building and construction crane',units=10,radius=1)
 centre=plot('central_towers',X,H,(abs(Y)<18)&(abs(X)<24),-25,25,45,166,10,14,'Central towers   /   the crane amid the unfinished crowns')
 small(Image.new('RGB',(2050,2350),base),'Side walls, recurring piers and the apse',[(ww,0,0),(ew,1,0),(folded,0,1),(apse,1,1)],(27,110,998,1080),'walls')
 small(Image.new('RGB',(1610,1740),base),'Apse roof and chapel intervals',[(radial,0,0),(apse_chapel,1,0)],(27,100,778,1575),'apse')
def previews():
 for n in ['apse','walls','bell_towers']:
  m=Image.open(out/(n+'.png'));m.thumbnail((755,802),Image.Resampling.LANCZOS);m.save(out/(n+'_small.jpg'),quality=92)
if __name__=='__main__':make();previews()
