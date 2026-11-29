# Druckeinstellungen

**Material: PETG.** Es ist zäher als PLA, bricht nicht splitternd und verträgt ein Auto im Sommer. Die Räder gehen auch in PLA.

| Teil | Schicht | Wände | Füllung | Stützen | Lage auf dem Bett |
|---|---|---|---|---|---|
| Fahrgestell | 0,2 mm | 3 | **60–100 %** (mehr Gewicht unten = mehr Zugkraft) | **nur unter den beiden Bodenschrägen** (Support-Enforcer) | Boden unten |
| Akkuträger | 0,2 mm | 3 | 40 % | nein | Platte unten, Rippen oben (STL ist schon gedreht) |
| Gehäuse | 0,2 mm | 3 | 15 % | **nein** (Kessel innen tropfenförmig, Dach ist eine Brücke von 40 mm) | offen nach unten |
| Rad | 0,12–0,16 mm | 4 | 100 % | nein | Außenseite unten |
| Ritzel, Motorrad | **0,12 mm** | 4 | 100 % | nein | Nabe unten |
| Distanzhülse | 0,12 mm | – | 100 % | nein | wie STL |
| Kupplung | 0,2 mm | 3 | 100 % | nein | Magnetseite unten, **Druckpause!** |
| Schornstein | 0,2 mm | 3 | 30 % | nein | Krone unten |

## Magnet einschließen (Kupplung)

Der Magnet wird beim Drucken **eingeschlossen**, damit ihn kein Kind herauspulen kann.

1. Im Slicer (PrusaSlicer, OrcaSlicer, Cura) eine **Pause bei Z = 3,8 mm** einfügen, also vor der ersten Schicht, die den Hohlraum schließt.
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
