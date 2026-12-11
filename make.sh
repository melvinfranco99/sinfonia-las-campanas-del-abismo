#!/usr/bin/env bash
# Genera la sinfonía completa: MusicXML -> MuseScore (.mscz) -> post-proceso
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p build
python3 src/build.py
QT_QPA_PLATFORM=offscreen mscore -o build/raw.mscz build/sinfonia.musicxml >/dev/null 2>&1
ENDS=$(python3 -c "import json;print(' '.join(map(str,json.load(open('build/meta.json'))['ends'])))")
python3 src/postprocess.py build/raw.mscz "Sinfonia_n1_Las_campanas_del_abismo.mscz" $ENDS
echo "OK -> Sinfonia_n1_Las_campanas_del_abismo.mscz"
