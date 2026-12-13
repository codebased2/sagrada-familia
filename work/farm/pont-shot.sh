#!/bin/bash
set -euo pipefail
cd /opt/llum
echo 'f9c240d020b2410979366b2f74442919e7a7a8b26444da52dc0ee171994d7912  3d/CreuW.blend' |sha256sum -c -
python3 tools/ready.py check CreuW
chmod +x src/exposeZ
./apps/blender -b --factory-startup --disable-autoexec -t 12 3d/CreuW.blend --python-exit-code 1 --python src/pontX.py -- --saveX >logs/pontModel 2>&1
tail -6 logs/pontModel
test -s 3d/CreuX.blend
sha256sum 3d/CreuX.blend
shot(){
 export CASA_COMPUTE=denoise THREADS=16
 python3 -u src/layerZ.py "$1" CreuX "$2" "$3" "$4" 56 11 "$2.json" >"logs/${2}status" 2>&1
}
shot 0 AX13 76 108 &
a=$!
shot 1 BX13 109 141 &
b=$!
shot 2 CX13 142 174 &
c=$!
wait "$a";wait "$b";wait "$c"
echo 'ALL FINISHED'

