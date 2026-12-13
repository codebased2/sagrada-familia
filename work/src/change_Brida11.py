"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "marc": [
    [
      "    marker()",
      "    from cingos import braces\n    braces()\n    marker()"
    ]
  ],
  "cingos": [
    [
      "g.beam(beam-Y*d-.629*X,beam-Y*d+.629*X,.039,.164,iron)",
      "g.beam(beam-Y*d-.629*X,beam-Y*d+.629*X,.039,.164,yellow)\n            for i in range(19):\n                x=(i-9)*.186\n                for b in [-.069,.069]:\n                    g.rod(beam+X*x+Z*b-Y*d*.95,beam+X*x+Z*b-Y*d*1.271,.017,sheave,6)"
    ],
    [
      "g.rod(a,a+Z*.183,.057,glove,8)",
      "g.rod(a,a+Z*.183,.057,glove,8)\n                for f in [.094,.631,.766,.889]:\n                    b=a.lerp(p,f)\n                    g.rod(b,b+(p-a)*.034,.083,sheave if f==.631 else tape,9)\n                g.rod(a.lerp(p,.124)+Y*.084*d,a.lerp(p,.82)+Y*.084*d,.051,strap,10)"
    ],
    [
      "g.rod(at(.291)-X*.12,at(.291)+X*.12,.067,sheave,12)",
      "g.rod(at(.291)-X*.12,at(.291)+X*.12,.067,sheave,12)\n                    # A narrow hoist chain folded under the flank of the head.\n                    anchor=at(.313)+X*(.053*s)\n                    pivot=anchor-X*(.037*s)\n                    for i in range(41):\n                        v=i/40.\n                        q=pivot-Z*(.061*i)+X*(.113*s*sin(v*2.174))+Y*(.017*sin(v*5.787))\n                        m=X if i%2==0 else Y\n                        g.pipe([q+m*.022*sin(t)+Z*.046*cos(t) for t in circle(9)],.008,iron,5,True)\n                        pivot+=Y*(.0008*sin(v*2.4))\n                else:\n                    q=at(.673)\n                    g.rod(q-X*.088,q+X*.092,.106,glove,16)\n                    g.rod(q-X*.109,q+X*.111,.075,sheave,14)\n                    for i in range(7):\n                        g.rod(q*.645+at(.195)*.355+Z*.052*i,q*.645+at(.195)*.355+Z*(.052*i+.024),.074,iron,9)"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(path.suffix+".preBrida11")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
