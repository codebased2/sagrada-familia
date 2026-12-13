"""Estimate tower skin dimensions in the registered section, conservatively flagging obstructions."""
from aligned import *
from scipy.optimize import least_squares
from scipy.ndimage import gaussian_filter1d
from scipy.signal import find_peaks
def output(path,rows):
 with open(path,'w',newline='') as f:
  writer=csv.DictWriter(f,fieldnames=list(rows[0]));writer.writeheader();writer.writerows(rows)
def num(v):
 if not np.isfinite(v):return ''
 return round(float(v),3)
def ell(pts,ox,oy,rx0,ry0):
 xx,yy=pts.T
 def resid(s):
  cx,cy,rx,ry=s
  q=np.hypot((xx-cx)/rx,(yy-cy)/ry)
  return np.r_[(q-1)*np.sqrt(rx*ry),(cx-ox)*2,(cy-oy)*2,(rx-rx0)*1.25,(ry-ry0)*1.25]
 bounds=([ox-.88,oy-.65,max(.22,rx0-.95),max(.22,ry0-.87)],[ox+.88,oy+.65,rx0+.85,ry0+.83])
 first=[ox,oy,rx0,ry0]
 ls=least_squares(resid,first,bounds=bounds,loss='soft_l1',f_scale=.21,max_nfev=45)
 cx,cy,rx,ry=ls.x
 angular=np.arctan2((yy-cy)/ry,(xx-cx)/rx)*6/np.pi
 dev=abs(resid(ls.x)[:-4])
 mask=dev<.54
 sec=len(np.unique(np.floor(angular[mask])))
 return *ls.x,int(mask.sum()),sec,np.median(dev)
groups=[('Nativity','Barnabas',33.5,-15,98.5),('Nativity','Simon',33.5,-7.5,107.1),('Nativity','Jude',33.5,7.5,107.1),('Nativity','Matthias',33.5,15,98.5),('Passion','James the Less',-36,15,102.1),('Passion','Bartholomew',-35.5,7.5,112.1),('Passion','Thomas',-35.5,-7.5,112.1),('Passion','Philip',-36,-15,102.1)]
def towers():
 rows=[]
 for fam,name,ox,oy,top in groups:
  a=usable&(abs(X-ox)<5.1)&(abs(Y-oy)<3.72)
  xx,yy,hh=X[a],Y[a],H[a]
  for z in np.arange(32,top-1,3):
   rel=z/top
   q=(hh>=z-1.5)&(hh<z+1.5)
   if q.sum()<12:continue
   base=np.interp(rel,[.25,.44,.55,.65,.75,.83,.9,.94,.98,1],[3.65,3.50,3.3,2.94,2.43,1.85,1.35,1.24,1.8,.95])
   rx0=base*(1.20 if fam=='Passion' and rel<.88 else 1.0);ry0=base
   cx,cy,rx,ry,n,sec,err=ell(np.stack([xx[q],yy[q]],axis=1),ox,oy,rx0,ry0)
   confidence='sampled'
   if z<42 or sec<6 or n<26 or err>.48:confidence='partial'
   if z>top-14:confidence='finial'
   if name=='Matthias' and z>=68:confidence='scaffolding'
   rows.append(dict(facade=fam,tower=name,z_m=num(z),cx_m=num(cx),cy_m=num(cy),x_radius_m=num(rx),y_radius_m=num(ry),inliers=n,sectors_of_12=sec,median_residual_m=num(err),note=confidence))
 return rows
def profiles():
 rows=towers();output(root/'bell_tower_sections.csv',rows)
 print('bell towers')
 summaries=[]
 for fam in ['Nativity','Passion']:
  for group in ['outer','inner']:
   group_names={'Barnabas','Matthias','James the Less','Philip'}if group=='outer'else{'Simon','Jude','Bartholomew','Thomas'}
   for z in range(35,102,6):
    vals=[r for r in rows if r['facade']==fam and r['tower']in group_names and r['z_m']==z and r['note']=='sampled']
    if not vals:continue
    x0,y0,rx,ry=np.median([[abs(r[k]) for k in ('cx_m','cy_m','x_radius_m','y_radius_m')] for r in vals],axis=0)
    summaries.append(dict(facade=fam,pair=group,z_m=z,x_axis_m=num(x0 if fam=='Nativity'else -x0),abs_y_m=num(y0),radius_x_m=num(rx),radius_y_m=num(ry),towers=len(vals)))
    print(fam[:3],group[0],z,*np.round([x0,y0,rx,ry],2),len(vals))
 output(root/'bell_tower_pairs.csv',summaries)
if __name__=='__main__':profiles()
