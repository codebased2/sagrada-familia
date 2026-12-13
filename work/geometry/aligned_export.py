from aligned import *
import sys,pyproj
sys.path.insert(0,str(Path('libraries').resolve()))
import laspy
name='Sagrada_Familia_20220601';regname=name+'_aligned'
out=laspy.read(root/(name+'.laz'))
out.x=X;out.y=Y;out.z=H
out.write(root/(regname+'.laz'))
copy=laspy.read(root/(regname+'.laz'))
assert len(copy.points)==len(X)
assert np.max(abs(np.asarray(copy.x)-X))<.00052 and np.max(abs(np.asarray(copy.z)-H))<.00052
np.savetxt(root/(regname+'.xyz'),np.column_stack([X,Y,H]),fmt='%.3f')
p=(root/(name+'.ply')).read_bytes();sl=p.index(b'end_header\n')+len(b'end_header\n')
ply=np.frombuffer(p[sl:],dtype=[('x','<f4'),('y','<f4'),('z','<f4'),('red','u1'),('green','u1'),('blue','u1')]).copy()
assert len(ply)==len(X)
ply['x']=X;ply['y']=Y;ply['z']=H
(root/(regname+'.ply')).write_bytes(p[:sl].replace(b'fitted ground at crossing',b'inferred church floor')+ply.tobytes())
info=json.load(open(root/'registration.json'))
geod=pyproj.Geod(ellps='WGS84')
lon,lat,_=geod.fwd(*origin,44-np.degrees(np.arctan2(offset[1],offset[0])),np.linalg.norm(offset))
info['aligned']={'description':'Rigid least-squares alignment of ten fruit finials along two opposite nave walls. Z datum inferred from the side-roof level and named bell tower heights. This is a production registration, not a cadastral datum.','unit':'metres','source_origin_lon_lat':origin,'aligned_origin_lon_lat':[lon,lat],'aligned_origin_height_m':float(z0)+3,'x_azimuth':float(azimuth),'y_azimuth':float((azimuth-90)%360),'raw_to_aligned_column_vector_matrix':np.vstack([np.hstack([rot,np.array([[0],[0]]),(-rot@offset).reshape(2,1)]),[0,0,1,-3],[0,0,0,1]]).tolist(),'raw_offset_xyz':[float(offset[0]),float(offset[1]),3.0],'rotation_deg':float(-phi),'measured_marks_aligned':np.round(aligned(marks),4).tolist(),'nominal_marks':ideal.tolist(),'rms_xy_m':np.sqrt(np.mean((aligned(marks)-ideal)**2,axis=0)).tolist(),'mean_half_spacing_m':float(abs(aligned(marks)[:,0]).mean())}
q=info['aligned'];check=np.array(q['raw_to_aligned_column_vector_matrix'])@np.stack([x[:120],y[:120],h[:120],np.ones(120)])
assert np.max(abs(check[0]-X[:120]))<1e-5 and np.max(abs(check[1]-Y[:120]))<1e-5
(root/'registration.json').write_text(json.dumps(info,indent=2,ensure_ascii=False))
print('verified',lon,lat,float(z0)+3,azimuth,'x y rms',q['rms_xy_m'])
