"""Retime Blender animation, never pixels. Preserve linear and held exposures.
Times in the first column refer to the continuity book. The second column
counts projected frames. Include original subframe shutter and key boundaries.
"""
from common import *
from bisect import bisect
# Panel / orbit / tower / star. A full second with the lantern lit.
PANEL=[(1012,995),(1030,1013),(1038,1021),(1042,1026),(1044,1029),
       (1045,1032),(1046,1035),(1048,1038),(1050,1040),
       (1051,1041),(1063,1049),(1074,1057),(1075,1058),(1085,1068),
       (1086.349,1068.658),(1087,1069.),(1092,1074.76),(1095,1077.323),(1097,1079.40),(1101,1084),(1102,1085.5),
       (1105,1091),(1107,1094),(1109,1097),(1111,1102),(1115,1115),(1116,1116)]
MAP12=[(1162,1145),(1179,1162),(1180,1163),(1183,1166),(1185,1169),
       (1188,1175),(1190,1179),(1192,1183),(1194,1188),(1195,1191),
       (1196,1193),(1198,1197),(1200,1200),(1201,1201),(1218,1218)]
MAP11=[(1132,1115),(1133,1116),(1135,1120),(1138,1126),(1141,1134),(1143,1140),(1144,1144),(1145,1145)]
MAP13=[(1277,1277),(1278,1278),(1280,1280),(1283,1284),(1285,1287),
       (1287,1291),(1289,1296),(1291,1301),(1293,1306),(1295,1309),(1296,1310)]
def mapper(src):
    xs,ys=zip(*src)
    def f(x):
        if x<xs[0]:return x+ys[0]-xs[0]
        if x>=xs[-1]:return x+ys[-1]-xs[-1]
        j=bisect(xs,x)
        return ys[j-1]+(ys[j]-ys[j-1])*(x-xs[j-1])/(xs[j]-xs[j-1])
    return f
def speed(table,first,last,mark=True):
    f=mapper(table)
    r=mapper([(v,u) for u,v in table])
    assert all(a<b and x<y for (a,x),(b,y) in zip(table,table[1:]))
    for m in list(sc.timeline_markers):
        m.frame=round(f(m.frame))
    num=0;fixed=0;mod=0;worst=0
    for action in D.actions:
        if not action.layers:continue
        for c in [c for lay in action.layers for strip in lay.strips for chan in strip.channelbags for c in chan.fcurves]:
            keys=c.keyframe_points
            if not keys:continue
            if len(c.modifiers)>0 or any(a.interpolation=='BEZIER' for a in keys):
                # Cyclic motion, Hermite and constraints must be sampled across
                # the whole cut to retain the original phase.
                times=np.arange(first-.5,last+.8,.25)
                xy=[(t,c.evaluate(r(t))) for t in times]
                for m in list(c.modifiers):c.modifiers.remove(m)
                keys.clear()
                keys.add(len(xy))
                keys.foreach_set('co',np.array(xy,'f').ravel())
                for k in keys:k.interpolation='LINEAR'
                c.update();mod+=1
                continue
            firstkey=keys[0].co.x;lastkey=keys[-1].co.x
            if lastkey<table[0][0] and f(lastkey)==lastkey or firstkey>table[-1][0] and f(firstkey)==firstkey:continue
            if firstkey<=table[-1][0] and lastkey>=table[0][0] and len(keys)>1:
                # Insert useful slope changes, even where only the endpoints of
                # a motion-capture take have keys in the original time domain.
                add=[]
                xs=[k.co.x for k in keys]
                for old,new in table:
                    if old<=firstkey or old>=lastkey or old in xs:continue
                    i=bisect(xs,old)
                    if keys[i-1].interpolation=='CONSTANT' or keys[i-1].co.y==keys[i].co.y:continue
                    add.append((old,c.evaluate(old)))
                for t,v in add:keys.insert(t,v,options={'FAST'}).interpolation='LINEAR'
                if add:c.update()
                fixed+=len(add)
            for key in keys:
                before=key.co.x
                after=f(before)
                if key.interpolation=='CONSTANT' and c.data_path in ('hide_viewport','hide_render') and before==int(before):
                    after=round(after) if table!=PANEL else after-.00009
                if before!=after:
                    key.co.x=after
                    num+=1
            c.update()
    sc.frame_start=first;sc.frame_end=last
    sc.frame_set(first)
    sc['Continuity transfer']=json.dumps(table)
    note('Reclocked keys',num,'insertions',fixed,'resampled curves',mod)
    note('Cameras',[(m.frame,m.name) for m in sc.timeline_markers])

