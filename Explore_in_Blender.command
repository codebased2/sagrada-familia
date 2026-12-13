#!/bin/zsh
# Open a portable study in a separate Blender window on macOS.
set -eu
cd "$0:A:h"
study=${1:-blender/The_apse.blend}
[[ -f "$study" && "$study" == *.blend ]] || { echo "Choose a .blend study"; exit 1; }
exec ./work/apps/blender --factory-startup --disable-autoexec "$study"

