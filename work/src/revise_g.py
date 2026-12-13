from pathlib import Path
for mod in ['crypt','dressing','early','milieu','apse','air','fill']:
    f=Path('src',mod+'.py');bak=f.with_suffix('.fromF')
    if not bak.exists():bak.write_bytes(f.read_bytes())
    s=bak.read_text()
    if mod=='crypt':
        s=s[:s.index('    for j in (-1,1):\n        g=Geo((j*17.361')] + s[s.index('    for i in range(4):\n        a=169+i*2'):]
        s=s.replace('SAPPER,1.707,a,b,12)',"SAPPER if i%2 else 'factory-worker-character',1.707,a,b,12)")
        s=s.replace("GREEN,1.67,a,b,19)","GREEN if i!=1 else VEST,1.67,a,b,19)").replace("'stoop','farmer-in-overalls',1.782","'stoop', 'lumberjack',1.734")
        s=s.replace("[GREEN,SAPPER,'farmer-in-overalls',SAPPER,GREEN,VEST]","[VEST,'factory-worker-character',SAPPER,'lumberjack',GREEN,VEST]")
        s=s.replace("g.cyl(0,0,z1,z2,r,tone,10,off=pi/10)","g.cyl(0,0,z1,z2-.005,r,tone,16,off=pi/16)")
        s=s.replace('rad,tone,13,smooth=False','rad,tone,21,smooth=True')
        s=s.replace('k*.451,(k+1)*.451-.009,rng.choice(DRESSED),3','k*.451,(k+1)*.451-.009,rng.choice(DRESSED),5')
    if mod=='early':
        s=s.replace('renew_trees()','''from fill import closecut,allotments
closecut('03 • 1883 — 1889/09   Reblert')
allotments('01 • Barcelona/05   Horts particulars')
renew_trees()''')
        s=s.replace("from air import veil\nveil(sc,1.492,(.583,.614,.679,1))","from air import veil,horizon\nveil(sc,1.429,(.533,.595,.676,1))\nhorizon(sc,(.533,.595,.676,1),.111)")
        s=s.replace('shutter=.277','shutter=.249')
    if mod=='fill':
        s=s.replace("handbarrow(g,-.41,1.497,.087,-.725)","xx,yy,zz=g.local((-.41,-.693,.087));handbarrow(g,xx,yy,zz,a-.725)")
        s=s.replace('from milieu import *','from milieu import *\nfrom furrows import spoil')
    if mod=='milieu':
        a=s.index('    g=Geo()\n    for j in range(2):\n        for i in range(22)')
        b=s.index('    # A packed path',a)
        s=s[:a]+s[b:]
        s=s.replace('for i in range(2):','for i in range(2):')
    if mod=='dressing':
        s=s.replace("col,mix","col,mix")
        s=s.replace("        edge(nt,col,bs.inputs['Base Color'])","""        var=nd(nt,'ShaderNodeObjectInfo',-423,710).outputs['Random']
        tint=ramp(nt,var,[(.021,(.376,.294,.227)),(.344,(1.421,1.286,1.157)),(.523,(.737,.735,.813)),(.732,(.611,.515,.423)),(.953,(1.674,1.632,1.433))],-101,651)
        changed=mix(nt,col,tint,'MULTIPLY',.939,376,499)
        edge(nt,changed,bs.inputs['Base Color'])""")
    if mod=='apse':
        s=s.replace("33.068-3.137*k-3.011*sin(pi*k)","32.86-3.424*k-3.141*sin(pi*k)-1.437*sin(pi*k)**2")
    f.write_text(s)

