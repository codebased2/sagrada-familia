from pathlib import Path
p=Path('src/stage.py')
s=p.read_text().replace('world.mist_settings.depth=1750','world.mist_settings.depth=14000').replace("mn.operation='MULTIPLY';mn.inputs[1].default_value=.76","mn.operation='MULTIPLY';mn.inputs[1].default_value=8.26")
s=s.replace("edge(nt,mn.outputs[0],mul.inputs[0]);edge(nt,cut.outputs[0],mul.inputs[1])","""# Smooth distance response, no horizon discontinuity within the terrain.
        ex=nd(nt,'CompositorNodeMath',-244,-285);ex.operation='ADD';ex.inputs[1].default_value=1.
        edge(nt,mn.outputs[0],ex.inputs[0])
        de=nd(nt,'CompositorNodeMath',-140,-192);de.operation='DIVIDE'
        edge(nt,mn.outputs[0],de.inputs[0]);edge(nt,ex.outputs[0],de.inputs[1])
        edge(nt,de.outputs[0],mul.inputs[0]);edge(nt,cut.outputs[0],mul.inputs[1])""")
p.write_text(s)
p=Path('src/barcelona.py');s=p.read_text()
s=s.replace('bs=defaultdict(Geo);npart=0','''plaster=image_mat('Balconies • local elevation',BASE/'photography/raw/61900330.jpg',.74,sat=.84,value=.81)
    facades=[(70,190,565,678,4),(199,344,560,679,4),(355,496,571,679,4),(509,665,560,679,4),(675,832,563,680,4),(844,1018,572,680,4),(418,532,325,438,4),(562,741,363,407,8)]
    bs=defaultdict(Geo);npart=0''')
s=s.replace('if r>760 and length<6:continue','''if r>760 and length<4:continue
            if 6.2<length and n>1 and year>=1870 and (rng.random()<.95 or r>310):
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
                continue''')
s=s.replace("if r>468 or year>=1978:", "if r>145 or year>=1978:")
s=s.replace("if r>1360", "if r>1450")
s=s.replace("if year>1930 and era=='historic':continue","if year>1930 and era=='historic':continue")
s=s.replace('if era!=\'late\':farms()', """if era!='late':farms()""")
s=s.replace('if abs(ix)<2 and abs(iy)<2:continue','if abs(ix)<2 and abs(iy)<2:continue')
p.write_text(s)
