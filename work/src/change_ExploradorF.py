"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "finish/visita.py": [
    [
      "import sys,os,bpy,subprocess,json",
      "import sys,os,bpy,subprocess,json,csv,math,re\nfrom functools import lru_cache"
    ],
    [
      "('10_Vitralls',992",
      "('RosassaN',992"
    ],
    [
      "('RoserR',489",
      "('RoserU',489"
    ],
    [
      "class LLUM_OT_visit(bpy.types.Operator):",
      "@lru_cache(maxsize=1)\ndef film_index():\n    with (W/'frame-index.csv').open() as f:return list(csv.DictReader(f))\ndef resolve(k,f):\n    if k=='EDIT_FRAME':\n        row=film_index()[max(1,min(2880,int(f)))-1]\n        return [row['Scene'],row['Animation frame']]\n    return [k]\nclass LLUM_OT_visit(bpy.types.Operator):"
    ],
    [
      "subprocess.Popen(['/bin/zsh',str(W/'finish/visita.command'),self.location],cwd=str(W),start_new_session=True)",
      "args=resolve(self.location,ctx.scene.frame_current)\n        subprocess.Popen(['/bin/zsh',str(W/'finish/visita.command'),*args],cwd=str(W),start_new_session=True)"
    ],
    [
      "        for idx,(stem,t,name) in enumerate(visits):",
      "        if Path(bpy.data.filepath).stem=='Casa_de_Llum':\n            number=max(1,min(2880,ctx.scene.frame_current))\n            row=film_index()[number-1]\n            desc='Open frame %d in 3D   ·   %s'%(number,row['Scene'])\n            self.layout.operator('wm.llum_visit',text=desc,icon='SCENE_DATA').location='EDIT_FRAME'\n        elif (W.parent/'Casa_de_Llum.blend').exists():\n            self.layout.operator('wm.llum_visit',text='Full cut    /    2 min',icon='SEQUENCE').location='Casa_de_Llum'\n        self.layout.separator()\n        for idx,(stem,t,name) in enumerate(visits):"
    ],
    [
      "    s.frame_set(frame)",
      "    if code=='Casa_de_Llum':\n        print('FILM READY',len(film_index()),len(s.sequence_editor.strips),flush=True)\n        return None\n    if '--' in sys.argv:\n        trailing=sys.argv[sys.argv.index('--')+1:]\n        if trailing and re.fullmatch(r'[0-9]+(?:\\.[0-9]+)?',trailing[0]):frame=float(trailing[0])\n    s.frame_set(math.floor(frame),subframe=frame-math.floor(frame))"
    ],
    [
      "bpy.app.timers.register(setup,first_interval=.3)",
      "if not bpy.app.background:bpy.app.timers.register(setup,first_interval=.3)\nelse:setup()"
    ]
  ],
  "finish/visita.command": [
    [
      "[[ -e \"3d/$stem.blend\" && \"$stem\" != */* ]] || exit 1",
      "[[ \"$stem\" != */* ]] || exit 1\ntarget=\"$PWD/3d/$stem.blend\"\n[[ \"$stem\" == \"Casa_de_Llum\" ]] && target=\"$PWD/../Casa_de_Llum.blend\"\n[[ -f \"$target\" ]] || exit 1"
    ],
    [
      "-t 6 \"$PWD/3d/$stem.blend\" --python \"$PWD/finish/visita.py\"",
      "-t 6 \"$target\" --python \"$PWD/finish/visita.py\" -- \"${2:-}\""
    ]
  ],
  "finish/muntatgeJ.py": [
    [
      "For screenshots, open the **[scene browser]",
      "To match a film frame to its set, double-click **[Explore in Blender](../Explore_in_Blender.command)**, move the playhead to a shot and choose **Casa de Llum → Open frame in 3D**. This loads its original camera at the precise animation time in a separate window. During a dissolve it opens the principal exposure. The 3D window uses solid shading for navigation. The edit carries the final sky, colour and lettering.\n\nFor screenshots, open the **[scene browser]"
    ]
  ],
  "finish/seqJ.py": [
    [
      "tx.write('Space starts playback.",
      "tx.write('Launch Explore_in_Blender.command to open the set for any frame from the Casa de Llum menu.\\\\n')\ntx.write('Space starts playback."
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(path.suffix+".preExploradorF")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
