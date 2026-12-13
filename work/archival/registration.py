"""Control points for displaying Barcelona sheet E4 alongside ICGC orthophotos."""
import numpy as np
from pathlib import Path
import json
# Source is x,y on a 1260px view of a 3200px square in CAT1668 at 1040,1360.
# Destination on a 1260px square of the full 768m 2025 orthophoto.
# Record junction centres at ground level. Columns run from Carrer de Roger de Flor to Carrer de los Castillejos.
COL=['Roger de Flor','Nàpols','Sicília','Sardenya','Marina','Lepant','Padilla','Castillejos']
ROW=['Indústria','Còrsega','Rosselló','Provença','Mallorca','València','Aragó','Consell de Cent']
# [col,row,x0,y0,x1,y1]
CONTROLS=[
(3,3,552,553,472,646),
(4,3,722,555,645,473),
(4,4,720,704,793,631),
(3,4,551,702,619,797),
(1,3,252,552,154,951),
(2,2,404,404,155,639),
(2,3,402,553,311,798),
(2,4,400,701,466,955),
(2,5,400,850,617,1113),
(3,1,553,253,158,332),
(3,2,552,404,314,483),
(3,5,551,852,771,959),
(4,1,724,253,336,153),
(4,2,722,404,488,322),
(4,5,720,853,947,787),
(5,2,866,405,641,165),
(5,3,865,555,795,326),
(5,4,866,704,949,483),
(6,3,1008,554,949,175),
(6,4,1008,704,1097,331),
]
def fit(k):
 a=np.array(k,dtype=float)
 c=a[:,2:4];d=a[:,4:]
 b,res,rank,val=np.linalg.lstsq(np.column_stack((c,np.ones(len(c)))),d,rcond=None)
 return b
def show(k):
 b=fit(k);print(b)
 a=np.array(k,dtype=float)
 pred=np.column_stack((a[:,2:4],np.ones(len(k)))) @ b
 delta=(pred-a[:,4:])*768/1260
 for r,d in zip(k,delta):print(COL[r[0]],ROW[r[1]], *np.round(d,1))
 print('RMS',np.sqrt(np.mean(np.sum(delta**2,axis=1))),np.max(np.linalg.norm(delta,axis=1)))
 return b
if __name__=='__main__':show(CONTROLS)

def map_fit():
 import csv
 from PIL import Image
 with Image.open('files/CAT1668.jpg') as m:assert m.size==(7600,5891)
 with Image.open('files/ICGC2025.jpg') as a:assert a.size==(3072,3072)
 pts=np.array(CONTROLS,dtype=float)
 fitmatrix=fit(CONTROLS)
 src=np.column_stack((pts[:,2:4],np.ones(len(pts))))
 dst=pts[:,4:]
 d_all=src @ fitmatrix-dst
 leave=np.array([line @ fit(np.delete(pts,i,0)) for i,line in enumerate(src)]) - dst
 def rms(diff):return float(np.sqrt(np.mean(np.sum(diff**2,axis=1)))*768/1260)
 b=fitmatrix
 b0=b[0]*7600/3200
 b1=b[1]*5891/3200
 b2=(b[2]/1260)-(b[0]*1040+b[1]*1360)/3200
 norm=np.stack((b0,b1,b2))
 mapped=np.column_stack(((pts[:,2]*3200/1260+1040)/7600,(pts[:,3]*3200/1260+1360)/5891,np.ones(len(pts)))) @ norm
 assert np.allclose(mapped,(d_all+dst)/1260)
 bounds=(np.array([[0,0],[0,1],[1,1],[1,0]])-b2)@np.linalg.inv(norm[:2])
 assert np.all(bounds>0) and np.all(bounds<1)
 assert rms(leave)<4
 with open('map-controls.csv','w',encoding='utf-8',newline='') as fo:
  wr=csv.writer(fo);wr.writerow(['junction','CAT1668_x_px','CAT1668_y_px','ICGC2025_x_px','ICGC2025_y_px','ETRS89_UTM31N_E_m','ETRS89_UTM31N_N_m','fit_error_m','held_out_error_m'])
  for i,row in enumerate(pts):
   x,y=dst[i]*3072/1260
   street=COL[int(row[0])]+' × '+ROW[int(row[1])]
   wr.writerow([street]+[round(float(v),2) for v in (row[2]*3200/1260+1040,row[3]*3200/1260+1360,x,y,430987-384+x/4,4583894+384-y/4,np.linalg.norm(d_all[i])*768/1260,np.linalg.norm(leave[i])*768/1260)])
 summary={'control_count':len(pts),'source':'CAT1668','target':'ICGC2025','normalised_coefficients':norm.ravel().tolist(),'fit_rms_m':round(rms(d_all),2),'leave_one_out_rms_m':round(rms(leave),2),'source_bounds':np.round(bounds,4).tolist()}
 Path('private/registration.json').write_text(json.dumps(summary,indent=2))
 return summary
