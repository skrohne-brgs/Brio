# Brio-kompatible E-Lok „Kraftpaket“

Selbstgebaute Akku-Lok für Holzeisenbahnen im Brio-Format. Sie hat ein 3D-gedrucktes Gehäuse, Allradantrieb mit zwei N20-Getriebemotoren, einen 18650-Akku mit USB-C-Ladebuchse, einen Fahrtrichtungsschalter und einen Drehregler im Schornstein.

![Baugruppe](bilder/baugruppe.png)

| Eigenschaft | Wert |
|---|---|
| Geschwindigkeit | stufenlos 0 … ca. 0,8 m/s, Ziel **0,5 m/s** (deutlich schneller als handelsübliche Batterieloks) |
| Zugkraft | ca. 1,1 N, begrenzt durch die Haftung der Räder (die Motoren könnten 4 N) |
| Zuglast | 10 Wagen mühelos in der Ebene; ca. 13 Wagen auf einer 10-%-Rampe |
| Antrieb | 2 × N20 6 V 300 U/min, je Achse ein Motor, Stirnradstufe z24 → z10 |
| Energie | 1 × 18650 Li-Ion (2500 mAh), Laden per USB-C, ca. 6–8 h Fahrzeit |
| Bedienung | Hauptschalter, Schalter vor/zurück, Drehknopf (Schornstein) für die Geschwindigkeit |
| Maße | 120 × 48 × 75 mm (ohne Kupplungen), Masse ca. 235 g, Radstand 34 mm |
| Kosten | ca. 40 € Material (siehe Stückliste) |

## Ordner

| Pfad | Inhalt |
|---|---|
| `cad/parameter.scad` | **Alle Maße zentral**: Schiene, Räder, Motor, Toleranzen |
| `cad/lok.scad` | Parametrisches OpenSCAD-Modell aller Druckteile und der Baugruppe |
| `cad/zahnrad_lib.scad` | Evolventen-Zahnräder |
| `stl/` | Fertige Druckdateien in Druckorientierung |
| `prusa/` | **Fertige PrusaSlicer-Projekte (.3mf) für MK4/MK4S mit PETG**, dazu G-Code für den MK4 (siehe [docs/druck.md](docs/druck.md)) |
| `bilder/` | Vorschaubilder und Kennlinie |
| `tools/auslegung.py` | Physikalische Auslegung (Drehzahl, Zugkraft, Haftung, Kippen, Kurven, Laufzeit) |
| `tools/export.sh` | Erzeugt alle STL- und Bilddateien nach Parameteränderungen neu |
| `tools/prusa_projekte.py` | Erzeugt die PrusaSlicer-Projekte und den G-Code neu |
| `docs/` | Stückliste, Schaltplan, Druck, Montage, Berechnung, Sicherheit |
| `handbuch.pdf` | **Alle Dokumente als ein druckbares A4-Handbuch** (erzeugt mit `tools/handbuch_pdf.py`) |

## So gehst du vor

1. **Kupplungshöhe nachmessen**: Die Schienenmaße sind an Original-Brio-Schienen gemessen und eingetragen: Rillen-Innenkanten 20 mm, Außenkanten 32 mm auseinander, also 6 mm breite Rillen mit 26 mm Mittenabstand, 3 mm tief. Offen ist nur noch die Höhe der Magnetmitte an einem Brio-Wagen (angenommen: 14 mm, `kupplung_z`). Nach jeder Änderung in `cad/parameter.scad` erzeugst du die Dateien mit `tools/export.sh` neu.
2. **Teile bestellen**: [docs/stueckliste.md](docs/stueckliste.md)
3. **Drucken**: [docs/druck.md](docs/druck.md). Zuerst ein Ritzel und ein Rad drucken und die Passung auf der Achse testen.
4. **Elektronik verdrahten**: [docs/schaltplan.md](docs/schaltplan.md)
5. **Zusammenbauen und in Betrieb nehmen**: [docs/montage.md](docs/montage.md)
6. **Sicherheit** (Kinder, Magnete, Li-Ion-Akku): [docs/sicherheit.md](docs/sicherheit.md)

Die Physik hinter der Auslegung steht in [docs/berechnung.md](docs/berechnung.md).

![Schnitt](bilder/schnitt.png)

## Bekannte Unsicherheiten

- **Schienenmaße**: an Brio-Schienen gemessen (innen 20, außen 32, Tiefe 3 mm). Schienen anderer Hersteller wie IKEA Lillabo oder Bigjigs können leicht abweichen.
- **Breite**: Durch den Rillenabstand von 26 mm liegen die Zahnräder außerhalb der Räder. Die Lok ist deshalb 48 mm breit und steht 4 mm je Seite über die 40 mm breite Schiene über.
- **Kurze Kurve E1** (ca. 90 mm Innenradius): Nach der bewusst strengen Rechnung ist der Schräglauf der starren Achsen knapp. Die große Kurve E ist unkritisch. Falls die Lok in E1 hakt, `radstand` verkleinern oder `rad_d` auf 20 mm reduzieren.
- **Motordaten**: Günstige N20-Motoren streuen stark. Die Geschwindigkeit stellst du ohnehin mit dem Drehknopf ein.

---
BRIO ist eine Marke der BRIO AB. Dieses private Bastelprojekt steht in keiner Verbindung zu BRIO.
