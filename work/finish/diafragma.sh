#!/bin/zsh
set -eu
cd "$0:A:h:h"
export CASA_THREADS=5 MASKWIDTH=2880 OPENBLAS_NUM_THREADS=1
for seq in "$@";do
  scene=$(env/bin/python -c 'import sys;sys.path.insert(0,"finish");import guio;print(guio.takes[sys.argv[1]]["scene"])' "$seq")
  finish=$(env/bin/python -c 'import json,sys;print(len(json.load(open("farm/"+sys.argv[1]+".json"))))' "$seq")
  echo "PLATE $seq $scene $finish $(date -u)"
  nice -n 12 ./src/bl diafragma "$scene" "$seq" "1:$finish" > "logs/z$seq" 2>&1 || { tail -14 "logs/z$seq";exit 3; }
  grep '^PLATE' "logs/z$seq" | tail -1 || true
done
