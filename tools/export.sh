#!/usr/bin/env bash
# Erzeugt alle STL-Dateien und Vorschaubilder neu (nach Änderungen in cad/parameter.scad).
# Benötigt: OpenSCAD (>= 2021.01); für Bilder ohne Bildschirm zusätzlich xvfb-run.
set -euo pipefail
cd "$(dirname "$0")/../cad"

teile="fahrgestell akkutraeger gehaeuse rad ritzel motorrad distanzhuelse kupplung schornstein"
for t in $teile; do
    echo "STL: $t"
    openscad -q -D "teil=\"$t\"" -o "../stl/$t.stl" lok.scad
done

run=""
command -v xvfb-run >/dev/null && run="xvfb-run -a"
bild() {  # teil kamera datei
    echo "PNG: $3"
    $run openscad -q -D "teil=\"$1\"" --camera="$2" --imgsize=1200,800 \
        --colorscheme=Tomorrow --projection=p -o "../bilder/$3.png" lok.scad
}
bild baugruppe   0,0,30,60,0,215,330  baugruppe
bild schnitt     0,0,25,75,0,200,260  schnitt
bild fahrgestell 0,0,10,55,0,30,260   fahrgestell
bild gehaeuse    0,0,20,55,0,140,280  gehaeuse
bild antrieb     17,5,15,70,0,60,110  antrieb

cd ..
python3 tools/auslegung.py --plot
