from pathlib import Path
import shutil
def opened(n):
 p=Path('src/'+n+'.py')
 orig=p.with_suffix('.preL')
 if not orig.exists():shutil.copy2(p,orig)
 return p,orig.read_text()
def between(s,f,g,value):
 a=s.index(f);b=s.index(g,a)
 return s[:a]+value+s[b:]
p,s=opened('common')
s=s.replace("            drop(ob,a,arrival,duration);fr=round(a)-duration","""            if arrival<.36:
                # Mortar-bed settlement within one exposure, clearing the next lift.
                drop(ob,a,arrival*.58,2,(.016,.023));fr=round(a)-1
            else:
                drop(ob,a,arrival,duration);fr=round(a)-duration""")
p.write_text(s)
p,s=opened('pedrera')
s=s.replace('from scanned import scan','from scanned import scan\nfrom envellit import oak,fray,rigged,lathed,apex_details')
s=s.replace("    for j,sg in enumerate((-1,1)):","""    if hero:fray(cat,x,y,u,lane,top,end)
    grain=oak(2,-1) if hero else oak(2)
    sleeper=oak(1)
    for j,sg in enumerate((-1,1)):""")
s=s.replace(".196,.031,'Timber',.009)",".196,.017,sleeper,.007)")
s=s.replace(".193,.218,'Timber'",".193,.218,grain").replace(".148,.135,'Timber'",".148,.135,grain")
s=s.replace(".078,'Timber',7)",".078,grain,13)").replace(".064,'Timber',7)",".064,grain,11)").replace(".068,'Timber',7)",".068,grain,12)")
s=s.replace("post+sg*.619,y+v-.492,-7.891),.144,.136,'Timber')","post+sg*.786,y+v-.512,-9.729),.22,.192,sleeper)")
s=s.replace("post+sg*.754,y+v-.538,-9.913),(post-.011*sg,y+v,-7.854),.131,.127,'Timber')","post+sg*.754,y+v-.505,-9.712),(post-.011*sg,y+v,-7.854),.131,.127,grain)\n            g.box((post+.726*sg,y+v-.513,-9.868),(.313,.375,.232),sleeper)")
s=s.replace(".239,.342,'Timber')",".239,.342,sleeper)").replace(".177,.237,'Timber')",".177,.237,oak(0))").replace(".327,.246,'Timber')",".327,.246,oak(0))")
s=s.replace("g.make('Peu dret • %d'%(j+1),cat,start-7+j*2,end+4-j)","g.make('Peu dret • %d'%(j+1),cat,start-7+j*2,end+4-j,bevel=.009 if hero else 0)")
s=s.replace("    for j in [-1,1]:g.rod((j*.051,.13*j,0),(j*.051,.112*j,-1),.025,'Rope',7)","""    for j in [-1,1]:
        if hero:hemp(g,[(j*.051,.13*j,0),(j*.051,.112*j,-1)],.022)
        else:g.rod((j*.051,.13*j,0),(j*.051,.112*j,-1),.024,'Rope',9)""")
s=s.replace("    # A dog iron sling","    if hero:apex_details(cat,pulley)\n    # A dog iron sling")
s=s.replace("        g.rod((0,0,1.658),p,.021,'Rope',7)","""        if hero:
            d=V(p)
            rigged(g,[(d.x*.086,d.y*.086,1.658),(d.x*.093,d.y*.093,1.574),(d.x*.837,d.y*.838,.717),(d.x,d.y,.55)],.021,macro=False,seed=114+j,flatten=False)
            g.rod((p[0]-.07,p[1],.51),(p[0]+.07,p[1],.51),.026,iron,9)
            g.cyl(p[0],p[1],.452,.486,.075,iron,11)
        else:g.rod((0,0,1.658),p,.021,'Rope',7)""")
s=s.replace("    ropes=g.make('Gafes i eslingues'", """    if hero:
        for j in range(7):g.hoop(0,0,1.562+j*.014,.049-.0014*j,.013,'695239',16,6)
        g.pipe([(.034*cos(t),.018,1.658+.056*sin(t))for t in circle(19)],.012,'79614b',7,True)
    ropes=g.make('Gafes i eslingues'""")
a=s.index('    g=Geo()\n    # The block replaces')
b=s.index('    loc=[];',a)
s=s[:a]+"""    if hero:
        block=lathed('dovella',cat,(x,y,-9.139),start-6,189)
    else:
"""+'\n'.join('    '+line for line in s[a:b].strip('\n').splitlines())+'\n'+s[b:]
s=s.replace('z=-9.139+above','z=(-9.131 if hero else -9.139)+above')
s=s.replace('x+.863 if hero else x,y+.971 if hero','x+.975 if hero else x,y+.794 if hero').replace('-.724 if hero','-.878 if hero')
s=s.replace(".184,.019,'Timber',.014",".184,.019,oak(1),.014")
s=s.replace("        g.rod((post,y+.96","        g.rod((post,y+.96")
s=s.replace("    anim(pulley,'location',swing)","""    # The freed hook moves off the axis to allow the next courses to clear.
    for idx,(frame_,place) in enumerate(swing):
        disp=-lane*ease((frame_-contact-2.)/6.)
        swing[idx]=(frame_,(place[0],place[1]+disp,place[2]))
        old=path[idx][1]
        path[idx]=(frame_,(old[0],old[1]+disp,old[2]))
    car.animation_data_clear()
    anim(car,'location',path)
    anim(pulley,'location',swing)""")
p.write_text(s)
p,s=opened('crypt')
s=s.replace("from pedrera import shifts,clear","from pedrera import shifts,clear\nfrom envellit import lime_rind,lathed,set_stone")
s=s.replace('''    g=c(a,p,0,drop=.112)
    g.roughblock(0,0,.303,r*2.94,r*2.94,.604,.073,EARLY,.011)
    g=c(a+1,p,0,drop=.106)
    g.cyl(0,0,.603,.865,r*1.52,CUT,12,r*1.16)''','''    g=c(a,p,0,drop=.112)
    if joint==89:
        limestone(g,(0,0,.302),(r*2.939,r*2.932,.611),lime_rind('Pòrtic • sòcol','b5997e',.791,1.32),.029,63)
        lathed('tor',cj,(x,y,z+.606),61,189)
        set_stone(cj,x,y,z+.861)
    else:
        g.roughblock(0,0,.303,r*2.94,r*2.94,.604,.026,EARLY,.015)
        g=c(a+1,p,0,drop=.106)
        g.cyl(0,0,.603,.865,r*1.52,CUT,36,r*1.16)''')
s=s.replace("r,tone,16,off=pi/16","r,tone,40,off=pi/16,smooth=True").replace("rad,tone,27,smooth=False","rad,tone,28,smooth=True")
s=s.replace('at=blend(joint+5,b-3.,(i-1)/8.)','at=blend(joint+6,b-3.,(i-1)/8.)')
p.write_text(s)
p,s=opened('early')
s=s.replace("from pedrera import masonry","""from pedrera import masonry
from envellit import lime_rind,side_light
for matid,col in zip(DRESSED,['c4b395','ac9780','cfb89b','a78971','d1bca3','b3a28d','b79374']):
    lime_rind(matid,col,.714,1.043)
lime_rind(EARLY,'beaa93',.694,.862)
lime_rind(CUT,'cfbc9f',.688,1.279)""")
s=s.replace('sunlight(schedule)','sunlight(schedule)\nside_light()')
s=s.replace('71,-7.518,18.934,-6.293,-7.28,24.683,-8.037,49.293','71,-7.783,18.368,-6.726,-7.28,24.658,-8.348,44.563')
s=s.replace('78,-7.997,17.32,-5.017,-7.287,25.048,-7.556,48.717','78,-8.237,17.032,-5.396,-7.343,25.182,-7.531,44.917')
s=s.replace("71,1,-68,31.641,5.794,'ffdca5',.867,.327","71,1,-143.4,32.471,6.419,'ffe4c1',.739,.309")
s=s.replace("96,1,-93,36.712,6.23,'ffe6ce',1.473,.318","87,1,-131.4,36.775,5.926,'ffe9cd',.882,.381),\n(99,1,-127,41.712,6.42,'ffecd5',1.128,.381")
s=s.replace("71,4.729","71,2.995").replace("81,5.408","81,4.486")
s=s.replace("(71,.164),(89,.126)","(71,.178),(76,.095),(84,.106),(89,.157)")
s=s.replace("sc.view_settings.exposure=-.126","sc.view_settings.exposure=-.168").replace("finish('CriptaK'","finish('CriptaL'")
p.write_text(s)
p,s=opened('dressing')
s=s.replace("        if i%3==1:mound(g,x,y,.982,.83,.625","        if i%3==1 and not (abs(x+7.37)<2.7 and 21.48<y<28.63):mound(g,x,y,.982,.83,.625")
p.write_text(s)

