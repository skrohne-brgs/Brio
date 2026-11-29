#!/usr/bin/env python3
"""
Erzeugt PrusaSlicer-Projekte (.3mf) und G-Code für den Original Prusa MK4 (Input Shaper)
mit Prusament PETG – fertig angeordnet, mit allen Druckeinstellungen und der Druckpause
für die Magnete der Kupplungen.

Aufruf:  python3 tools/prusa_projekte.py
Benötigt: prusa-slicer (CLI) und die mitgelieferte Profildatei PrusaResearch.ini.

Ausgabe:  prusa/*.3mf     Projekte – in PrusaSlicer öffnen, Drucker wählen, slicen
          prusa/gcode/*.bgcode   fertiger G-Code für MK4 (Input Shaper), 0,4-mm-Düse
"""
import re
import shutil
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STL = ROOT / "stl"
AUS = ROOT / "prusa"
INI = Path("/usr/share/PrusaSlicer/profiles/PrusaResearch.ini")

DRUCKER = "Original Prusa MK4 Input Shaper 0.4 nozzle"
FILAMENT = "Prusament PETG @PGIS"
PROFIL_020 = "0.20mm STRUCTURAL @MK4IS 0.4"
PROFIL_015 = "0.15mm STRUCTURAL @MK4IS 0.4"

# Druckplatten: Name -> (Druckprofil, Teile {stl: Anzahl}, eigene Einstellungen, Pausen [(z, Text)])
PLATTEN = {
    "0_passungstest": (PROFIL_015, {"rad": 1, "ritzel": 1, "motorrad": 1, "distanzhuelse": 1},
                       {"perimeters": 4, "fill_density": "100%", "fill_pattern": "rectilinear"}, []),
    "1_fahrgestell_akkutraeger": (PROFIL_020, {"fahrgestell": 1, "akkutraeger": 1},
                       {"perimeters": 3, "fill_density": "60%", "fill_pattern": "gyroid",
                        "support_material": 1, "support_material_auto": 1,
                        "support_material_buildplate_only": 1, "support_material_threshold": 45}, []),
    "2_gehaeuse_schornstein": (PROFIL_020, {"gehaeuse": 1, "schornstein": 1},
                       {"perimeters": 3, "fill_density": "15%", "fill_pattern": "gyroid",
                        "support_material": 0}, []),
    "3_kleinteile": (PROFIL_015, {"rad": 5, "ritzel": 3, "motorrad": 3, "distanzhuelse": 3},
                       {"perimeters": 4, "fill_density": "100%", "fill_pattern": "rectilinear"}, []),
    "4_kupplungen": (PROFIL_020, {"kupplung": 2},
                       {"perimeters": 3, "fill_density": "100%", "fill_pattern": "rectilinear"},
                       [(4.0, "Magnete einlegen (Polung!)")]),
}

GEMEINSAM = {
    "binary_gcode": 1,
    "complete_objects": 0,
    "brim_width": 0,
}


# ------------------------------------------------------------- Profile auflösen
def ini_lesen(pfad):
    abschnitte, akt = {}, None
    for zeile in pfad.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^\[(\w+):(.+)\]\s*$", zeile)
        if m:
            akt = (m.group(1), m.group(2))
            abschnitte[akt] = {}
        elif akt and "=" in zeile and not zeile.lstrip().startswith("#"):
            k, v = zeile.split("=", 1)
            abschnitte[akt][k.strip()] = v.strip()
    return abschnitte


def aufloesen(abschnitte, art, name, tiefe=0):
    if tiefe > 20:
        raise RuntimeError("Vererbung zu tief: " + name)
    eigen = abschnitte[(art, name)]
    erg = {}
    if "inherits" in eigen and eigen["inherits"]:
        for eltern in [e.strip().strip('"') for e in eigen["inherits"].split(";")]:
            erg.update(aufloesen(abschnitte, art, eltern, tiefe + 1))
    erg.update({k: v for k, v in eigen.items() if k != "inherits"})
    return erg


def konfiguration(abschnitte, druckprofil, eigene):
    cfg = {}
    cfg.update(aufloesen(abschnitte, "printer", DRUCKER))
    cfg.update(aufloesen(abschnitte, "print", druckprofil))
    cfg.update(aufloesen(abschnitte, "filament", FILAMENT))
    for k in ("renamed_from", "compatible_printers_condition", "compatible_prints_condition",
              "compatible_printers", "compatible_prints"):
        cfg.pop(k, None)
    cfg["print_settings_id"] = druckprofil
    cfg["filament_settings_id"] = FILAMENT
    cfg["printer_settings_id"] = DRUCKER
    cfg["inherits"] = ""
    cfg.update({k: str(v) for k, v in GEMEINSAM.items()})
    cfg.update({k: str(v) for k, v in eigene.items()})
    return cfg


# ------------------------------------------------------------- STL lesen, anordnen
BETT = (250.0, 210.0)      # MK4-Druckbett
ABSTAND = 8.0


def stl_lesen(pfad):
    """ASCII-STL -> (Eckpunkte, Dreiecke), Eckpunkte zusammengefasst."""
    idx, punkte, dreiecke, akt = {}, [], [], []
    for zeile in pfad.read_text().splitlines():
        t = zeile.split()
        if t and t[0] == "vertex":
            p = tuple(round(float(x), 5) for x in t[1:4])
            if p not in idx:
                idx[p] = len(punkte)
                punkte.append(p)
            akt.append(idx[p])
            if len(akt) == 3:
                if len(set(akt)) == 3:
                    dreiecke.append(tuple(akt))
                akt = []
    # Objekt um die Mitte der Grundfläche zentrieren, Unterseite auf z = 0
    mn = [min(p[i] for p in punkte) for i in range(3)]
    mx = [max(p[i] for p in punkte) for i in range(3)]
    c = [(mn[0] + mx[0]) / 2, (mn[1] + mx[1]) / 2, mn[2]]
    punkte = [(p[0] - c[0], p[1] - c[1], p[2] - c[2]) for p in punkte]
    return punkte, dreiecke, (mx[0] - mn[0], mx[1] - mn[1])


def anordnen(groessen):
    """Einfache Regal-Packung, Ergebnis mittig auf dem Bett. Liefert Mittelpunkte."""
    reihen, x, y, h, pos = [], 0.0, 0.0, 0.0, []
    reihenfolge = sorted(range(len(groessen)), key=lambda i: -groessen[i][1])
    for i in reihenfolge:
        w, d = groessen[i]
        if x > 0 and x + w > BETT[0] - 10:
            x, y, h = 0.0, y + h + ABSTAND, 0.0
        pos.append((i, x + w / 2, y + d / 2))
        x += w + ABSTAND
        h = max(h, d)
    breite = max(p[1] + groessen[p[0]][0] / 2 for p in pos)
    tiefe = y + h
    if breite > BETT[0] or tiefe > BETT[1]:
        raise SystemExit(f"Teile passen nicht aufs Bett ({breite:.0f} x {tiefe:.0f} mm)")
    dx, dy = (BETT[0] - breite) / 2, (BETT[1] - tiefe) / 2
    erg = [None] * len(groessen)
    for i, px, py in pos:
        erg[i] = (px + dx, py + dy)
    return erg


def dmf_schreiben(ziel, teile_liste, cfg, pausen):
    """Schreibt ein PrusaSlicer-3MF-Projekt. teile_liste = [(name, stl_pfad)]."""
    meshes = {}
    for _, pfad in teile_liste:
        if pfad not in meshes:
            meshes[pfad] = stl_lesen(pfad)
    pos = anordnen([meshes[p][2] for _, p in teile_liste])

    objekte, items, modelcfg = [], [], []
    for n, ((name, pfad), (px, py)) in enumerate(zip(teile_liste, pos), start=1):
        punkte, dreiecke, _ = meshes[pfad]
        v = "".join(f'<vertex x="{a:.5f}" y="{b:.5f}" z="{c:.5f}"/>' for a, b, c in punkte)
        t = "".join(f'<triangle v1="{a}" v2="{b}" v3="{c}"/>' for a, b, c in dreiecke)
        objekte.append(f'<object id="{n}" type="model"><mesh><vertices>{v}</vertices>'
                       f'<triangles>{t}</triangles></mesh></object>')
        items.append(f'<item objectid="{n}" transform="1 0 0 0 1 0 0 0 1 {px:.4f} {py:.4f} 0" printable="1"/>')
        modelcfg.append(
            f' <object id="{n}" instances_count="1">\n'
            f'  <metadata type="object" key="name" value="{name}"/>\n'
            f'  <volume firstid="0" lastid="{len(dreiecke) - 1}">\n'
            f'   <metadata type="volume" key="name" value="{name}"/>\n'
            f'   <metadata type="volume" key="volume_type" value="ModelPart"/>\n'
            f'   <metadata type="volume" key="matrix" value="1 0 0 0 0 1 0 0 0 0 1 0 0 0 0 1"/>\n'
            f'   <mesh edges_fixed="0" degenerate_facets="0" facets_removed="0" facets_reversed="0" backwards_edges="0"/>\n'
            f'  </volume>\n </object>\n')

    model = ('<?xml version="1.0" encoding="UTF-8"?>\n'
             '<model unit="millimeter" xml:lang="en-US" '
             'xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02" '
             'xmlns:slic3rpe="http://schemas.slic3r.org/3mf/2017/06">\n'
             '<metadata name="slic3rpe:Version3mf">1</metadata>\n'
             '<metadata name="Application">Brio-E-Lok tools/prusa_projekte.py</metadata>\n'
             f'<resources>{"".join(objekte)}</resources>\n<build>{"".join(items)}</build>\n</model>\n')
    content = ('<?xml version="1.0" encoding="UTF-8"?>\n'
               '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
               '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
               '<Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/>'
               '</Types>\n')
    rels = ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
            '<Relationship Target="/3D/3dmodel.model" Id="rel-1" '
            'Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/></Relationships>\n')
    konf = "; generated by PrusaSlicer 2.7.2 (Brio-E-Lok)\n\n" + \
        "".join(f"; {k} = {v}\n" for k, v in sorted(cfg.items()))
    with zipfile.ZipFile(ziel, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("[Content_Types].xml", content)
        z.writestr("_rels/.rels", rels)
        z.writestr("3D/3dmodel.model", model)
        z.writestr("Metadata/Slic3r_PE.config", konf)
        z.writestr("Metadata/Slic3r_PE_model.config",
                   '<?xml version="1.0" encoding="UTF-8"?>\n<config>\n' + "".join(modelcfg) + "</config>\n")
        if pausen:
            codes = "".join(
                f'<code print_z="{zz:g}" type="1" extruder="1" color="" extra="{text}" gcode="M601"/>\n'
                for zz, text in pausen)
            z.writestr("Metadata/Prusa_Slicer_custom_gcode_per_print_z.xml",
                       '<?xml version="1.0" encoding="utf-8"?>\n<custom_gcodes_per_print_z>\n'
                       f'{codes}<mode value="SingleExtruder"/>\n</custom_gcodes_per_print_z>\n')


def slicer(*args):
    r = subprocess.run(["prusa-slicer", *map(str, args)], capture_output=True, text=True)
    if r.returncode != 0:
        print(r.stdout[-2000:], r.stderr[-2000:], file=sys.stderr)
        raise SystemExit(f"prusa-slicer fehlgeschlagen: {' '.join(map(str, args))}")
    return r.stdout + r.stderr


def main():
    if not shutil.which("prusa-slicer"):
        raise SystemExit("prusa-slicer nicht gefunden (z. B. apt install prusa-slicer)")
    abschnitte = ini_lesen(INI)
    (AUS / "gcode").mkdir(parents=True, exist_ok=True)
    for name, (profil, teile, eigene, pausen) in PLATTEN.items():
        cfg = konfiguration(abschnitte, profil, eigene)
        liste = []
        for t, n in teile.items():
            for k in range(n):
                liste.append((f"{t}_{k + 1}" if n > 1 else t, STL / f"{t}.stl"))
        dmf = AUS / f"{name}.3mf"
        dmf_schreiben(dmf, liste, cfg, pausen)
        gc = AUS / "gcode" / f"{name}_MK4IS_PETG.bgcode"
        slicer("--dont-arrange", "--export-gcode", "--output", gc, dmf)
        print(f"{name}: {dmf.relative_to(ROOT)}, {gc.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
