"""Nurseries, irregular field boundaries and local farms. The crowns are built of forked shoots."""
from assembly import *
FOLIAGE=[(71,0.),(90,.57),(108,1.),(128,.1),(159,1.),(185,.0),(210,.15),(220,.76),(250,.831),(269,.08),(301,.19),(339,.98),(364,.42),(385,.04),(409,.05),(438,.84),(465,.4),(477,.61),(497,.16),(529,.88),(575,.68),(599,.27),(644,.94),(673,.48),(711,.16),(736,.4),(754,.95),(802,.12),(835,.41),(985,.0),(1091,.65),(1140,.93),(1170,.32),(1232,.18),(1273,.18),(1412,.035)]
def garden_mat(index,ever=False):
    key='Green • '+('sempre ' if ever else 'estació ')+str(index)
    if key in D.materials:return D.materials[key]
    greens=['29371f','45542a','59663b','818550','5d683e','363e21','69754d','758849']
    rusts=['42291a','744426','896234','bd873e','b67332','643926','916734','bf9448']
    m=mat(key,greens[index],.713)
    bs=m.node_tree.nodes.get('Principled BSDF')
    bs.inputs['Sheen Weight'].default_value=.143
    if not ever:
        g=V(srgb(greens[index])[:3]);r=V(srgb(rusts[index])[:3])
        anim(bs.inputs['Base Color'],'default_value',[(f,(*g.lerp(r,e),1)) for f,e in FOLIAGE])
    return m
@lru_cache(None)
def cluster(kind=0,far=False):
    rng=Random(78054+241*kind+int(far))
    g=Geo(); evergreen=kind%5>=3
    bark='684d37' if kind%2 else '5d543e'
    m=[garden_mat(k,evergreen) for k in range(8)]
    thick=.024 if kind%5!=4 else .0158
    trunk=[(0,0,-.078),(.006,.003,.069),(.003,.006,.188),(.023,.003,.321),(.052,.022,.46)]
    g.pipe(trunk,[thick*1.5,thick*1.1,thick*.907,thick*.763,thick*.51],bark,8)
    if not far:
        for a in circle(6):
            g.rod((.003,.005,.138),(.069*cos(a),.069*sin(a),-.022),.016,bark,7,.009)
    if kind%5==4:
        # Cypress. Slender spiralling habit.
        g.rod((.009,.006,.143),(.01,.001,.965),.023,bark,7,.0041)
        for j in range(51):
            a=j*2.392;z=.171+.813*j/50;r=.121*(1-abs(z-.181)**2.845)*rng.uniform(.63,1.13)
            p=V((.5*r*cos(a),.54*r*sin(a),z))
            g.sphere(p,(r*.58,r*.52,r*.99),m[rng.choice([0,1,5,5])],7,4,.162)
            for ii in range(6 if far else 11):
                u=a+rng.uniform(-.58,.56)
                g.rod((p.x,p.y,z-.031),(r*cos(u),r*sin(u),z+.051),.008,rng.choice([m[0],m[1],m[2]]),4,.0009)
    else:
        for j in range(11):
            a=j*2.395+rng.uniform(-.436,.41)
            z=.311+.119*rng.random()
            p=V((.023,.003,z))
            rad=([.31,.327,.256,.369][kind%5])*(1-(j/12)**2.3)*rng.uniform(.691,1.17)
            v=V((rad*cos(a),rad*sin(a),.487+.323*j/10+rng.uniform(-.095,.11)))
            mid=p.lerp(v,.478)+V((rng.uniform(-.04,.04),rng.uniform(-.05,.05),-.04))
            g.pipe([p,mid,v],[.0163,.0106,.0041],bark,6)
            for k in range(5 if not far else 3):
                a2=a+rng.uniform(-1.72,1.74)
                r2=rng.uniform(.049,.141)
                tip=v+V((r2*cos(a2),r2*sin(a2),rng.uniform(-.017,.131)))
                fork=v.lerp(mid,rng.uniform(.16,.57))
                g.rod(fork,tip,.0064,bark,5,.00185)
                color=m[rng.choice([0,1,2,4,5,6])]
                r=rng.uniform(.095,.173)*(1.15 if far else 1)
                g.sphere(tip,(r*.752,r*.691,r*.753),color,7 if far else 9,5,.27)
                for l in range(18 if far else 70):
                    az=rng.random()*T;el=rng.uniform(-.88,.88)
                    direction=V((cos(az)*sqrt(1-el*el),sin(az)*sqrt(1-el*el),el))
                    v1=direction.orthogonal().normalized()
                    v2=v1.cross(direction)
                    leaf=tip+direction*(r*rng.uniform(.55,1.018))
                    width=rng.uniform(.008,.039) if not far else rng.uniform(.029,.061)
                    u=width*v1;w=width*v2;ax=direction*width
                    k0=g.verts([leaf+u,leaf+w,leaf-u,leaf-w,leaf+ax])
                    mm=m[rng.choice([1,2,3,4,5,6,7])] if l%2 else color
                    g.fc((k0,k0+1,k0+4),mm);g.fc((k0+1,k0+2,k0+4),mm);g.fc((k0+2,k0+3,k0+4),mm)
                    if not far:g.fc((k0+3,k0,k0+4),mm)
    tmp=D.collections.new('Reference • nursery '+str(kind)+' '+str(int(far)))
    return g.make('Crown and bole '+str(kind),tmp)
def grow(cat,x,y,z,h,kind,start,end,far=False,rotation=0,scalex=1.0,scaley=1.0):
    from vegetal import trunk
    src=trunk(kind,x,y,far)
    ob=dupe(src,'Pollard' if kind%5!=4 else 'Ciprer',cat,(x,y,z),rotation,(h*scalex,h*scaley,h),start,end)
    return ob
def fields(cat,era='early'):
    rng=Random(8123)
    for group_id in range(164):
        a=rng.random()*T;dist=rng.uniform(131,832)
        start=1
        end=rng.randrange(274,459) if dist<340 else rng.randrange(334,655)
        x=dist*cos(a);y=dist*sin(a)
        L=rng.randrange(3,12)
        if (x<-140 and abs(y)<35):continue
        for i in range(L):
            xx=x+i*rng.uniform(1.55,4.063);yy=y+rng.uniform(-2.17,2.13)
            if abs(xx)<62 or abs(yy)<57:continue
            grow(cat,xx,yy,level(xx,yy)-.16,rng.uniform(4.61,11.83),rng.choice([1,2,3,4,4,3]),start,end,True,rng.random()*T)
    for s in (-1,1):
        for j in range(9):
            x=rng.uniform(63,110);y=rng.uniform(-79,90)
            if abs(y)<18 and s==1:continue
            xx=x*s
            grow(cat,xx,y,level(xx,y)-.03,rng.uniform(4.17,8.8),rng.randrange(5),1,rng.randrange(222,384),False,rng.random()*T)
    # North limit of the site. Uneven garden walls and the smallholdings on the other side.
    for j in range(4):
        g=Geo()
        w=rng.uniform(21.45,38.4);x=-61+j*31.5
        y=[52.17,53.1,52.689,52.79][j]
        for k in range(9):
            if j==2 and k<2:continue
            x1=x+k*3.477
            g.box((x1+1.747,y,.932),(3.487,.318,1.866),'Ochre')
            g.box((x1+1.73,y,1.886),(3.51,.473,.188),'Terracotta')
            if k%3==0:g.box((x1,y,1.043),(.455,.49,2.113),EARLY)
        g.make('Enclosure along Provença',cat,71,386+j*9)
    from heretat import terrassa,costa
    terrassa(cat)
    costa(cat)
    for j in range(16):
        x=rng.uniform(-53,51);y=rng.uniform(-64,-38)
        grow(cat,x,y,-.016,rng.uniform(2.806,7.99),rng.choice([2,4,4,1,3]),1,268+int(j*.793),False,rng.random()*T)
    # Larger zones beyond the isolated homes. A band of the older city, already on the plain.
    g=Geo()
    for i in range(243):
        x=rng.uniform(-1920,795);y=rng.uniform(-1840,-514)
        if y>-920 and x>137:continue
        z=level(x,y)
        if z<-40:continue
        w=rng.uniform(8.7,22.65);d=rng.uniform(8.7,18.25);ht=rng.uniform(4.286,10.14)
        g.frame((x,y,z),rng.uniform(-.162,.159))
        g.box((0,0,ht*.5-1.4),(w,d,ht+2.8),rng.choice(['9d8973','8b7662','ba9f89','c1ac93','d0b596','927e62']))
        g.box((0,0,ht),(w+.48,d+.19,.467),'99674c')
        g.box((-.241*w,.21*d,ht+1.28),(w*.4,d*.517,2.46),'977d64')
        if rng.random()<.043:g.cyl(.52*w,-.45*d,-.53,ht+18.1,1.87,'Terracotta',10,.836)
    g.make('The old city • distant roofs',cat,1,655)

def renew_trees():
    rng=Random(7225);sizes={}
    for o in list(sc.objects):
        if o.type!='MESH' or not o.data.name.startswith('Scan • '):continue
        name=o.data.name[7:]
        if 'tree' not in name and 'cactus' not in name:continue
        code=4 if ('cypress' in name or 'poplar' in name) else rng.choice([0,1,2,3,3])
        # Swap opaque ornamental crown proxies for branches and blade clusters at full height.
        if name not in sizes:sizes[name]=max(v.co.z for v in o.data.vertices)-min(v.co.z for v in o.data.vertices)
        real=sizes[name]
        z=real*o.scale.z or 5.18
        if o.animation_data and o.animation_data.action:
            for fc in o.animation_data.action.fcurves:
                if fc.data_path=='scale':
                    for key in fc.keyframe_points:key.co.y*=real
                    fc.update()
        if z>46:z=8.31
        from vegetal import trunk
        src=trunk(code,*o.location.xy,hypot(*o.location.xy)>172)
        o.data=src.data
        if 'cactus' in name:z*=1.481
        if 'olive' in name:z*=1.256
        o.scale=(z,z,z)
        o.location.z-=.071

