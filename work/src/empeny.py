"""Place the period worker using the distance along the track as the gait clock."""
from performance import *
def push(cat,s):
    height=1.781;step=.86686873*height
    actor,sample=play(cat,(46.576,-26.772,.012),pi,'cpush',height,268,353,0,28,False,cap='4c4234',scarf='684336',costume=3)
    # Parametrize each action by actual travelled distance, including both times
    # at a wrap. Only released keyframes are saved with the film.
    stride=float(sample['period'])*height
    frames=np.linspace(265.,356.,365)
    x=np.array([(s(f)-s(265.))/stride+.078 for f in frames])
    keys=[]
    for i,t in enumerate(x):
        if i and int(t)!=int(x[i-1]):
            a=blend(frames[i-1],frames[i],(int(t)-x[i-1])/(t-x[i-1]))
            keys.extend([(a-.007,28.),(a+.007,.0)])
        if i%2==0 and abs(t-round(t))>.004:keys.append((frames[i],(t-int(t))*28))
    for thing in [actor.data.shape_keys,*list(actor.children)]:
        if not thing.animation_data or not thing.animation_data.action:continue
        for cu in channels(thing):
            if cu.data_path not in ('location','rotation_quaternion','eval_time'):continue
            values=np.array([(t,cu.evaluate(sample)) for t,sample in keys],dtype='f')
            cu.keyframe_points.clear();cu.keyframe_points.add(len(values))
            cu.keyframe_points.foreach_set('co',values.ravel())
            for p in cu.keyframe_points:p.interpolation='LINEAR'
            cu.update()
    anim(actor,'location',[(f,(46.576+.0017*sin(1.737*f),s(f)-2.238,.012+.00163*sin(s(f)*T/.672))) for f in range(266,356)])
    return actor

