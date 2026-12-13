#!/bin/zsh
set -eu
cd "$0:A:h:h"
xcrun clang++ -std=c++20 -Wno-nullability-completeness -O3 -ffast-math -framework VideoToolbox -framework CoreMedia -framework CoreVideo -framework Foundation -framework Accelerate -framework CoreGraphics -framework CoreText -framework ImageIO -framework Metal -fobjc-arc -fblocks -march=native "finish/$1.mm" -o "apps/$1"
