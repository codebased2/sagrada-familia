"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "finish/positiu.py": [
    [
      "[('DX13',1,60),('FX13',61,112),('DX13',113,218)]",
      "[('DX13',1,60),('FX13',61,75),('AX13',76,108),('BX13',109,141),('CX13',142,174),('DX13',175,218)]"
    ],
    [
      "if k=='DX13' and 61<=n<=112:return 'FX13'",
      "if k=='DX13' and 61<=n<=174:return next(code for code,a,b in tracks(k) if a<=n<=b)"
    ]
  ],
  "finish/estrenaK.sh": [
    [
      "grep -q FX13 finish/Llevant/DX13.cut.json",
      "for take in FX13 AX13 BX13 CX13; do grep -q \"$take\" finish/Llevant/DX13.cut.json;done\ntest $(grep -l '\"face\": \"F\"' finish/Llevant/????.json | wc -l) -eq 17"
    ]
  ],
  "finish/visita.py": [
    [
      "('CreuV',1291,'2026   ·   Lifting the last piece')",
      "('CreuX',1291,'2026   ·   Lifting the last piece')"
    ],
    [
      "{'CreuV':30.",
      "{'CreuV':30.,'CreuX':30."
    ]
  ],
  "finish/muntatgeJ.py": [
    [
      "printJ/",
      "printK/"
    ],
    [
      "Llevant picture and J audio",
      "Llevant picture and K audio"
    ],
    [
      "## Picture",
      "For screenshots, open the **[scene browser](finish/visita.command)**. It opens the Barcelona aerial in a clean camera view. The **Casa de Llum** menu at the top opens individual setups in new windows. The most recent crown shot is **[CreuX](3d/CreuX.blend)**. Frame 1291 shows the final section still suspended. The time in the Blender scene differs from the running time of the edit. Use the frame index below to match them.\n\n## Picture"
    ],
    [
      "The original scenes above",
      "Treatment F pairs DIN Condensed Bold with Berkeley Mono Medium. [Title construction](finish/tallerTipus.py) and [year and caption placement](finish/foneria.py) use the fonts installed on this computer. Finished video strips do not require the fonts. The [crown animation script](src/pontX.py) starts with CreuW and rebuilds the scaffold assembly, crew entrances, hoist and four guide lines.\n\nThe original scenes above"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(path.suffix+".prePontXF")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
