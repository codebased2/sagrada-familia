from scan_stats import *
import sys
sys.path.insert(0,str(Path('libraries').resolve()))
import laspy
h0=np.asarray([0.,0.,0.])
name='Sagrada_Familia_20220601'
header=laspy.LasHeader(point_format=7,version='1.4')
header.system_identifier='ICGC local study'
header.generating_software='Sagrada Familia local XYZ'
header.global_encoding.value=1
header.scales=np.array([.001,.001,.001])
header.offsets=h0
# The new LAZ is an unreferenced local point sample. Preserve recorded echo indices separately.
header.add_extra_dim(laspy.ExtraBytesParams(name='source_echo',type=np.uint8,description='Recorded ICGC return number'))
out=laspy.LasData(header)
out.x=x;out.y=y;out.z=h
out.red=rgb[:,0];out.green=rgb[:,1];out.blue=rgb[:,2]
out.intensity=I;out.classification=c;out.gps_time=gps;out['source_echo']=R
out.write(root/(name+'.laz'))
t=laspy.read(root/(name+'.laz'))
assert len(t.points)==len(x)
assert np.max(abs(np.asarray(t.x)-x))<.00052 and np.max(abs(np.asarray(t.z)-h))<.00052
# Plain three-column local coordinates and a binary coloured PLY counterpart.
np.savetxt(root/(name+'.xyz'),np.column_stack([x,y,h]),fmt='%.3f')
ply=np.empty(len(x),dtype=[('x','<f4'),('y','<f4'),('z','<f4'),('red','u1'),('green','u1'),('blue','u1')])
ply['x']=x;ply['y']=y;ply['z']=h
for i,n in enumerate(('red','green','blue')):ply[n]=(rgb[:,i]//257).astype('u1')
with open(root/(name+'.ply'),'wb') as f:
 f.write(('ply\nformat binary_little_endian 1.0\ncomment Sagrada Familia 2022-06-01. Source ICGC CC BY 4.0. Cropped, transformed, heights relative to fitted ground at crossing.\nelement vertex %d\nproperty float x\nproperty float y\nproperty float z\nproperty uchar red\nproperty uchar green\nproperty uchar blue\nend_header\n'%len(ply)).encode('ascii'))
 f.write(ply.tobytes())
info={'author':'Institut Cartogràfic i Geològic de Catalunya (ICGC)','work':'Territorial LiDAR, third coverage, v3.1','source_url':'https://www.icgc.cat/en/Geoinformation-and-Maps/Data-and-products/Elevations/Territorial-elevations/Territorial-LiDAR','license':'CC BY 4.0','license_url':'https://creativecommons.org/licenses/by/4.0/','modifications':'Joined the two sheets, clipped a 132 m square around the crossing, rotated into local church axes, and subtracted local reference elevation. PLY RGB values reduced from 16 to 8 bits.','count':len(x),'source_utc_start':ts(gps.min()),'source_utc_end':ts(gps.max()),'origin_lon_lat':origin,'origin_utm_25831':[430986.5217457669,4583889.730048544],'x_azimuth':44,'y_azimuth':314,'z0_m':float(z0),'street_fit_slope_x':float(s[0]),'street_fit_slope_y':float(s[1]),'street_fit_count':int(good.sum()),'street_median_abs_error_m':float(np.median(abs(err))),'class_counts':{int(k):int(n)for k,n in zip(*np.unique(c,return_counts=True))},'files':{'XYZ':'Three columns x y z in local metres, no header.','PLY':'Binary little endian, local x y z and 8-bit RGB.','LAZ':'Local point-format 7 sample with 16-bit RGB, intensity, classification and adjusted GPS time. Source return number in source_echo. Pulse counts and scan angles omitted. No map CRS is set, as the coordinates are local.','NPZ':'Per sheet, x and y are local. Only NPZ z values retain source orthometric elevation.'},'sheets':meta}
(root/'registration.json').write_text(json.dumps(info,indent=2,ensure_ascii=False))
print('verified',len(t.points),t.header.mins,t.header.maxs,info['z0_m'])
