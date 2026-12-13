from profiles import *
root=Path('models/ICGC')
def quantile(vec,p):
 return num(np.quantile(vec,p))if len(vec)>=5 else ''
def bands():
 # Stack measurements from sides of the four rear bays. Reject the attached cloister and work sheds at the edges.
 m=usable&(Y<-18.5)&(Y>=-52.5)&(abs(X)>20)&(abs(X)<25.15)
 pitch=abs(Y-np.rint(Y/7.5)*7.5)
 vals=[]
 for a,b in [(2,7),(7,13),(13,17),(17,22),(22,28),(28,30),(30,32),(32,35),(35,38),(38,42)]:
  for label,lo,hi in [('Pier core',0,.625),('Pier shoulder',.625,1.25),('Window edge',1.25,1.875),('Window field',1.875,3.125),('Bay axis',3.125,3.751)]:
   mask=m&(H>=a)&(H<b)&(pitch>=lo)&(pitch<hi)
   e=abs(X[mask])
   vals.append({'z_low':a,'z_high':b,'position':label,'abs_y_from_pier_min':lo,'abs_y_from_pier_max':min(hi,3.75),'n':len(e),'abs_x_p10':quantile(e,.1),'abs_x_p50':quantile(e,.50),'abs_x_p93':quantile(e,.93)})
 output(root/'nave_wall_bands.csv',vals)
 peakrows=[]
 for sg in (1,-1):
  for xc,yc in [(22.65,y0)for y0 in np.arange(-48.75,-17,7.5)]+[(26.05,-15)]:
   q=usable&(abs(X-xc*sg)<1.65)&(abs(Y-yc)<1.65)&(H>40.2)&(H<41.6)
   if not q.any():continue
   peakrows.append(dict(group='Nave pediment',x=num(np.median(X[q])),y=num(np.median(Y[q])),z_high=num(H[q].max()),n=int(q.sum())))
 for sg in (1,-1):
  for angle in [12.86,38.57,64.29]:
   xc=.1+sg*17.2*np.sin(np.radians(angle));yc=23.5+17.2*np.cos(np.radians(angle))
   q=usable&(abs(X-xc)<1.6)&(abs(Y-yc)<1.6)&(H>47)&(H<51.5)
   if not q.any():continue
   peakrows.append(dict(group='Apse pinnacle',x=num(np.median(X[q])),y=num(np.median(Y[q])),z_high=num(H[q].max()),n=int(q.sum())))
 output(root/'roof_finials.csv',peakrows)
def apse():
 d=np.hypot(X-.1,Y-23.5);az=np.degrees(np.arctan2(X-.1,Y-23.5))
 a=usable&(abs(az)<79)&(d<24)
 vals=[]
 for lo in np.arange(8.,24.,.5):
  for part in ('Chapel axis','Pinnacle axis','Combined'):
   m=a&(d>=lo)&(d<lo+.5)&(H>8)&(H<52)
   near=abs(az-np.rint(az/(180/7))*(180/7))
   if part=='Chapel axis':m=m&(near<6)
   elif part=='Pinnacle axis':m=m&(near>9)
   vals.append(dict(zone=part,r_min=num(lo),r_max=num(lo+.5),n=int(m.sum()),z10=quantile(H[m],.1),z25=quantile(H[m],.25),z50=quantile(H[m],.5),z75=quantile(H[m],.75),z95=quantile(H[m],.95),z99=quantile(H[m],.99)))
 output(root/'apse_roof.csv',vals)
 vals=[]
 for lo in np.arange(36.,138.,3.):
  # Restrict to the outward facing semicircle so the crane behind Mary does not bias the estimate.
  m=a&(d<12.15)&(H>=lo)&(H<lo+3)
  if m.sum()<8:continue
  vals.append(dict(z_mid=num(lo+1.5),z_min=num(lo),z_max=num(lo+3),n=int(m.sum()),r10=quantile(d[m],.10),r50=quantile(d[m],.5),r90=quantile(d[m],.90),note='star' if lo>=132 else 'shaft and crown' if lo>=108 else 'stone envelope'))
 output(root/'mary_sections.csv',vals)
def tops():
 rows=[]
 for fam,name,ox,oy,top in groups:
  m=usable&(abs(X-ox)<5)&(abs(Y-oy)<3.7)&(H>top-8)&(H<top+6)
  q=m&(H>top-2.0)
  rows.append(dict(facade=fam,tower=name,measured_tip_x=num(np.median(X[q])),measured_tip_y=num(np.median(Y[q])),max_z=num(H[m].max()),p99_z=quantile(H[m],.99),n=int(m.sum()),note='scaffold on tip' if name=='Matthias' else 'few isolated returns above main cap' if name=='Bartholomew' else 'sampled upper envelope'))
 output(root/'bell_tower_tops.csv',rows)
if __name__=='__main__':bands();apse();tops()
