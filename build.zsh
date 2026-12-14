#!/bin/zsh
# Run from anywhere. Only generated project outputs are replaced.
set -eu
cd "${0:A:h}"
mkdir -p build output review/final
py=.venv/bin/python
if [[ ! -x $py ]]; then
   "${PYTHON312:-/opt/homebrew/bin/python3.12}" -m venv --without-pip .venv
fi
if ! "$py" -c 'import numpy, PIL, imageio_ffmpeg, markdown_it' 2>/dev/null; then
   "${PIP_PYTHON:-/opt/homebrew/bin/python3}" -m pip --python "$py" install -r requirements.txt
fi
model() {
   "$py" src/materials.py
   "$py" src/path.py
   "$py" src/world.py
   zsh src/compile.sh
}
desktop() {
   zsh src/package.sh
   "./output/敦化 1986.app/Contents/MacOS/Dunhua" --selftest
}
portable() {
   "$py" src/export_glb.py
   if [[ -x "/Applications/Blender.app/Contents/MacOS/Blender" ]]; then
      /Applications/Blender.app/Contents/MacOS/Blender --background --factory-startup --python-exit-code 1 --python src/blender_check.py
   fi
}
film() {
   "$py" src/audio.py
   local temp=$(mktemp -d "$PWD/build/render.XXXXXX")
   ./build/Walk movie "build/${temp:t}/master.mp4"
   mv "$temp/master.mp4" build/master.mp4
   rmdir "$temp"
   "$py" src/film.py
}
reviewall() {
   for i in {0..6};do zsh src/review.sh $i; done
   "$py" src/guide.py
}
case "${1:-all}" in
    all) model; desktop; portable; film; reviewall ;;
    model) model ;;
    app) model; desktop ;;
    glb) model; portable ;;
    film) model; film ;;
    review) reviewall ;;
    book) "$py" src/guide.py ;;
    test) "./output/敦化 1986.app/Contents/MacOS/Dunhua" --selftest; "$py" src/export_glb.py --check; "$py" src/film.py --check ;;
    *) echo 'all | model | app | glb | film | review | book | test'; exit 2 ;;
esac
