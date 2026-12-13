"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "gir": [
    [
      "            walk0=(flight.x+.639,flight.y-.685*s,flight.z+.008)\n            walk1=(flight.x-3.568,flight.y-.69*s,flight.z+.008)\n            person,_=play(cat,walk0,-1.232,'cwalk',1.718,fw+1,fw+26,fw+3,7,True,'49382e',walk=walk1,costume=2)\n            anim(person,'location',[(fw+1,walk0),(fw+3,walk0),(fw+6,(walk0[0]-.473,walk0[1],walk0[2])),(fw+14,(walk1[0]+.661,walk1[1],walk1[2])),(fw+19,walk1),(fw+26,walk1)],'BEZIER')",
      "            from performance import channels\n            person,dancer=play(cat,(0,0,0),0.,'cwalk',1.718,270,stop,0,17,False,'49382e',costume=2)\n            stride=float(dancer['period'])*1.718\n            hold=[];turn=[];timing=[];xt=.0\n            for i in range(2*(stop-267)+1):\n                f=i*.5+267\n                t0=ease((f-fw-3.4)/12.73)\n                step=.343+.017*sin(.536*(f-fw))+2.*t0\n                if i and int(step)>int(xt):\n                    flip=f-.5+.5*(int(step)-xt)/(step-xt)\n                    timing.extend([(flip-.009,17.),(flip+.009,0.)])\n                if abs(step-round(step))>.005:timing.append((f,17*(step%1.)))\n                xt=step\n                yaw=-pi/2+s*(.783*ease((fw+7-f)/5.9)-1.621*ease((f-fw-17)/6.1))+.039*sin(f*.789)\n                x0=flight.x+.549-2.*t0*stride\n                y0=flight.y-s*(.942-.235*t0)\n                hold.append((f,(x0-.779*sin(yaw),y0+.779*cos(yaw),flight.z+.003)))\n                turn.append((f,yaw))\n            for shape in [person.data.shape_keys,*list(person.children)]:\n                if not shape.animation_data or not shape.animation_data.action:continue\n                for cu in channels(shape):\n                    if cu.data_path not in ('location','rotation_quaternion','eval_time'):continue\n                    keys=np.array([(tt,cu.evaluate(frame)) for tt,frame in timing],dtype='f')\n                    cu.keyframe_points.clear();cu.keyframe_points.add(len(keys))\n                    cu.keyframe_points.foreach_set('co',keys.ravel())\n                    for pt in cu.keyframe_points:pt.interpolation='LINEAR'\n                    cu.update()\n            anim(person,'location',hold);anim(person,'rotation_euler',turn,index=2)"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preSQ04")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
