#!/bin/zsh
set -eu
cd "$0:A:h:h"
stem=${1:-RamblesU}
[[ "$stem" != */* ]] || exit 1
target="$PWD/3d/$stem.blend"
[[ "$stem" == "Casa_de_Llum" ]] && target="$PWD/../Casa_de_Llum.blend"
[[ -f "$target" ]] || exit 1
/usr/bin/open -n "$PWD/apps/Blender.app" --stdout "$PWD/logs/visit-$stem" --stderr "$PWD/logs/visit-$stem.err" --args --factory-startup --disable-autoexec -t 6 "$target" --python "$PWD/finish/visita.py" -- "${2:-}"
