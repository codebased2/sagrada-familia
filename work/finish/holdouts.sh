#!/bin/zsh
set -eu
cd "$0:A:h:h"
export CASA_THREADS=4 MASKWIDTH=2880
while (( $# ));do
 seq=$1
 span=$2
 shift 2
 take=$(env/bin/python -c 'import json,sys;print(json.load(open("edit/"+sys.argv[1]+"/take.json"))["scene"])' "$seq")
 echo "Plate $seq $take $span $(date -u)"
 nice -n 12 ./src/bl cambra "$take" "$seq" "$span" >"logs/z$seq" 2>&1 || { tail -14 "logs/z$seq";exit 3; }
 grep '^PLATE' "logs/z$seq"|tail -1
done
