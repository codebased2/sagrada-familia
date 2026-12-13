"""Local speed ramp with a fixed cut at each end. Native Blender keys, no drivers."""
import math,bpy,bisect
T=[(397.,397.),(401.,404.25),(404.,409.6),(410.,419.99),
   (414.,426.03),(418.,431.41),(422.,435.795),(429.,442.34),
   (452.,460.83),(465.,471.49),(485.,488.484),(499.,500.513),(516.,516.),(526.,526.)]
def clock(f):
    if f<=397. or f>=516.:return f
    j=bisect.bisect_right(T,(f,float('inf')))
    p,x=T[j-1];q,y=T[j]
    return x+(y-x)*(f-p)/(q-p)

def speedramp():
    n=0
    for action in list(bpy.data.actions):
        curves=[c for layer in action.layers for strip in layer.strips for bag in strip.channelbags for c in bag.fcurves]
        for cu in curves:
            if not len(cu.keyframe_points):continue
            start=cu.keyframe_points[0].co.x
            last=cu.keyframe_points[-1].co.x
            if last<397 or start>516:continue
            if any(m.type=='CYCLES' for m in cu.modifiers):
                # Bake repeaters in the same time domain as their prop and hat.
                # Re-sampling at the breakpoints keeps every affine interval exact.
                if last<=start or last-start<.35:continue
                fs={i[0] for i in T}
                if cu.data_path=='eval_time':
                    fs.update(i*.5 for i in range(794,1053))
                d=last-start
                reps=range(math.floor((397-start)/d),math.ceil((526-start)/d)+1)
                for k in cu.keyframe_points:
                    fs.update(k.co.x+d*j for j in reps if 397.<k.co.x+d*j<526.)
                if cu.data_path=='eval_time':
                    fs.update(start+d*j+.002 for j in reps if 397.<=start+d*j<526.)
                coords=[(clock(f),cu.evaluate(f)) for f in sorted(fs)]
                if start<397:
                    coords=[(k.co.x,k.co.y) for k in cu.keyframe_points if k.co.x<397.]+coords
                if last>526:
                    coords.extend((k.co.x,k.co.y) for k in cu.keyframe_points if k.co.x>526.)
                for m in list(cu.modifiers):cu.modifiers.remove(m)
                cu.keyframe_points.clear();cu.keyframe_points.add(len(coords))
                for k,co in zip(cu.keyframe_points,coords):k.co=co;k.interpolation='LINEAR'
                cu.update();n+=1
                continue
            visible=cu.data_path in {'hide_render','hide_viewport'}
            after={}
            if not visible and last-start>2.:
                for f,_ in T:
                    if start<f<last and all(abs(k.co.x-f)>.002 for k in cu.keyframe_points):
                        if not any(k.interpolation!='LINEAR' for k in cu.keyframe_points):after[f]=cu.evaluate(f)
            for k in cu.keyframe_points:
                f=k.co.x
                if not 397<f<516.:continue
                if visible:
                    # Keep distinct keys for a one-frame insert. Render time is
                    # integral, hide and reveal of abutting work stages share time.
                    k.co.x=clock(f)
                else:
                    k.handle_left.x=clock(k.handle_left.x)
                    k.handle_right.x=clock(k.handle_right.x)
                    k.co.x=clock(f)
            if after:
                for f,value in after.items():
                    k=cu.keyframe_points.insert(clock(f),value,options={'FAST'})
                    k.interpolation='LINEAR'
            cu.update()
            n+=1
    print('Re-timed',n,'curves in camera five',flush=True)
