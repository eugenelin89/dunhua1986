#!/bin/zsh
# Take a snapshot of the actual inputs, then render in isolation to support replay.
set -eu
round=review/r$1
mkdir -p "$round"
if [[ ! -d "$round/sources" ]]; then
    mkdir "$round/sources"
    cp src/*.{metal,inc,mm,sh,py} "$round/sources/"
fi
ROOT="$PWD"
dir="$ROOT/build/replay"
mkdir -p "$dir/build"
cd "$dir"
ln -sfn "$ROOT/art" art
ln -sfn "$ROOT/$round/sources" src
PY="$ROOT/.venv/bin/python"
"$PY" src/materials.py
"$PY" src/world.py
"$PY" src/path.py
if [[ -f src/reference.py ]]; then "$PY" src/reference.py; else cp build/path.txt build/reference.txt; fi
zsh src/compile.sh
./build/Walk still 1152 "../../$round" 72 216 306 360 528 605 696 840 984 1128 1214 1284 1364 1398
mkdir -p "../../$round/fixed"
cp build/reference.txt build/path.txt
./build/Walk still 1152 "../../$round/fixed" 72 216 306 360 528 605 696 840 984 1128 1214 1284 1364 1398
"$PY" src/path.py
"$PY" src/sheet.py "$ROOT/$round"
./build/Walk still 1152 "../../$round" 0 143 144 287 288 431 432 502 562 623 624 767 768 911 912 1055 1056 1199 1200 1367 1368 1420 1439
