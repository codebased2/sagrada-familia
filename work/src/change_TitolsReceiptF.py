"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "finish/llibre.py": [
    [
      "The main title is set in [Cinzel](https://github.com/NDISCOVER/Cinzel), copyright 2020 The Cinzel Project Authors, [SIL Open Font License 1.1](https://openfontlicense.org/). Baskerville and Avenir Next appear in the year counter and milestones.",
      "The title and years use DIN Condensed Bold. The supporting captions use Berkeley Mono Medium.\\n\\nThe local screening page uses [Cinzel](https://github.com/NDISCOVER/Cinzel), copyright 2020 The Cinzel Project Authors, [SIL Open Font License 1.1](https://openfontlicense.org/)."
    ]
  ],
  "finish/receiptF.py": [
    [
      "publish+=[out/x for x",
      "shared=out/'Sagrada Familia - 1882 to 2026 - 4K.mp4'\nif shared.is_file():\n    assert digest(shared)==digest(publish[0])\n    publish.append(shared)\npublish+=[out/x for x"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(path.suffix+".preTitolsReceiptF")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
