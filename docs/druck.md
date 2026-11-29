# Druckeinstellungen

## Fertige Projekte für den Original Prusa MK4 / MK4S

Im Ordner `prusa/` liegen fünf fertig angeordnete PrusaSlicer-Projekte. Sie enthalten das Profil **Prusament PETG**, alle Einstellungen aus der Tabelle unten und die Druckpause für die Magnete:

| Projekt | Inhalt | Schicht | Zeit* | Filament* |
|---|---|---|---|---|
| `0_passungstest.3mf` | 1 Rad, 1 Ritzel, 1 Motorrad, 1 Distanzhülse – **zuerst drucken** und auf Achse/Welle testen | 0,15 mm | 23 min | 4 g |
| `1_fahrgestell_akkutraeger.3mf` | Fahrgestell (60 % Gyroid, Stützen nur unter den Bodenschrägen) + Akkuträger | 0,20 mm | 3 h 50 min | 63 g |
| `2_gehaeuse_schornstein.3mf` | Gehäuse + Schornstein, ohne Stützen – **Farbe nach Wahl** | 0,20 mm | 2 h 00 min | 33 g |
| `3_kleinteile.3mf` | 5 Räder, 3 Ritzel, 3 Motorräder, 3 Distanzhülsen (je 1 Ersatz) | 0,15 mm | 1 h 20 min | 16 g |
| `4_kupplungen.3mf` | 2 Kupplungen, **Druckpause bei 4,0 mm** zum Einlegen der Magnete | 0,20 mm | 18 min | 3 g |

\* berechnet mit PrusaSlicer für den MK4 (Input Shaper)

**So druckst du:**

1. Projekt in **PrusaSlicer** öffnen (Datei → Projekt öffnen). Fragt PrusaSlicer nach geänderten Einstellungen, „Projekt-Einstellungen übernehmen“ wählen.
2. Oben rechts den **eigenen Drucker** wählen (*Original Prusa MK4* oder *MK4S*, 0,4-mm-Düse) und das Filament prüfen. Die Einstellungen aus dem Projekt bleiben dabei erhalten: Infill, Wände, Stützen und Pause.
3. Slicen und per USB-Stick oder PrusaConnect drucken.

Zusätzlich liegt in `prusa/gcode/` fertiger G-Code (`.bgcode`) für den **MK4 mit Input Shaper**. Er wurde mit PrusaSlicer 2.7.2 erzeugt, dessen Profile den MK4S noch nicht kennen. **Für den MK4S bitte die 3MF-Projekte neu slicen.** Der MK4S meldet beim MK4-G-Code eine Warnung zum falschen Druckermodell, außerdem wären Lüfter- und Geschwindigkeitswerte nicht auf ihn abgestimmt. Neu erzeugen lassen sich alle Dateien mit `python3 tools/prusa_projekte.py`.

**Tipp für PETG auf dem MK4:** Auf dem glatten PEI-Blech haftet PETG manchmal zu gut. Nimm das **texturierte Blech** oder trage auf das glatte Blech vorher Trennmittel (Klebestift) auf.

## Allgemeine Einstellungen

**Material: PETG.** Es ist zäher als PLA, bricht nicht splitternd und verträgt ein Auto im Sommer. Die Räder gehen auch in PLA.

| Teil | Schicht | Wände | Füllung | Stützen | Lage auf dem Bett |
|---|---|---|---|---|---|
| Fahrgestell | 0,2 mm | 3 | **60–100 %** (mehr Gewicht unten = mehr Zugkraft) | **nur unter den beiden Bodenschrägen** (automatisch, „nur vom Druckbett“) | Boden unten |
| Akkuträger | 0,2 mm | 3 | 40–60 % | nein | Platte unten, Rippen oben (STL ist schon gedreht) |
| Gehäuse | 0,2 mm | 3 | 15 % | **nein** (Kessel innen tropfenförmig, Dach ist eine Brücke von 40 mm) | offen nach unten |
| Rad | 0,12–0,16 mm | 4 | 100 % | nein | Außenseite unten |
| Ritzel, Motorrad | **0,12 mm** | 4 | 100 % | nein | Nabe unten |
| Distanzhülse | 0,12 mm | – | 100 % | nein | wie STL |
| Kupplung | 0,2 mm | 3 | 100 % | nein | Magnetseite unten, **Druckpause!** |
| Schornstein | 0,2 mm | 3 | 30 % | nein | Krone unten |

## Magnet einschließen (Kupplung)

Der Magnet wird beim Drucken **eingeschlossen**, damit ihn kein Kind herauspulen kann.

1. Im Slicer eine **Pause vor der Schicht bei Z = 4,0 mm** einfügen (bei 0,2-mm-Schichten). Dann ist die Schicht bis 3,8 mm fertig und der Hohlraum noch offen. In PrusaSlicer heißt das: den Schieberegler auf 4,00 stellen und über das Plus-Symbol „Druckpause einfügen“ wählen. Im fertigen Projekt `prusa/4_kupplungen.3mf` ist die Pause schon eingetragen.
2. Wenn der Drucker pausiert, den Magneten in die Tasche legen. **Polung beachten** (siehe [montage.md](montage.md), Schritt 9) und mit einem Tropfen Sekundenkleber fixieren.
3. Druck fortsetzen. Die Düse darf den Magneten nicht berühren: Er liegt 0,2 mm unter der Schichtoberfläche.

Tipp: Lege die Magnete vorher auf eine Stahlunterlage (z. B. eine Schraube), die Stahlteile des Druckers ziehen sie sonst an.

## Passungen testen

Drucker unterscheiden sich um ±0,1 mm. Bevor du alles druckst:

1. **Ein Ritzel und ein Rad drucken** und auf die 3-mm-Achse schieben. Ziel ist ein **Presssitz**, der sich mit kräftigem Daumendruck oder einem leichten Schraubstock aufschieben lässt.
   - Zu stramm: Bohrung mit einem 2,9- oder 3,0-mm-Bohrer von Hand aufreiben.
   - Zu locker: in `parameter.scad` den Wert `press` erhöhen (z. B. 0,15) oder später mit Fügekleber sichern.
2. **Motorrad** auf die N20-Welle. Ziel ist ein Schiebesitz, gesichert mit Sekundenkleber.
3. **Kugellager** in den Lagersitz des Fahrgestells. Es sollte sich gerade so einpressen lassen. Ist der Sitz zu weit, mit einem Tropfen Sekundenkleber fixieren. Ist er zu eng, `lager_d` in `parameter.scad` um 0,05 mm vergrößern.

## Bodenschrägen

Die Enden des Fahrgestells steigen um 20 % an, damit die lange Lok in Rampen-Übergängen nicht aufsetzt. Diese flachen Überhänge brauchen beim Drucken Stützen. Am einfachsten setzt du im Slicer „Support nur auf Druckbett“ und schränkst sie mit Support-Blockern auf die beiden Enden ein.
