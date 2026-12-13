"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "imatge": [
    [
      "    g.make('Terracota • figura de l’altar',CHANCEL)",
      "    # Narrow interlocking planes make the abdomen, rib cage, and beard\n    # read as modelled relief from the floor under the hanging lanterns.\n    cut=pbr('Terra vermella • ombra','854c30','clay_plaster',.176,.314,.0014,.811,.192,.00021)\n    fine=pbr('Terra il·luminada','b37954','clay_plaster',.168,.247,.0011,.736,.177,.0005)\n    for side in [-1.,1.]:\n        def path(points,r=.007,material=slip):\n            g.pipe([(side*x,y,z) for x,y,z in points],r,material,7)\n        path([(.181,-.206,7.935),(.114,-.265,7.957),(.074,-.276,7.947),(.014,-.255,7.909)],.0108,fine)\n        path([(.151,-.218,7.846),(.117,-.267,7.808),(.061,-.297,7.793),(.008,-.303,7.805)],.0071,cut)\n        for j in range(5):\n            x=.111-.007*j\n            z=7.809-.0295*j\n            y=-.266+.009*j\n            path([(x+.039,y+.023,z+.037),(x,y,z+.012),(x-.029,y-.017,z-.009)],.0074 if j%2 else .0094,fine)\n            path([(x+.039,y+.018,z+.027),(x,y-.003,z+.001),(x-.029,y-.018,z-.019)],.0054,cut)\n        path([(.132,-.255,7.738),(.093,-.279,7.712),(.036,-.291,7.661),(.012,-.274,7.625)],.0104,cut)\n        path([(.056,-.288,7.728),(.031,-.289,7.687),(.016,-.278,7.649)],.0093,fine)\n        path([(.119,-.232,7.547),(.103,-.244,7.461),(.076,-.261,7.432)],.0087,cut)\n        path([(.121,-.196,7.335),(.07,-.338,7.041),(.079,-.417,6.945)],.0099,fine)\n        path([(.073,-.424,6.929),(.067,-.385,6.879),(.048,-.243,6.718),(.019,-.147,6.616)],.0084,cut)\n        path([(.131,-.223,7.9),(.207,-.221,7.96),(.329,-.183,8.066)],.0123,fine)\n        path([(.17,-.219,7.896),(.221,-.216,7.927),(.292,-.193,8.017)],.0065,cut)\n        path([(.444,-.134,8.158),(.498,-.129,8.224),(.608,-.112,8.317)],.0068,fine)\n        path([(.128,-.216,7.946),(.039,-.229,7.995),(.029,-.21,8.039)],.0085,cut)\n        path([(.071,-.167,8.136),(.078,-.217,8.099),(.061,-.21,8.043),(.047,-.209,8.023)],.0134,hair)\n        for j in range(3):\n            path([(.012+.021*j,-.256+.007*j,8.061),(.017+.016*j,-.274+.008*j,8.027),(.009+.012*j,-.238+.004*j,7.976-.006*j)],.0112,line if j==2 else hair)\n        for j in range(4):\n            path([(.042+j*.011,-.226+j*.013,8.181),(.067+j*.008,-.202+j*.007,8.141),\n                (.079+j*.005,-.164+j*.009,8.072),(.085+j*.003,-.142+j*.009,8.015),(.065+j*.008,-.149,7.974)],.0137,hair)\n    g.pipe([(.0,-.251,8.151),(.0,-.269,8.109),(.005,-.277,8.089)],.0107,fine,8)\n    g.sphere((-.006,-.279,7.562),(.011,.007,.012),line,7,4)\n    # The photographed arms rise more steeply from the torso than in\n    # the initial draught. Preserve both palm contacts at the crossbeam.\n    def carved(p):\n        x,y,z=p\n        x-=.082\n        y-=14.683\n        t=ease((z-7.351)/.464)\n        d=1.-ease((abs(x)-.189)/.424)\n        lift=t*d\n        base=ease((7.388-z)/.781)\n        neck=ease((z-7.951)/.167)*d\n        return (.082+x*(1.-.118*ease((abs(x)-.08)/.232))+.016*neck,\n                14.683+y-.034*lift+.007*neck,z-.112*lift-.064*base+.078*neck*(-y-.142))\n    g.v=[carved(p) for p in g.v]\n    g.make('Terracota • figura de l’altar',CHANCEL)"
    ],
    [
      "(.153,.124,8.721-6.053)",
      "(.146,.124,8.721-6.053)"
    ],
    [
      "(1.671,.129,.147)",
      "(1.511,.129,.132)"
    ],
    [
      "s*.416,-.061,8.317+v*.069),(.835",
      "s*.375,-.061,8.317+v*.064),(.754"
    ],
    [
      "'a97154'",
      "'996543'"
    ],
    [
      "'b07959'",
      "'ab7450'"
    ],
    [
      "'c49f76'",
      "'bb905e'"
    ]
  ],
  "bancs": [
    [
      "       ('talk',(8.984,4.278,.006),2.938,1.649,'364056',.655,92.2),\n",
      ""
    ]
  ],
  "silenci": [
    [
      "def gathering():\n    # A wheelchair space at the end of the front pew and a small pair of\n    # listeners beside the eastern aisle facing a guide.\n    for k,p in enumerate([\n      ('person-in-wheelchair',-4.791,4.158,-2.822,1.291,.182),\n      ('man-in-sweater',-5.51,3.938,-2.731,1.797,.361),\n      ('old-woman-with-cane',9.74,8.67,2.735,1.541,.292),\n      ('man-in-winter-coat',10.442,8.431,2.544,1.868,.197),\n      ('middle-aged-man',9.637,5.612,-.952,1.783,.217),\n      ('woman-in-sweater',8.874,5.917,-.713,1.681,.121),\n      ('chinese-woman-in-casual-clothes',-11.457,7.443,-2.648,1.573,.277),\n      ('young-man-in-leather-jacket',-12.543,7.025,-2.572,1.746,.488),\n      ('man-in-bomber-jacket',-4.347,-.646,-2.711,1.732,.381)]):\n        name,x,y,r,h,angle=p\n        if name=='man-in-bomber-jacket':continue # no space in the pew row\n        observe(name,x,y,r,h,k,angle)\n\n",
      "def gathering():\n    from performance import play\n    # A seated visitor and companion beside the aisle. The other group\n    # leaves a continuous circulation lane leading into the small chapel.\n    for k,p in enumerate([\n      ('person-in-wheelchair',-4.791,4.158,-2.822,1.291,.182),\n      ('man-in-sweater',-5.541,3.928,-2.64,1.797,.361),\n      ('old-woman-with-cane',10.568,9.148,2.784,1.541,.292),\n      ('young-man-in-leather-jacket',-12.969,6.912,-2.248,1.746,.488),\n      ('man-in-bomber-jacket',13.272,12.763,-2.191,1.747,.145)]):\n        name,x,y,r,h,angle=p\n        observe(name,x,y,r,h,20+k,angle)\n    for role,x,y,r,h,a,b in [\n        ('guia',9.083,4.188,2.957,1.671,868,945),\n        ('escolta',9.921,5.709,-.608,1.792,868,945),\n        ('reposa',8.488,6.112,.369,1.594,851,934),\n        ('parella',11.147,8.755,2.566,1.857,868,934),\n        ('retorn',-11.924,7.24,-2.578,1.669,860,939)]:\n        play(PEOPLE,(x,y,.002),r,role,h,844,944,a,b-a)\n"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preOC09")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
