"""Visitors at the side lights. Subtle independent motion in the shoulders,
neck, eyes and papers. For walking paths use public.guest or company.transit."""
from company import *
from vidre import PEOPLE
from random import Random
def observe(name,x,y,rot,height,key,gaze=.243):
    me,d,base=asset(name)
    data=me.copy();data.name='Observació · '+name
    o=obj('Mirada · '+name,data,PEOPLE)
    o.location=(x,y,.0034);o.rotation_euler.z=rot;o.scale=(height/d[2],)*3
    rest=o.shape_key_add(name='Repòs')
    rng=Random(1436+key)
    stand=name!='person-in-wheelchair'
    a=base/d[2]
    u,v,w=a.T
    # Plus elevation is a backward rotation of the face around the neck.
    pos=soft(w,.792 if stand else .719,.904 if stand else .841)
    spine=soft(w,.371 if stand else .493,.873)
    def bind(title,pts,starts):
        k=o.shape_key_add(name=title,from_mix=False)
        k.data.foreach_set('co',np.float32(pts*d[2]).ravel())
        anim(k,'value',starts,'BEZIER')
    rise=a.copy()
    pivot(rise,.0,.849 if stand else .791,-gaze,pos)
    shift=rng.uniform(-23.,24.)
    bind('Aixecar la mirada',rise,[(821+shift,.13),(861+shift,.19),(892+shift,.341),(912+shift,.943),(933+shift,.835),(957+shift,.517),(1004+shift,.98)])
    turn=a.copy()
    track=rng.choice([-1,1])*rng.uniform(.234,.499)
    if key in (4,5):track=.762 if key==4 else -.534
    rotatez(turn,.0,.018,pos*track)
    timelines={4:[(872,.198),(900,.335),(911,.286),(918,.826),(923,.857),(931,.369),(942,.088),(974,.417)],
       5:[(880,.936),(908,.863),(916,.136),(923,.062),(939,.727),(978,.315)]}
    bind('Girar-se',turn,timelines.get(key,[(875+shift,.082),(902+shift,.192),(919+shift,.71),(945+shift,.939),(976+shift,.648),(1005+shift,.02)]))
    if key in (4,5):
        acknowledge=a.copy()
        pivot(acknowledge,.0,.831,.245,pos)
        t=916 if key==4 else 925
        bind('Assentir',acknowledge,[(905,.07),(t-3,.026),(t,.947),(t+3,.129),(t+5,.662),(t+8,.011)])
    body=a.copy()
    body[:,1]+=.0062*spine;body[:,2]+=.0028*spine
    body[:,0]+=np.sign(u)*.00241*spine*(1.-pos)
    roll=rng.uniform(9.,47.)
    bind('Respiració',body,[(784+roll+29.5*j,.973 if j%2 else .016) for j in range(12)])
    if name in ['elderly-man-character','old-man-with-cane','old-woman-with-cane']:return o
    if stand:
        # Weight transfer across planted feet.
        body=a.copy()
        body[:,0]+=(.022 if key%2 else -.015)*soft(w,.0,.577)
        rotatez(body,.0,.0,rng.uniform(-.104,.096)*spine)
        bind('Descansar',body,[(841+shift,.11),(881+shift,.153),(923+shift,.864),(946+shift,.952),(982+shift,.367),(1012+shift,.223)])
    return o
def gathering():
    from performance import play
    # A seated visitor and companion beside the aisle. The other group
    # leaves a continuous circulation lane leading into the small chapel.
    for k,p in enumerate([
      ('person-in-wheelchair',-4.791,4.158,-2.822,1.291,.182),
      ('man-in-sweater',-5.541,3.928,-2.64,1.797,.361),
      ('old-woman-with-cane',10.162,9.177,2.784,1.541,.292),
      ('young-man-in-leather-jacket',-12.969,6.912,-2.248,1.746,.488),
      ('man-in-bomber-jacket',15.602,11.582,-1.894,1.747,.145)]):
        name,x,y,r,h,angle=p
        observe(name,x,y,r,h,20+k,angle)
    for role,x,y,r,h,a,b in [
        ('guia',8.942,4.411,2.957,1.671,868,945),
        ('escolta',10.079,5.636,-.608,1.792,868,945),
        ('reposa',8.177,5.657,.369,1.594,851,934),

        ('retorn',-11.924,7.24,-2.578,1.669,860,939)]:
        play(PEOPLE,(x,y,.002),r,role,h,844,944,a,b-a)
