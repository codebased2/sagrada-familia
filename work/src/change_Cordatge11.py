"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "marc": [
    [
      "-24.976,21.176,133.611",
      "-24.976,21.176,134.512"
    ],
    [
      "-25.641,21.686,133.11",
      "-25.641,21.686,134.673"
    ],
    [
      "-26.524,22.769,132.432",
      "-26.743,22.948,135.184"
    ],
    [
      "-27.582,24.093,131.426",
      "-28.117,24.537,135.311"
    ],
    [
      "-28.122,25.441,130.42",
      "-29.316,26.087,134.769"
    ],
    [
      "129.557,43.571",
      "129.881,43.061"
    ],
    [
      "129.031,44.258",
      "129.693,41.719"
    ]
  ],
  "viatge": [
    [
      "(1132.43,-21.789,9.884,145.141,3.671)",
      "(1132.43,-21.789,9.884,145.141,3.671),(1132.775,*lio()[1][1:])"
    ]
  ],
  "tetramorf": [
    [
      "(1142,.0,.0,-.218,.0)",
      "(1142,.0,.0,-.166,.0)"
    ],
    [
      "(1143,.0,.0,.618,.0),(1144,.0,.0,2.329,.0)",
      "(1143,-.018,.031,-.249,-.006),(1144,-.036,.052,-.069,-.014)"
    ],
    [
      "if leave>arrive:play(DECK,p0,a+t-pi/2+off*.136,role,1.69+.13*sin(t),arrive,leave,start+1.74*off,19.41+1.819*off)",
      "if k=='K' and first==1133:\n            from muntadors import crew\n            sig=role=='vsignal'\n            act={'wlook':'lift','vsignal':'signal','wduck':'duck','vsight':'look'}[role]\n            slot={'wlook':13,'vsignal':16,'wduck':5,'vsight':19}[role]\n            crew(V(p0),a+t-pi/2+off*.136,act,1.69+.13*sin(t),1133,1145,slot+59)\n        elif leave>arrive:play(DECK,p0,a+t-pi/2+off*.136,role,1.69+.13*sin(t),arrive,leave,start+1.74*off,19.41+1.819*off)"
    ]
  ],
  "cingos": [
    [
      "def pulleys(hook):",
      "release={1142:(-.166,.0,1.),1143:(-.249,.187,1.28),1144:(-.069,.771,.45)}\ndef foot(level,free,s,d):\n    hinge=X*(1.47*s)+Y*(d*.526+.267)+Z*(3.437+.131*d)\n    eye=Z*(6.586+level-.173)+X*(1.674*s)+Y*(.187*d-.036)\n    # Left line drops clear first. The eye moves outward, then over the\n    # inner flank of the wing, with differing fore and aft pendulum phases.\n    u=min(1.,free*(1.27 if s<0 else .72)*(.91 if d>0 else 1.23))\n    q=eye-Z*2.912+X*(.022*s)+Y*(d*.39-.191)\n    return hinge.lerp(q,u)+X*(s*(.032+.079*d)*sin(pi*u))+Y*(.132*s*sin(pi*u))\ndef pulleys(hook):"
    ],
    [
      "base=X*(1.47*s)+Y*(d*.526+.267)+Z*(3.437+.131*d)\n                base=base.lerp(eye-Z*2.745+X*(.129*s)+Y*(d*.31),free)",
      "base=foot(level,free,s,d)"
    ],
    [
      "(X*(s*.095)+Y*(d*.047))*(sin(t*pi)*(1.+slack*1.82))",
      "(X*(s*.087)+Y*(d*.173-s*.054))*(sin(t*pi)*(1.+slack*(1.14+.31*s)))"
    ],
    [
      "for f,h,v,slack in [(1142,-.218,.0,1.),(1143,.618,.487,.741),(1144,2.329,1.,.038)]:",
      "for f,(h,v,slack) in release.items():"
    ],
    [
      "tracks=[(1.,-1.017,'wlook',.91,'rhand'),(-1.,-2.136,'vsignal',2.1,'lhand')]",
      "tracks=[(1.,-1.017,'lift',.91,'rhand'),(-1.,-2.136,'signal',2.1,'lhand')]\n    from muntadors import transfer\n    hands={}\n    for s,t,who,off,id in tracks:\n        data=np.load(BASE/'guests'/'altura'/(who+'.npz'))\n        n=len(data['head'])\n        seed=72 if s>0 else 75\n        def pose(f):\n            t=(seed*7+4)%n+(f-1133)*(.641+.247*(1.+sin(seed*2.391)))\n            return (1.-abs((t/(n-1.))%2.-1.))*(n-1.)\n        hands[who]=transfer(data,1133,1145,seed,pose,None)[id]"
    ],
    [
      "            tail=V((s*1.682,-.259,3.389))\n            drop={1142:-.218,1143:.618,1144:2.329}.get(frame,.0)\n            free={1143:.487,1144:1.}.get(frame,.0)\n            ret=V((s*2.015,-.533,3.668))\n            tail=tail.lerp(ret,free)-Z*drop\n            pin=high+R@tail+Z*.054",
      "            drop,free,_=release.get(frame,(.0,.0,.0))\n            tail=foot(drop,free,s,-1.)+Z*.083+X*.212*s-Z*drop\n            pin=high+R@tail"
    ],
    [
      "            phase=CAL['K'][0]-4+1.74*off\n            dur=19.41+1.819*off\n            hand=samples(who)[id]\n            u=clamp((frame-phase)/dur)*(len(hand)-1)\n            i=min(len(hand)-2,int(u))\n            local=V(hand[i]).lerp(V(hand[i+1]),u-i)",
      "            local=V(hands[who][frame-1132])"
    ],
    [
      "-.265-.511*seat",
      "-.137-.324*seat-.111*s*free"
    ],
    [
      ".139*s+.099*cos",
      ".211*s+.064*cos"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(path.suffix+".preCordatge11")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
