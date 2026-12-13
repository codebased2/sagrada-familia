#!/bin/zsh
set -e
cd "$(dirname "$0")/.."
export DYLD_LIBRARY_PATH=$PWD/apps/Blender.app/Contents/Resources/lib
exec nice -n 9 ./apps/Blender.app/Contents/Resources/4.5/python/bin/python3.11 src/brillant.py "$@"
