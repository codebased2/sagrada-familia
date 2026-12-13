from pathlib import Path
p=Path('src/machina.py')
s=p.read_text()
s=s.replace('def corso(t):',"""def trackfocus(t):
    centre,aim,lens=corso(t)
    target=(47.126,bogie_y(270+t*126)-.402,.485)
    return blend((V(centre)-V(target)).length,(V(centre)-V(aim)).length,ease((t-.058)*7))
def corso(t):""")
s=s.replace('48.147,-25.45,.489,46.635,bogie_y(270)-.078,.513,41.577','48.863,-25.643,.443,46.901,bogie_y(270)-.213,.444,40.116').replace('48.523,-24.631,.754,46.621,bogie_y(277)-.034,.671,39.042','49.111,-24.81,.656,46.761,bogie_y(277)-.121,.629,38.342').replace('49.796,-24.16,1.447','50.161,-24.16,1.447')
s=s.replace('(.016,iron,7)','(.016,iron,7)')
s=s.replace('-.747,y,.516),(-1.555,y,1.039)','-.747,y,.516),(-1.555,y,.984)').replace('(-1.54,.531,1.064),(-1.54,-.531,1.064)','(-1.54,.531,.996),(-1.54,-.531,.996)')
s=s.replace('-.996,y,.691','-.996,y,.664')
a=s.index('    for j in range(2):\n        x=(j-.5)*.771')
b=s.index('    for j,x in enumerate([-.548,.548]):',a)
s=s[:a]+"""    for x in [-.847,.854]:
        for j in [-1,1]:
            y=.493*j
            g.box((x,y,.516),(.094,.141,.161),iron)
            g.rod((x,y*.794,.47),(x,y*1.173,.47),.017,steel,7)
            g.rod((x,y*.794,.563),(x,y*1.173,.563),.017,iron,7)
    for y in [-.573,.573]:
        for k in range(16):
            x=-.86+.117*k
            g.rod((x,y-.008,.616),(x,y+.009,.616),.009,iron,7)
    g.make('Cart deck • oak with iron plates',cat,268,353,bevel=.0018,parent=root)
    from cordage import rigged
    from stone import limestone
    g=Geo()
    for j in range(2):
        x=(j-.5)*.771
        rise=.492-.013*j
        w=.826-.029*j
        g.frame((x,.0,.651),-.006+j*.022)
        limestone(g,(0,0,rise*.5),(.737,w,rise),['Rough • 1','Rough • 2'][j],.0126,1611+j*271)
        g.frame()
        for i in range(2):
            tx=x+.357*i-.191
            angle=-.006+j*.022
            shift=(tx-x)*angle
            lo=shift-w*.5-.014
            hi=shift+w*.5+.014
            top=.651+rise+.013
            tx2=tx+.0189-2*.018*j
            path=[(tx,.272,.407),(tx,-.468,.405),(tx,-.545,.419),(tx,-.588,.542),
                  (tx,-.588,.614),(tx,-.565,.683),(tx,lo,.756),(tx2,lo,top-.061),
                  (tx2,lo+.041,top),(tx2,shift+.015,top),(tx,hi-.036,top),(tx,hi,top-.038),
                  (tx,hi,.778),(tx,.569,.669),(tx,.589,.578),(tx,.555,.428),
                  (tx,.518,.402),(tx,.272,.407)]
            rigged(g,path,.0158,macro=False,flatten=False,seed=3371+j*3+i)
            if i==j:
                path=[(tx2+.026*cos(a),lo+.027*sin(a),.787+.0161*a/T) for a in [i*T/16 for i in range(47)]]
                path += [(tx+.025,lo-.051,.829),(tx+.051,lo-.054,.762),(tx+.068,lo-.081,.714),(tx+.125,lo-.092,.693)]
                rigged(g,path,.0086,macro=False,flatten=False,seed=410+j)
    g.make('Dressed blocks • cordage',cat,268,353,parent=root)
""" +s[b:]
s=s.replace("pi,'haul',VEST,1.713","pi,'push',VEST,1.784").replace("bogie_y(f)-1.922,-.017","bogie_y(f)-1.852,-.012")
s=s.replace("    player(cat,(45.83,-15.064,.018),-.691,'tend','factory-worker-character',1.69,270,299,16)","    player(cat,(42.69,-15.481,.018),1.881,'watch',VEST,1.684,270,325,19,cap='6a675d')")
p.write_text(s)
p=Path('src/company.py')
s=p.read_text().replace("'basket','haul','usher'","'basket','haul','usher','push'").replace("'usher','haul','chisel'","'usher','haul','chisel','push'").replace("    if role in ('talk','survey','watch'):","""    if role=='push':
        # His hands close over the centre of the oak handle. The wrist extends from the folded waistcoat pose.
        weight=soft(-y,.032,.089)*soft(z,.465,.55)*soft(z,.697,.625)
        xyz[:,1]-=(.071+.003*sin(phi))*weight
        xyz[:,2]+=(.032+.012*cos(2*phi))*weight
    if role in ('talk','survey','watch'):""")
p.write_text(s)

