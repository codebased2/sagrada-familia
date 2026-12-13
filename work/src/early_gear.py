"""Revision to the 1880s sequence. Retain the original 02_Cripta plate."""
from pathlib import Path
import shutil
def backup(name):
 path=Path('src/'+name+'.py')
 old=path.with_suffix('.preGear')
 if not old.exists():shutil.copy2(path,old)
 return path,old.read_text()
def splice(t,start,end,sub):
 a=t.index(start);return t[:a]+sub+t[t.index(end,a):]
p,t=backup('early')
t=t.replace('from crypt import *','from crypt import *\nfrom pedrera import masonry').replace('crypt()','crypt()').replace("activework('03","masonry('03 • 1883 — 1889/07   Jornals')\nactivework('03").replace("ascent,stop=5.64","ascent,stop=8.147").replace('sc.render.motion_blur_shutter=.249','''sc.render.motion_blur_shutter=.202
anim(sc.render,'motion_blur_shutter',[(71,.164),(89,.126),(97,.105),(119,.167),(138,.205),(155,.2),(185,.207),(186,.249),(269,.249)])''').replace("finish('Cripta'","finish('CriptaJ'")
p.write_text(t)
p,t=backup('crypt')
t=t.replace('from assembly import *','from assembly import *\nfrom pedrera import shifts,clear')
t=t.replace('if abs(x)<2.2 or hypot(x,y-Y0)>18:continue','if abs(x)<2.2 or hypot(x,y-Y0)>18 or not clear(x+1.1,y):continue')
t=t.replace('    g=c(a,p,0,drop=.092)','''    joint=85 if abs(x+1.8158)<.028 and y>30 else 98 if abs(x-7.352)<.03 else 104 if abs(x+7.352)<.03 else 0
    g=c(a,p,0,drop=.112)''')
t=t.replace('    g.cyl(0,0,.603,.865,r*1.52,CUT,12,r*1.16)','''    g=c(a+1,p,0,drop=.106)
    g.cyl(0,0,.603,.865,r*1.52,CUT,12,r*1.16)''')
t=t.replace('        g=c(a+(b-a-3)*t,p,drop=.061)\n        tone=R.choice(DRESSED)','''        tone=R.choice(DRESSED)
        if joint and i==0:continue
        if joint:
            b=max(joint+16,b)
            at=blend(joint+5,b-3.,(i-1)/8.)
        else:at=a+2.146+(b-a-5.146)*t
        g=c(at,p,drop=.117)''')
t=t.replace('            g=c(t+40,center,theta)\n            for side in (-1,1):\n                g.lancet(0,side*.524,3.57,.966,4.481,\'Glass\',CUT,.143,.272,.0)',"""            # A complete opening takes several trades. Reveal the frame before the iron and the panes.
            for side in (-1,1):
                g=c(t+47+j*.87,center,theta)
                g.lancet(0,side*.524,3.57,.966,4.481,'Glass',CUT,.143,.272,.0)
                g=c(t+39+j*.671,center,theta)""")
t=t.replace("                for x in [-.29,.0,.29]:g.cyl", "                g=c(t+43+j*.69,center,theta)\n                for x in [-.29,.0,.29]:g.cyl")
t=splice(t,"    # Three hand-operated","    for j in range(7):\n        a=pi/7","    shifts(cl)\n")
t=splice(t,"    paths=[((-16.41","    g=Geo();ladder(g,-3.17","")
t=t.replace("False,31,lo=-4.68 if up<110 else -2.29,hi=4.87","False,47,lo=-3.986 if up<110 else -1.77,hi=4.282")
t=t.replace('        scaffold(cl,aps_xy(11.937','        scaffold(cl,aps_xy(11.937')
p.write_text(t)
p,t=backup('dressing')
t=t[:t.index('    for i in range(12):\n        x,y,angle=')]
p.write_text(t)
p,t=backup('milieu')
t=splice(t,'    # Striking and truing','    for i in range(5):\n        a=.277','')
t=t.replace('        off=110+j*3','        if j in [1,4]:continue\n        off=110+j*3')
p.write_text(t)
p,t=backup('terrace')
t=splice(t,"    for j,name in enumerate([VEST","    transit(cat,(.36,46.26","")
t=t.replace("        size=rng.uniform(.284,.488)","        from pedrera import clear\n        if not clear(x,y):continue\n        size=rng.uniform(.284,.488)")
p.write_text(t)
