"""Casa de Llum, conform B. Exact musical landmarks / exposure centre map.
Time is zero based at the output. Images in the camera magazines are one based."""
import json,sys
import numpy as np
from scipy.interpolate import PchipInterpolator as Shape
from pathlib import Path
root=Path(__file__).resolve().parents[1]
FPS=24; END=116.
def idx(t):return round(t*24)
takes={}
def shot(key,scene,start,stop,first,last,events=(),shutter=.38):
    a,b=idx(start),idx(stop)
    x,y=zip(*([(a,first)]+[(idx(t),f) for t,f in events]+[(b-1,last)]))
    shape=Shape(x,y)
    vals=shape(np.arange(a,b))
    assert np.all(np.diff(vals)>0)
    dur=np.clip(shape.derivative()(np.arange(a,b))*shutter,.04,.46)
    v=takes.setdefault(key,dict(scene=scene,start=a,points=[]))
    assert v['start']+len(v['points'])==a
    v['points']+=list(zip(vals.round(5).tolist(),dur.round(4).tolist()))
    v['stop']=b
shot('DS11','EstelS',67.63,73.7,1013,1068,[(69.3,1029),(70.17,1040),(72.35,1057)],.32)
shot('DS11','EstelS',73.7,79.78,1071,1115,[(75.7,1084),(76.71,1094),(78.78,1110)],.35)
shot('DH14','14_Gloria',99.66,116,1310,1440,[(104.5,1351),(106.99,1367),(108.4,1377),(110.5,1393),(113.5,1425),(114.8,1436)],.4)
shot('DP01','01_Lloses',0,4.1,1,70,[(1.85,34),(2.79,47),(3.21,52)],.34)
shot('DP02','02_Peo',4.1,7.55,71,116,[(5.43,89),(6.64,105)],.37)
shot('DC02','02_Cindria',7.55,12.3,116.6,185,[(8.5,131),(10.76,164)],.38)
shot('DA03','03_Absis',12.3,18.37,186,269,[(13.71,208),(15.3,233),(16.81,253)],.37)
shot('DR04','RoserR',18.37,24.42,270,396,[(19.44,290),(21.54,341),(23.42,382)],.38)
shot('DT05','RoserR',24.42,33.5,396.71,526,[(24.66,402),(25.88,426),(26.81,443),(28.45,468),(30.2,488),(31.05,498),(32.86,519)],.4)
shot('DG06','06_Obrador',33.5,37.41,527,575,[(34.41,539),(35.68,557)],.42)
shot('DV07','PassioP',37.41,45.96,576,703,[(38.61,593),(40.05,620),(40.81,630),(42.67,657),(44.33,687),(45.41,698)],.37)
shot('DN08','NausT',45.96,55.44,704,843,[(47.58,730),(48.42,744),(49.34,752),(50.47,775),(52.32,805),(53.09,815),(54.77,839)],.36)
shot('DD09','09_Dedicacio',55.44,61.59,844,932,[(56.91,864),(58.44,890),(60.3,917)],.42)
shot('DM10','10_Vitralls',61.59,67.63,956,1010,[(62.83,965),(63.94,973),(64.52,978),(65.91,990),(66.94,1003)],.4)
shot('DL11','11b_Marc',79.78,82.86,1116,1144,[(81.06,1128),(82.14,1139)],.36)
shot('DW12','CotaM',82.86,85.83,1163,1200,[(83.88,1175),(84.57,1183),(85.07,1191)],.35)
shot('DX13','CreuV',85.83,94.91,1219,1313,[(86.92,1226),(87.59,1231),(88.35,1239),(89.03,1248),(89.65,1257),(90.27,1266),(91.32,1281),(91.87,1288),(92.94,1299),(93.88,1306)],.31)
shot('DE13','EstanyR',94.91,99.66,1278,1309,[(96.41,1287),(97.55,1294),(98.51,1301)],.38)
timeline=sorted(takes,key=lambda key:takes[key]['start'])
def clock(frame):
    for key in timeline:
        v=takes[key]
        x=np.array(v['points'])[:,0]
        if x[-1]>=frame:return (v['start']+np.interp(frame,x,np.arange(len(x))))/FPS
    return END
assert sum(len(v['points']) for v in takes.values())==idx(END)
assert all(takes[a]['stop']==takes[b]['start'] for a,b in zip(timeline[:-1],timeline[1:]))
def save():
    for k,v in takes.items():
        data=json.dumps({str(i+1):row for i,row in enumerate(v['points'])})
        p=root/'farm'/(k+'.json')
        if not p.exists() or p.read_text()!=data:p.write_text(data)
        print(k,v['scene'],v['start'],v['stop']-1,len(v['points']),v['points'][0],v['points'][-1])
if __name__=='__main__':save()
