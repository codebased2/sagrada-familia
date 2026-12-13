"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "culminacio": [
    [
      "# Core and lower arm use anchored lifting studs. The lateral parts sit\n    # on a transport cradle with four long slings and a steel head beam.",
      "# Core and lower arm use anchored lifting studs. Two pairs of stays\n    # run to the four lifting sockets on each side arm."
    ],
    [
      "Seven operations, 27 October",
      "Seven operations, 30 October"
    ],
    [
      "        lo=4.578*axis-3.254*up\n        hi=lug-ZZ*4.116\n        for dx in [-1.,1.]:\n            p=lo+dx*1.817*axis\n            g.beam(p-3.236*right,p+3.236*right,.186,.118,iron)\n            for dz in [-.078,.074]:\n                g.beam(p-3.306*right+ZZ*dz,p+3.306*right+ZZ*dz,.239,.029,zinc)\n            for side in [-1.,1.]:\n                b=p+side*3.259*right\n                q=hi+dx*1.81*axis+side*3.291*right\n                g.box(b,(.18,.18,.176),iron)\n                g.beam(b,q,.106,.023,ropes[int((side+1)/2)])\n                g.rod(q-ZZ*.128,q+ZZ*.103,.071,iron,9)\n                g.beam(q,lug-ZZ*.23,.097,.036,ropes[2])\n                g.beam(b,b.lerp(q,.093),.118,.046,ropes[6])\n                g.beam(q,q.lerp(lug,.147),.113,.041,ropes[7])\n                g.beam(b-.227*side*right,b-.389*side*right,.176,.209,rust)\n            g.beam(hi+dx*1.81*axis-3.291*right,hi+dx*1.81*axis+3.291*right,.129,.148,y)\n        for d,h in [(2.761,1.382),(6.426,.201)]:\n            b=lo+axis*(d-4.578)\n            for side in [-1.,1.]:\n                g.beam(b+right*side*1.936,b+right*side*.211+ZZ*h,.193,.171,rust)\n                g.beam(b+right*side*.211,b+right*side*.211+ZZ*h,.155,.138,zinc)\n        for side in [-1.,1.]:\n            a=lo+side*right*1.196\n            q=hi+side*right*3.293\n            g.beam(a-1.979*axis,a+1.979*axis,.221,.169,zinc)\n            g.beam(q-1.974*axis,q+1.974*axis,.157,.178,y)\n        # A pair of guides trailing outside the new arm.\n        for sgn in (-1.,1.):\n            q=lo+sgn*1.992*right\n            g.pipe([q,q+axis*.273-ZZ*.781,q+axis*.694-ZZ*1.978,q+axis*.979-ZZ*3.631],.014,ropes[4],6)\n",
      "        web=mat('Eslinga • polièster blau','1877a3',.662,.054)\n        tail=mat('Eslinga • tirant','d0a36e',.874)\n        tie=mat('Creu • cenyidor','584772',.394)\n        for sign in (-1.,1.):\n            p0=axis*(HALF+.054+.209)+right*(.582*sign)+up*1.561\n            p1=axis*(HALF+H-.914)+right*(.26*sign)+up*2.654\n            for i,p in enumerate([p0,p1]):\n                q=p+up*.208\n                b=lug+axis*(.053*(i*2-1))+right*.067*sign-up*.241\n                g.rod(q-up*.151,q,.036,rail,10)\n                g.rod(q-.117*right,q+.117*right,.062,alert,9)\n                g.rod(q-.086*right,q+.086*right,.089,iron,9)\n                for r in (-.067,.067):\n                    g.beam(q+right*r,q+up*.184,.044,.041,web)\n                mid=q+up*.181\n                g.beam(mid,b,.11,.033,web if i==0 else ropes[1])\n                g.beam(mid,mid.lerp(b,.048),.135,.038,iron)\n                g.beam(mid.lerp(b,.96),b,.117,.045,iron)\n                g.rod(mid-.024*right,b-.023*right,.009,tail,6)\n                g.rod(mid+.024*right,b+.023*right,.009,tail,6)\n                g.rod(p+axis*.06+up*.273,b+axis*.036,.015,zinc,6)\n            q=axis*(HALF+.208)+right*sign*1.821\n            g.pipe([q,q+right*sign*.098+axis*.035-up*.467,q+axis*.144-up*1.534,\n                   q+axis*.27+right*sign*.113-up*2.084,q+axis*.419-up*2.812],.014,tail,7)\n        for d in (.071,.494):\n            r,l=dimensions(k,d)\n            q=axis*(HALF+d*H)\n            X=(right+up)/sqrt(2.);Y=(up-right)/sqrt(2.)\n            rim=[q+((r if i%2==0 else l*sqrt(2.))+.027)*(X*cos(a)+Y*sin(a)) for i,a in enumerate(circle(8))]\n            for a,b in zip(rim,rim[1:]+rim[:1]):\n                g.beam(a,b,.054,.041,tie)\n                g.rod(a,b,.012,rail,6)\n"
    ],
    [
      "# Outer end of a lateral arm is 4.50 m high.",
      "# Outer edge of a lateral arm is 4.50 m, with a vertical diagonal."
    ],
    [
      "(-.736,2.703),(.241,2.728)",
      "(-.713,2.84),(.236,2.872)"
    ],
    [
      "174.023,28.137",
      "174.537,26.467"
    ],
    [
      "172.699,29.684",
      "173.083,28.516"
    ],
    [
      "171.611,33.139",
      "171.907,32.984"
    ],
    [
      "-125.474,30.612,5.888,'fff1cf',1.369,.287",
      "-91.474,37.612,7.616,'fff4e3',1.294,.251"
    ],
    [
      "-134.927,30.461,5.976,'ffebc6',1.331,.267",
      "-94.927,37.461,7.419,'fff3df',1.278,.261"
    ],
    [
      "-141.211,28.322,5.814,'ffe4b6',1.312,.272",
      "-99.211,36.322,7.264,'fff1db',1.218,.251"
    ],
    [
      "-146.421,26.711,5.712,'ffe1b4',1.235,.242",
      "-103.421,35.711,7.102,'fff2d9',1.196,.241"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(path.suffix+".preCadenes13")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
