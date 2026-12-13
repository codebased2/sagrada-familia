#!/bin/zsh
set -eu
cd "$0:A:h:h"
out=../outputs
ep=env/bin/python
for roll in DR04 DL11 DX13 DH14; do test -f "finish/Llevant/$roll.mp4";done
grep -q FB04 finish/Llevant/DR04.cut.json
grep -q FT04 finish/Llevant/DR04.cut.json
for take in FX13 AX13 BX13 CX13; do grep -q "$take" finish/Llevant/DX13.cut.json;done
test $(grep -l '"face": "F"' finish/Llevant/????.json | wc -l) -eq 17
grep -q FK14 finish/Llevant/DH14.cut.json
grep -q FM11 finish/Llevant/DL11.cut.json
$ep finish/concert.py $out/Casa_de_Llum_4K.mp4 --chapters --score K --roll Llevant >logs/FinalUHD 2>&1
$ep finish/concert.py $out/Casa_de_Llum_X.mp4 --review --score K --roll Llevant >logs/FinalX 2>&1 &
xp=$!
$ep finish/sala.py stills page >logs/sala_stills 2>&1
ffmpeg -nostdin -v error -xerror -threads 8 -i $out/Casa_de_Llum_4K.mp4 -map 0:v:0 -map 0:a:0 -f null - >logs/masterDecode 2>&1 && echo OK >>logs/masterDecode &
hp=$!
wait $xp
echo 'X encoded'
$ep finish/check_sala.py >logs/check_sala_final 2>&1 &
sp=$!
ffmpeg -nostdin -v error -xerror -threads 6 -i $out/Casa_de_Llum_X.mp4 -map 0:v:0 -map 0:a:0 -f null - >logs/hdDecode 2>&1
echo OK >>logs/hdDecode
wait $hp
wait $sp
echo 'Feature verified'
