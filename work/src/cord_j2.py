from pathlib import Path
f=Path('src/cordage.py')
b=f.with_suffix('.J1')
if not b.exists():b.write_bytes(f.read_bytes())
s=b.read_text()
s=s.replace("    edge(nt,sep.outputs[0],wave.inputs[0])","""    absolute=nd(nt,'ShaderNodeVectorMath',-1032,1745);absolute.operation='ABSOLUTE'
    edge(nt,sep.outputs[0],absolute.inputs[0])
    off=nd(nt,'ShaderNodeVectorMath',-825,1791);off.operation='ADD'
    off.inputs[1].default_value=(-.515,0,.058);edge(nt,absolute.outputs[0],off.inputs[0])
    edge(nt,off.outputs[0],wave.inputs[0])""")
s=s.replace("19.567","16.127").replace("=4.662","=3.138").replace("=(.141,.093,.063)","=(.386,.228,.148)")
s=s.replace("[(.054,(.141,.093,.063)),(.263,(.846,.691,.538)),(.682,(1.244,1.134,1.032))]","[(.054,(.479,.372,.317)),(.263,(.806,.691,.591)),(.711,(1.151,1.038,.962))]")
s=s.replace("        for j0 in [0,-1]:\n            for i in range(n):g.panel([(0,.008 if not j0 else .83,.041),run[j0][i],run[j0][(i+1)%n]],ring)","""        # More detail near the damaged rim. The split is confined to the surface.
        rings=[run[0]]
        rand=random.Random(1563319+j)
        for k in range(1,17):
            rr=(k/17)**1.179
            side=[]
            for x1,y1,z1 in run[0]:
                tx=x1*(1-rr);tz=.041+(z1-.041)*(1-rr)
                val=.00171+.000335*sin(tx*162+tz*145)*sin(tx*129-tz*52)+.000163*cos(921*tx+333*tz)
                val+=.00076*sin(366*tz+191*tx)**8+rand.uniform(-.000233,.000226)
                feather=min(1.,rr*21)
                side.append((tx,feather*val+(1.-feather)*y1,tz))
            rings.append(side)
        g.strip(list(reversed(rings)),ring,caps=False,smooth=True)
        g.panel(rings[-1],ring)
        g.panel(list(reversed(run[-1])),timber)""")
s=s.replace("(.00083+.00471*(1-index/10)**5)","(.00061+.00261*(1-index/10)**5)").replace("(.011*(1-index/10)**4)","(.0073*(1-index/10)**4)")
s=s.replace("a=[(x0,-.00015,z0),(x0+dx*.256,.0003,.744*z0+.011),(x0+dx,.001,.541*z0+.019)]","""a=[(x0,.00191,z0),(x0+dx*.256,.00147,.811*z0+.009),(x0+dx,.00121,.658*z0+.016)]""").replace(".0019,.00087,.000143",".00119,.00051,.000159")
f.write_text(s)
f=Path('src/detail.py');s=f.read_text()
s=s.replace("1.19,-1.216,.034),(1.449,-1.161,.037","1.674,-1.713,.034),(1.903,-1.664,.037")
s=s.replace("1.22,-1.127,.042),(1.606,-.965,.062","1.71,-1.122,.042),(2.096,-1.361,.062").replace("1.606,-.965,.062,.095","2.096,-1.361,.062,.095")
f.write_text(s)
