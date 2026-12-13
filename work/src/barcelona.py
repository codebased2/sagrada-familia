"""Landscape and streets. Georeferenced terrain and roofs, interpreted historic infill."""
from common import *
from company import *
from eixos import site_xy,offset,point_xy,grade
_chart=False
P=BASE/'city'
Dtm=np.load(P/'dtm.npy')
urban=json.loads((P/'parts.json').read_text())
ox,oy=urban['origin']; co,si=urban['basis'][0][0],urban['basis'][1][0]
def place(x,y,pitch=512):
    return (.5+(ox-430987+co*x-si*y)/(2*pitch),.5+(oy-4583894+si*x+co*y)/(2*pitch))
def level(x,y):
    r=hypot(x,y+8)
    if r<79 and (not _chart or abs(x)<54 and abs(y)<51):return 0.
    xx=clamp(x*.05+600,0.,1199.9);yy=clamp(y*.05+600,0.,1199.9);i=int(xx);j=int(yy);f=xx-i
    v=blend(blend(Dtm[j,i],Dtm[j,i+1],f),blend(Dtm[j+1,i],Dtm[j+1,i+1],f),yy-j)
    if _chart:return grade(x,y,float(v),r)
    return float(v)*ease((r-79)/355)
def land(cat='01 • Barcelona/01   Serralada Litoral',era='all',charted=False):
    global _chart
    _chart=charted
    note('Building the terrain')
    maps={}
    for k in [512,2400,12000]:
        maps[k]=image_mat('ICGC • Barcelona '+str(2*k)+' m',P/f'color_2025_{k}.jpg',.88,sat=.86,value=.88)
    if era in ('early','late'):
        from glories import industrial,ground
        maps[2300]=industrial()
    def relief(name,inside,outside,step,m,start=1,end=1441,zoffset=0):
        g=Geo()
        if charted and inside==61:inside=48.6;step=min(step,4.78)
        div=round((outside-inside)/step)
        n=max(12,round(outside*2/step))
        # Concentric squares turn an orthophoto into topography without closing off the excavation.
        idx=None;empty=False
        for j in range(div+1):
            r=blend(inside,outside,j/div)
            xy=[(a,b-(8*ease((r-120)/189.) if charted and inside<68 else 8)) for k in range(4) for i in range(n) for a,b in [((blend(-r,r,i/n),-r),(r,blend(-r,r,i/n)),(blend(r,-r,i/n),r),(-r,blend(r,-r,i/n)))[k]]]
            idx2=g.verts([(x,y,level(x,y)+zoffset-(.289*ease((r-135.)/346.) if charted and r<655 else 0.)-(.209*ease((91.-r)/19.) if charted and inside<68 else 0.)) for x,y in xy])
            if idx is not None:
                for i in range(4*n):
                    jj=(i+1)%(4*n);f=(idx+i,idx2+i,idx2+jj,idx+jj)
                    pt=g.v[idx2+i];p=hypot(pt[0],pt[1])
                    mm=m
                    if m=='Survey':
                        mm=512 if r<344 else (2400 if r<1640 else 12000)
                        if pt[2]<-44.35 or min(place(*pt[:2],mm))<.0002 or max(place(*pt[:2],mm))>.9998:mm='Sea' if pt[1]<-2600 else 'Field'
                    if era in ('early','late') and m=='Survey' and inside in (540,336) and pt[0]>189 and pt[1]<-168 and min(ground(*pt[:2]))>.02 and max(ground(*pt[:2]))<.98:
                        g.fc(f,maps[2300],True,[ground(*g.v[z][:2]) for z in f])
                    elif isinstance(mm,int):g.fc(f,maps[mm],True,[place(*g.v[z][:2],mm) for z in f])
                    else:g.fc(f,mm,True)
            idx=idx2
        return g.make(name,cat,start,end)
    water=mat('Sea','285161',.27,.12)
    nt=water.node_tree;bs=nt.nodes.get('Principled BSDF')
    v=nd(nt,'ShaderNodeTexCoord',-950,0).outputs['Object']
    h=noise(nt,v,.33,-737,-172,6,.57)
    bump=nd(nt,'ShaderNodeBump',-366,-135);bump.inputs['Distance'].default_value=.038
    edge(nt,h,bump.inputs['Height']);edge(nt,bump.outputs['Normal'],bs.inputs['Normal'])
    g=Geo();g.box((0,-11000,-46.75),(40000,20000,1.2),'Sea');g.make('Mediterrani',cat)
    # Coherent heights outside the urban footprint, with actual Collserola relief.
    relief('Collserola • horizon',1700,11600,85,'Survey',zoffset=-1.7)
    if era!='late':
        relief('Sant Martí de Provençals',61,1705,20,'Field',1,397,-.075)
        historic=P/'blanc_i_negre_1945-1946_800.jpg'
        m=image_mat('Urbanització • 1945–46',historic,.86,sat=.01,value=.84)
        nt=m.node_tree;bs=nt.nodes.get('Principled BSDF')
        orig=bs.inputs['Base Color'].links[0].from_socket
        cc=mix(nt,orig,(.65,.505,.351,1.),'MULTIPLY',.86,-1,400);edge(nt,cc,bs.inputs['Base Color'])
        maps[800]=m
        relief('Eixample • interwar',61,542,8,800,397,704,-.036)
        relief('Ciutat • outer districts',540,1705,24,'Survey',397,704,-.13)
    if era!='early':
        relief('Barcelona • urban streets',61,337,4,'Survey',704,1441,-.011)
        relief('Barcelona • beyond the grid',336,1705,18,'Survey',704,1441,-.08)
    if era!='late':farms()
    if era in ('early','late'):
        from glories import textile
        textile(era)
def farms():
    rng=random.Random(1858);cat='01 • Barcelona/02   Horta'
    mts=[]
    for i,c in enumerate(('877239','817248','a09157','9d8458','776c50','6d7132','9c7546','708048','987547','c6a76b','8d795c','605a3b')):
        mts.append(pbr('Plough %02d'%i,c,'aerial_grass_rock' if i%3 else 'dirt_aerial_03',rng.uniform(12,26),.44,.083,.91,.85))
    g=Geo()
    for ix in range(-17,18):
        for iy in range(-14,17):
            x=ix*66;y=iy*66-8
            if abs(ix)<2 and abs(iy)<2:continue
            if rng.random()>.94:continue
            col=rng.choice(mts)
            a=rng.choice([0,0,0,.09,-.15]);lx=32;ly=31.4
            div=4 if hypot(x,y)<500 else 2
            grid=[]
            for i in range(div+1):
                row=[]
                for j in range(div+1):
                    xx=x+blend(-lx,lx,i/div);yy=y+blend(-ly,ly,j/div)
                    xx+=.073*yy+3.49*cos(yy*.023+xx*.011)+rng.uniform(-.872,.913)
                    yy+=2.77*sin(xx*.0171)+rng.uniform(-.86,.639)
                    row.append((xx,yy,level(xx,yy)+.052))
                grid.append(row)
            for i in range(div):
                for j in range(div):g.panel((grid[i][j],grid[i+1][j],grid[i+1][j+1],grid[i][j+1]),col,smooth=True)
            if 342<hypot(x,y)<671 and rng.random()<.13:
                r=rng.uniform(.537,1.42)
                for j in range(16):
                    xx=x+j*r-28;yy=y-29
                    g.rod((xx,yy,level(xx,yy)+.08),(xx,yy+56,level(xx,yy+56)+.08),.122,col,5)
    g.make('Plots and low horticulture',cat,1,397)
    for s in (-1,1):
        g=Geo()
        for yy in range(-6,7):
            x=s*79;y=-8+yy*11.734+rng.uniform(-2,2)
            if yy%4==0:
                for xx in range(19):
                    tx=x+s*xx*1.18
                    g.rod((tx,y-4,level(tx,y-4)+.034),(tx,y+4,level(tx,y+4)+.034),.18,'Loam',5)
                    for i in range(11):
                        ty=y-4+i*.72
                        g.sphere((tx,ty,level(tx,ty)+.25),(.45,.39,.28),rng.choice(['4c5d33','6d7136','596829']),6,4,.25)
            else:
                xx=x+10*s;z=level(xx,y)
                g.box((xx,y,z-.028),(21.414,9.743,.141),rng.choice(mts),rng.uniform(-.18,.13))
        g.make('Market gardens',cat,1,295 if s>0 else 397)
    # Period factories with tall brick chimneys beyond the block.
    for i in range(25):
        a=rng.uniform(-2.96,2.4);r=rng.uniform(410,1350);x=r*cos(a);y=r*sin(a);z=level(x,y)
        g=Geo();h=rng.uniform(24,49)
        g.cyl(x,y,z-2,z+h,2.46,'Terracotta',16,1.08)
        for u in (.12,.88,.91,.98):g.cyl(x,y,z+u*h,z+u*h+.53,2.8-u*1.36,DARK,16)
        for j in range(3):
            xx=x-7-10*j;g.box((xx,y,z+2.5),(10,28,10),'Ochre')
            for m in (-1,1):g.beam((xx,y,z+10.45),(xx+m*5.2,y,z+7.4),28.4,.43,'Terracotta')
            for k in range(6):g.lancet(xx-4+k*1.6,y-14.02,z+2,.9,4.6,'Recess',DARK)
        g.make('Vapor %02d'%i,cat,rng.choice([1,1,1,265,310]),rng.choice([576,620,665,690,715]))
STARTS=[(1882,1),(1883,71),(1889,182),(1893,269),(1910,396),(1915,423),(1917,441),(1925,477),(1928,503),(1930,514),(1934,526),(1936,527),(1954,576),(1977,703),(1978,704),(1986,728),(1998,781),(1999,783),(2001,785),(2004,814),(2010,844),(2016,1013),(2021,1087),(2023,1157),(2024,1173),(2025,1204),(2026,1256)]
def fr(year):
    return int(prop(year,STARTS))
def fabric(era='all',limit=2220,detail=True,modernise=False):
    if modernise:
        from teixit import finish_block,old_blocks,weather
        from teulades import blinds
        from bastir import schedule,Neighbours
        around=Neighbours(era)
        from terrats import inset,cover,terrazzo,facade as inhabited
    from heretat import limit_height
    from font import facade as workshop
    note('Urban fabric',era,limit)
    cat='01 • Barcelona/03   Eixample'
    colors=['d8b48b','ead9c6','d3a17d','cfb290','c69376','efd9bb','baa384','ddc2ad','d4c6b2','ddd4bd','d1a785','cdb18e','c19d84','e3ccb5','d1a084','c09b83','9f745c','b3a89a']
    facs=[mat('Limewash '+str(i+1).zfill(2),c,.735) for i,c in enumerate(colors)]
    balco=[mat('Shutter '+str(i+1),c,.58,.14) for i,c in enumerate(['423b36','272727','3b4c46','35463c','423632','243442','324046','494641'])]
    roofs=[mat('Roof '+str(i+1),c,.71) for i,c in enumerate(['9c6046','c48c68','c99775','ae6a53','c48262','c39175','b07150','904835','c79a7e'])]
    maps={k:image_mat('ICGC • Barcelona '+str(2*k)+' m',P/f'color_2025_{k}.jpg',.88,sat=.86,value=.88) for k in [512,2400,12000]}
    plaster=image_mat('Balconies • local elevation',BASE/'photography/raw/61900330.jpg',.74,sat=.84,value=.81)
    facades=[(70,190,565,678,4),(199,344,560,679,4),(355,496,571,679,4),(509,665,560,679,4),(675,832,563,680,4),(844,1018,572,680,4),(418,532,325,438,4),(562,741,363,407,8)]
    bs=defaultdict(Geo);npart=0
    for idx,year,n,xy in urban['parts']:
        x=sum(t[0] for t in xy)/len(xy);y=sum(t[1] for t in xy)/len(xy)
        if idx=="2440201DF3824A" and n>12 and "today" in args and "vista" in args:continue
        r=hypot(x,y);rng=random.Random(idx)
        if r>limit or (abs(x)<63 and abs(y+8)<64) or (year>1977 and era=='early'):continue
        if year>(1933 if modernise else 1930) and era=='historic':continue
        if r<749 and year<1894 and n>=4:year=max(1898+rng.randrange(11),year)
        if r<160 and abs(y+8)<65 and abs(x)>62 and year<1921:year=1921
        if idx=='1139306DF3813G':year=1897
        a=fr(year);a=1 if a==1 or era=='late' and a<705 else int(a//(4 if r<300 else 13))*(4 if r<300 else 13)
        a=max(1,a)
        if era in ['early','historic'] and a>526 and era=='historic':continue
        n=limit_height(era,idx,year,n,r,x,y)
        ar=a
        shutter_rng=random.Random(str(idx)+' Persianes')
        if modernise:_,a=schedule(era,idx,r,a)
        detailed=modernise and ((era=='early' and idx=='1140701DF3814A') or (era=='late' and idx=='1041225DF3814A'))
        g=Geo() if detailed else bs[a];ele=level(x,y);h=n*(3.19 if year>1958 else 3.49)+.94+rng.uniform(-.4,.7)
        if idx=='1139306DF3813G' and n==2:h=7.668
        z=ele+h;lo=ele-(2.2 if r<600 else 5.4)
        wall=rng.choice(facs);wind=rng.choice(balco);roof=rng.choice(roofs)
        if modernise and r<311:around.scaffold(idx,r,xy,x,y,ele,h,n,ar,wall)
        mid=512 if r<440 else (2400 if r<2050 else 12000)
        if modernise and r<651:roof=terrazzo(random.Random(str(idx)+str(year)).randrange(16))
        top=[(a1,b,z) for a1,b in xy]
        if year>=1978 or 'today' in args:
            g.panel(top,maps[mid],[place(a1,b,mid) for a1,b in xy])
        else:g.panel(top,roof)
        for v1,v2 in zip(xy,xy[1:]+xy[:1]):
            x1,y1=v1;x2,y2=v2;dx=x2-x1;dy=y2-y1;length=hypot(dx,dy)
            if length<.03:continue
            if detail and r<326 and workshop(g,idx,year,x,y,ele,x1,y1,x2,y2,h,n,r,wall):continue
            g.panel([(x1,y1,lo),(x2,y2,lo),(x2,y2,z),(x1,y1,z)],wall)
            if length<1.9 or r>(1521 if era=='historic' else 1360) or not detail:continue
            # Outward-facing elevation in the parcel coordinate frame.
            ux=dx/length;uy=dy/length
            if r>466 and (-x*uy+y*ux)<-.27*r:continue
            close=r<235
            if close or r<451 and length>7:
                g.beam((x1,y1,z+.19),(x2,y2,z+.19),.25,.52,wall)
                if close:g.beam((x1,y1,z-.08),(x2,y2,z-.08),.69,.17,'Cream')
            if modernise and r<272 and length>6.111 and n>=2 and -x*uy+y*ux>-.186*r:
                g.frame((x1,y1,ele),atan2(dy,dx))
                inhabited(g,random.Random(str(idx)+' balkó '+str(x1)),length,n,h,r,year);g.frame()
            if r>760 and length<4:continue
            if (6.2<length and n>1 and year>=1870 and (rng.random()<.95 or r>310)) or (era=='historic' and length>4.32 and 211<r):
                # The window pitch and ledges of a real Eixample elevation, keyed to actual storeys.
                uvbox=facades[rng.randrange(6 if year<1950 else 8)]
                x0,xm,y0,ym,nwindows=uvbox; rows=3 if y0>500 else (3 if y0<355 else 2)
                wcount=max(1,round(length/14.5))
                g.frame((x1,y1,0),atan2(dy,dx))
                for j in range(0,n,rows):
                    z0=ele+h*j/n; z1=ele+h*min(n,j+rows)/n
                    vtop=(1-y0/683); vbot=vtop-(ym-y0)/683*(min(rows,n-j)/rows)
                    for b in range(wcount):
                        u0=x0/1030;u1=xm/1030;px=length/wcount
                        if rng.random()>.5:u0,u1=u1,u0
                        g.panel([(px*b,-.034,z0),(px*(b+1),-.034,z0),(px*(b+1),-.034,z1),(px*b,-.034,z1)],plaster,[(u0,vbot),(u1,vbot),(u1,vtop),(u0,vtop)])
                        if close:
                            for l in range(min(rows,n-j)):
                                if l+j==0:continue
                                zh=z0+l*h/n+.32
                                for k in [0,1] if uvbox[2]>500 else [0]:
                                    ww=px*.4;ox1=px*(b+.25+k*.5)
                                    g.box((ox1,-.423,zh),(ww,.822,.156),'cdc0ab')
                                    g.box((ox1,-.817,zh+.91),(ww,.054,.061),'313539')
                                    for ii in range(6):g.box((ox1-ww*.49+ii*ww*.196,-.817,zh+.46),(.021,.038,.901),'2f3434')
                                    if rng.random()<.19:
                                        g.box((ox1,-.63,zh+.221),(.78,.219,.29),'a75446')
                                        g.sphere((ox1,-.63,zh+.4),(.52,.36,.31),'Leaf',6,3,.27)
                    if r<366:g.box((length*.5,-.139,z1-.092),(length+.084,.285,.167),wall)
                if close or r<440:
                    g.box((length*.5,0,z+.41),(length,.27,.82),wall)
                    if year<1952:
                        for k in range(wcount+1):
                            g.box((length*k/wcount,0,z+.715),(.45,.44,1.27),wall)
                            g.sphere((length*k/wcount,0,z+1.39),.245,'Cream',8,4)
                g.frame()
                continue
            if r>670 and rng.random()<.64:continue
            wins=max(1,round(length/(2.96 if year<1960 else 3.37)))
            pitch=length/wins;step=(h-.81)/n
            if not close and n<2:continue
            if length<4 and not close:continue
            g.frame((x1,y1,0),atan2(dy,dx))
            wide=rng.uniform(.415,.54)
            for j in range(n):
                zb=ele+step*j+.59
                ww=min(pitch*wide,1.64);hh=step*.651
                if r>610:
                    g.panel([(.21,-.041,zb),(length-.21,-.041,zb),(length-.21,-.041,zb+hh*.76),(.21,-.041,zb+hh*.76)],wind)
                    continue
                for k in range(wins):
                    wx=pitch*(k+.5)
                    if rng.random()<.08:continue
                    color=rng.choice(balco) if rng.random()<.23 else wind
                    g.panel([(wx-ww/2,-.037,zb),(wx+ww/2,-.037,zb),(wx+ww/2,-.037,zb+hh),(wx-ww/2,-.037,zb+hh)],color)
                    if modernise and 235<=r<488 and -x*uy+y*ux>-.174*r and shutter_rng.random()<.64:
                        blinds(g,wx,zb,zb+hh,ww,shutter_rng,r<345)
                    if close:
                        g.box((wx,-.053,zb+hh+.08),(ww+.23,.22,.145),'Cream')
                        if j>0 and rng.random()<.64:
                            g.box((wx,-.33,zb-.06),(ww+.63,.74,.17),'Cream')
                            g.box((wx,-.671,zb+.89),(ww+.53,.061,.074),'Slate')
                            g.box((wx,-.671,zb+.13),(ww+.53,.05,.055),'Slate')
                            for ii in range(9):
                                xx=wx+(ii-4)*((ww+.53)/8)
                                g.box((xx,-.671,zb+.48),(.029,.031,.876),'Slate')
                        if year<1985 and rng.random()<.25:
                            g.box((wx+.12,-.096,zb+hh*.81),(ww*.77,.094,hh*.397),rng.choice([wall,'9a947c','55695a','d2a383']))
                        if year>=1970 and rng.random()<.063:
                            g.box((wx,-.24,zb+.21),(.82,.55,.5),'d8d8cf')
            g.frame()
        active=modernise and inset(g,'B'+str(idx),z,n,r,year,xy)
        if not active and not modernise and r<395 and n>=2:
            # small service housings, rooftop antennas, parapets and staggered drying terraces
            if len(xy)>=4:
                c=min(1.0,math.sqrt(abs(sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(xy,xy[1:]+xy[:1]))*.5))/12)
                if c>.36 and rng.random()<.51:
                    g.box((x,y,z+c*1.29),(c*3.25,c*3.77,c*2.62),wall)
                    g.box((x,y,z+c*2.64),(c*3.48,c*4.04,c*.17),roof)
                    g.cyl(x+c,y,z+c*2.65,z+c*3.9,.16*c,'Terracotta',6)
                    if year>1955 and r<275:
                        g.cyl(x,y,z+c*2,z+5.4,.026,'Steel',5)
                        for k in [0,.3]:g.rod((x-.68,y,z+5+k),(x+.68,y,z+5+k),.024,'Steel',5)
            if r<235 and year<1910:
                g.box((x,y,z+.285),(.74,.55,.63),'Terracotta')
        if modernise and not active:finish_block(g,idx,xy,x,y,z,n,r,year)
        npart+=1
        if detailed:
            from bastir import glazing
            glazing(cat,g,ele,h,n,r,idx,era,ar)
            continue
        if len(g.f)>82000:
            g.make('Block fabric • %04d'%year,cat,a)
            bs[a]=Geo()
    for a,g in bs.items():g.make('Parcel fabric • f%04d'%a,cat,a)
    note(npart,'registered building parts')
    if era!='late' and not modernise:infill(cat)
    if era!='late' and modernise:
        from environs import scattered
        scattered(cat,level,fr)
    if modernise:around.finish(cat);old_blocks(era);weather()
def infill(cat):
    # Former occupation in front of the Nativity. Its volume is inferred from aerial evidence.
    rng=random.Random(1945)
    for side in [-1,1]:
        if side<0:continue
        for s in range(-4,5):
            for row in range(2):
                g=Geo()
                x=92+row*61;y=-7+s*10;z=level(x,y)
                young=1898+4*abs(s)+rng.randrange(9)
                h=rng.uniform(4.,10.) if s%4 else rng.uniform(9,13.5)
                w=rng.uniform(14,20)
                g.box((x,y,z+h*.5-1),(w,9.85,h+2),'Ochre')
                g.box((x,y,z+h-.03),(w+.28,10.17,.23),'Terracotta')
                for j in range(round(h/3.6)):
                    for k in range(3):
                        g.box((x-w*.5,y-3+k*3,z+j*3.45+1.4),(.2,1.35,2.16),'3b3434')
                        g.box((x-w*.5-.18,y-3+k*3,z+j*3.45+2.52),(.43,1.84,.125),'Cream')
                g.make('Carrer de la Marina • former fabric',cat,fr(young),fr(1979+rng.uniform(-3,2)))
    from environs import scattered
    scattered(cat,level,fr)

def leafmat(name,green,brown,keys):
    m=mat(name,green,.684)
    node=m.node_tree.nodes['Principled BSDF']
    anim(node.inputs['Base Color'],'default_value',[(f,srgb(c if isinstance(c,str) else (brown if c else green))) for f,c in keys])
    return m
def avenues(era='all',dense=True,charted=False):
    cat='01 • Barcelona/04   Plàtans i places'
    note('Parks, traffic and crops')
    rng=random.Random(2169)
    kinds=['large-green-oak-tree','horse-chestnut-tree','sweet-chestnut-tree','olive-tree','old-oak-tree']
    spring=[(1,0),(93,1),(124,0),(162,1),(189,0),(256,1),(302,0),(354,1),(394,0),(442,1),(476,0),(498,1),(521,0),(564,1),(586,0),(621,1),(658,0),(676,1),(714,0),(787,1),(832,0),(1016,0),(1090,1),(1145,0),(1227,1),(1287,0),(1440,0)]
    for i,n in enumerate(kinds[:3]+['tall-poplar-tree']):
        if not exists(n):continue
        me,_,_=asset(n);m=me.materials[0];nt=m.node_tree;bs=nt.nodes.get('Principled BSDF')
        sat=next(k for k in nt.nodes if k.type=='HUE_SAT')
        sat.inputs['Value'].default_value=.62
        h=mix(nt,sat.outputs[0],(1.,1.,1.,1.),'MULTIPLY',.76,-30,380)
        c=h.node.inputs[2]
        anim(c,'default_value',[(f,srgb(['e9b536','c88437','985e25','d29047'][i] if state else ['dff498','d5ebb2','c2d488','bfde97'][i])) for f,state in spring])
        edge(nt,h,bs.inputs['Base Color'])
    for i in range(340 if dense else 124):
        x=rng.uniform(-743,717);y=rng.uniform(-700,833)
        if abs(x)<79 and abs(y+8)<80:continue
        name=rng.choice(['olive-tree']*4+['italian-cypress-tree','tall-poplar-tree','old-oak-tree'])
        h=rng.uniform(2.9,8.6);sz=rng.uniform(.78,1.12)
        end=rng.choice([199,287,345,394,428,513])
        if era!='late':put(name,cat,(x,y,level(x,y)-.21),rng.random()*T,h,1,end)
    if era!='late':
        for j in range(42):
            a=rng.uniform(-pi,pi);r=rng.uniform(74,156);x=r*cos(a);y=r*sin(a)-8
            put(rng.choice(['olive-tree','tall-poplar-tree','olive-tree']),cat,(x,y,level(x,y)-.149),rng.random()*T,rng.uniform(2.35,5.65),1,rng.randrange(220,378))
        for x,y in [(19,-52),(-26,-51),(49,-35),(-51,30),(-29,-21)]:
            for j in range(4):put('olive-tree',cat,(x+rng.uniform(-1.6,1.6),y+rng.uniform(-.7,.7),-.08),rng.uniform(0,T),rng.uniform(1.4,2.1),1,258)
    if charted:
        transport(era,True)
        return
    # The two parks replace sites with different histories. Only the north-eastern park has a pond.
    for side in [-1,1]:
        if era=='historic' and side>0:continue
        start=fr(1928 if side<0 else 1982)
        x0=133*side
        g=Geo()
        for i in range(-5,6):
            for j in range(-5,6):
                if abs(i)+abs(j)>8:continue
                u=x0+9.17*i;v=-8+9.17*j
                g.panel([(x,y,level(x,y)+.11) for x,y in [(u-4.59,v-4.59),(u+4.59,v-4.59),(u+4.59,v+4.59),(u-4.59,v+4.59)]],rng.choice(['556342','5e6749','696e47','6f7049']))
        for n in range(119):
            angle=rng.random()*T;r=rng.uniform(15 if side>0 else 9,48)
            x=x0+r*cos(angle);y=-8+1.12*r*sin(angle)
            if side>0 and hypot((x-112)*.78,y+12)<22:continue
            if abs(x-x0)>50 or abs(y+8)>51:continue
            name=rng.choice(kinds+['fan-palm-tree','italian-cypress-tree','date-palm-tree','tall-poplar-tree'])
            tree=put(name,cat,(x,y,level(x,y)-.09),rng.random()*T,rng.uniform(5,14),start+rng.randint(0,6))
            base=V(tree.scale);anim(tree,'scale',[(start-1,base*.47),(start+32,base*.85),(start+99,base)])
        if side>0:
            water=mat('Pond • Gaudí','496450',.125,.16);bs=water.node_tree.nodes.get('Principled BSDF')
            t=water.node_tree;v=nd(t,'ShaderNodeTexCoord',-795,32).outputs['Object']
            n=noise(t,v,2.55,-524,-148,6,.58);b=nd(t,'ShaderNodeBump',-233,-122)
            b.inputs['Strength'].default_value=.26;b.inputs['Distance'].default_value=.038
            edge(t,n,b.inputs['Height']);edge(t,b.outputs['Normal'],bs.inputs['Normal'])
            p=[(112+(23.8-5*sin(2*a)+1.3*cos(5*a))*cos(a),-12+18.5*sin(a),.21) for a in circle(94)]
            g.panel(p,water);g.pipe(p,.32,'Quarry floor',7,True)
        for angle in (.8,2.35):
            p=[(x0+cos(angle)*k,-8+sin(angle)*k,0) for k in range(-57,58,6)]
            for (x,y,z),(xx,yy,zz) in zip(p,p[1:]):
                if side>0 and (x<138):continue
                g.beam((x,y,level(x,y)+.142),(xx,yy,level(xx,yy)+.142),3.36,.055,'Quarry floor')
        g.make(('Plaça de Gaudí' if side>0 else 'Plaça de la Sagrada Família'),cat,start)
    roads=Geo();old=Geo()
    for k in range(-3,4):
        for d in (0,1):
            if k==0 and d==1:pass
            for side in (-1,1):
                # Public roads around the Cerdà blocks and plane trees at the kerb.
                if side==-1 and k!=-3:continue
                off=k*133.1+side*66.55
                def site(q,val,z=0):
                    x,y=(q,val-8) if d==1 else (val,q-8)
                    return (x,y,level(x,y)+z)
                if abs(off)<100:
                    for yy in range(-242,242,8):
                        v=site(yy,off,.046);w=site(yy+8,off,.046)
                        roads.beam(v,w,12.6,.071,'Street')
                        old.beam(site(yy,off,.038),site(yy+8,off,.038),10.2,.08,'Quarry floor')
                        for dx in (-7.99,7.99):roads.beam(site(yy,off+dx,.114),site(yy+8,off+dx,.114),3.38,.21,'Paving')
                        roads.beam(site(yy,off,.086),site(yy+3.4,off,.086),.118,.015,'c8beac')
                        if abs(abs((yy+66.55)%133.1-66.55)-52)<4:
                            for j in range(-6,7):roads.beam(site(yy,off+j*.94,.093),site(yy+3.4,off+j*.94,.093),.46,.015,'e1ddd0')
                for j in range(-32,33,1 if dense else 2):
                    h=j*11.82+rng.uniform(-1.44,1.44)
                    if abs((h+66.5)%133-66.5)>49:continue
                    if abs(off)>300 and rng.random()<.42:continue
                    for dx in [-7.7,7.7]:
                        if rng.random()<.19:continue
                        if abs(off)<90 and abs(h)<40 and abs(off+dx)<65 and rng.random()<.72:continue
                        x,y,z=site(h,off+dx)
                        na=rng.choice(kinds[:3]+['tall-poplar-tree'])
                        f=fr(rng.randint(1907,1946) if era=='historic' else rng.randint(1915,1986))
                        if era=='historic' and f>526:continue
                        tree=put(na,cat,(x,y,z-.18),rng.random()*T,rng.uniform(7.6,12.4),f)
                        if abs(x)<200 and abs(y)<200:
                            size=V(tree.scale);anim(tree,'scale',[(f-1,size*.36),(f+35,size*.72),(f+119,size)])
                if abs(off)>130:continue
                for q in range(-234,239,20):
                    x,y,z=site(q,off+6.68)
                    roads.cyl(x,y,z+.09,z+6.9,.105,'Slate',7,.061)
                    a,b,c=site(q,off+5.16,7.27)
                    roads.rod((x,y,z+6.87),(a,b,c),.049,'Steel',6)
                    roads.sphere((a,b,c),(.39,.29,.11),'Cream',8,3)
    roads.make('Marina, Sardenya, Mallorca, Provença',cat,581)
    old.make('Compact road surfaces',cat,317,581)
    transport(era)
def transport(era,charted=False):
    rng=random.Random(1298);cat='01 • Barcelona/05   Traffic'
    decades=[(388,477,['1920s-vintage-touring-car']),(477,514,['1920s-vintage-touring-car']),(514,575,['1930s-black-sedan','1920s-vintage-touring-car']),(576,643,['blue-vintage-panel-van','1950s-classic-sedan','beige-vintage-pickup-truck']),(643,710,['classic-mini-city-car','blue-vintage-panel-van','1970s-compact-hatchback']),(710,770,['1970s-compact-hatchback','classic-mini-city-car']),(770,844,['1990s-compact-hatchback','1990s-family-sedan','compact-cargo-van']),(1013,1141,['red-hot-hatchback','blue-electric-hatchback','gray-station-wagon','compact-cargo-van']),(1141,1441,['blue-electric-hatchback','gray-station-wagon','compact-cargo-van','red-hot-hatchback'])]
    for a,b,names in decades:
        if era=='historic' and a>525 or era=='early' and a>703:continue
        if era=='late' and b<704:continue
        for k in range(4):
            # Pedestrianized section of Marina is not a through road in recent years.
            if k==1 and a>=1013:continue
            for lane in range(1 if a<570 else 2):
                sign=1 if (k+lane)%2==0 else -1
                if charted and a>=576:sign=(1 if k<2 else -1)*(-1 if lane else 1)
                shift=(offset(k) if charted else (-66.55 if k%2==0 else 66.55))+(-3.1 if lane else 2)
                if charted and k==2 and a<576:shift=offset(k)+(-3.71 if lane else 3.51)
                if charted and a>=576:shift=offset(k)+(-1.957 if lane else 1.951)
                def pos(v):
                    x,y=point_xy(k,v,shift) if charted else ((shift,v-8) if k<2 else (v,shift-8))
                    return x,y,level(x,y)+.09
                vehicles=max(1,round((b-a)/(34 if a<540 else 29)))
                if charted and a>=576:vehicles=5 if a<643 else 8 if a<770 else 10
                for i in range(vehicles):
                    f=a+rng.randint(0,10)+int(i*(b-a)/vehicles)
                    if f>b-10:continue
                    start=-211*sign;end=211*sign
                    a1=min(f+rng.randint(47,89),b+24)
                    if charted and a>=576:
                        # A consistent headway keeps following vehicles apart. Each
                        # road has two signals with complementary green phases.
                        f=a+int((i+.5)*(b-a)/vehicles)-25+((5*k+8*lane)%11-5)
                        a1=f+65
                    car=travel(cat,rng.choice(names),pos(start),pos(end),f,a1,rng.uniform(3.45,4.75))
                    if charted:
                        def phase(u):
                            if a<576:return u
                            # All cars in a lane brake on the same approach.
                            return u-.022*sin(3*T*u)
                        anim(car,'location',[(blend(f,a1,t/52),pos(blend(start,end,phase(t/52)))) for t in range(53)])
                if a>=575:
                    for j in range(-13,14):
                        yy=j*6.32+rng.uniform(-.34,.34)
                        if abs(yy)>42 and abs(yy)<80:continue
                        if rng.random()>(.288 if a<643 else .598 if a<760 else .653):continue
                        x,y,z=pos(yy);x+=(2.7 if k<2 else 0)*(-1 if lane else 1);y+=(2.7 if k>=2 else 0)*(-1 if lane else 1)
                        put(rng.choice(names),cat,(x,y,level(x,y)+.104),k//2*pi*.5+(0 if sign>0 else pi)+(.0159 if charted else 0),start=a,end=b,length=rng.uniform(3.45,4.64))
    if era!='late' and not charted:
        # Timber utility poles, span wires and two tram rails visible in the 1920s photographs.
        for k in (-1,1):
            g=Geo()
            for q in range(-140,141,21):
                x=k*70.3;y=q-8
                g.cyl(x,y,.02,7.73,.15,'Timber',9,.105)
                g.box((x,y,7.27),(2.65,.19,.17),'Timber')
                for dx in [-1,0,1]:
                    g.cyl(x+dx,y,7.25,7.6,.093,'Cream',8)
                    g.pipe([(x+dx,y+v,7.58-.68*sin(pi*v/21)) for v in range(0,22,3)],.014,'Cable',4)
            for dx in [-1,1]:g.box((k*65+dx*.718,-8,.109),(.064,241,.061),'Steel')
            g.make('Span wires • 1920s',cat,375,623)

