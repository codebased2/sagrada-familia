#!/bin/bash
set -euo pipefail
umask 077
mkdir -p /opt/llum/{apps,src,3d,logs,render,edit,tools}
cd /opt/llum
nvidia-smi --query-gpu=index,name,driver_version,memory.total --format=csv
df -h /opt
export DEBIAN_FRONTEND=noninteractive
(apt-get -qq update && apt-get install -yqq --no-install-recommends libxrender1 libxi6 libxkbcommon0 libsm6 libgl1 libegl1 libxfixes3 libxxf86vm1 libxrandr2 libxinerama1 libx11-6 libxext6 libgomp1 libdbus-1-3 libwayland-client0 libwayland-cursor0 rsync ffmpeg zstd >logs/dep.txt) &
deps=$!
file=blender-4.5.17-linux-x64.tar.xz
if [ ! -x apps/blender ];then
 curl -L --fail --retry 3 --connect-timeout 15 --max-time 450 -o "$file" https://download.blender.org/release/Blender4.5/"$file"
 echo "b7d09d1aa7c346fed1e56390e815dbf1589d47324734fbad9e2007fe75ca0b8d  $file" |sha256sum -c -
 python3 -m tarfile -e "$file" apps
 ln -sfn blender-4.5.17-linux-x64/blender apps/blender
fi
wait "$deps"
./apps/blender -b -t 4 --factory-startup --disable-autoexec --python-expr "import bpy; p=bpy.context.preferences.addons['cycles'].preferences; p.compute_device_type='OPTIX'; p.get_devices(); print([(i.name,i.type) for i in p.devices])"
ffmpeg -version|head -1
echo READY

