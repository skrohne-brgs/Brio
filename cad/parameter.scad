// =====================================================================
//  Brio-kompatible E-Lok  –  zentrale Parameter
//  Alle Maße in mm.
//
//  Koordinatensystem (gilt für ALLE Dateien):
//    x = Fahrtrichtung (vorne = +x)
//    y = quer          (rechts in Fahrtrichtung = -y, links = +y)
//    z = oben,  z = 0  ist die Oberkante der Holzschiene
// =====================================================================

$fn = 64;

// ---------------------------------------------------------------------
// 1) Schiene  –  an Original-Brio-Schienen gemessen
// ---------------------------------------------------------------------
spur_innen     = 20;    // Abstand der Rillen-Innenkanten
spur_aussen    = 32;    // Abstand der Rillen-Außenkanten
rille_tiefe    = 3;     // Tiefe einer Rille (Rad läuft auf dem Rillengrund)
rille_breite   = (spur_aussen - spur_innen)/2;   // 6
spur_mitte     = (spur_aussen + spur_innen)/2;   // 26 = Abstand Rillenmitte – Rillenmitte
schiene_breite = 40;

// ---------------------------------------------------------------------
// 2) Räder (Laufrad mit O-Ring als Gummireifen)
// ---------------------------------------------------------------------
rad_d          = 22;    // wirksamer Laufdurchmesser inkl. O-Ring
rad_b          = 4.0;   // Radbreite (Rille 6 mm -> 1 mm Spiel je Seite, wichtig für Kurven)
oring_schnur   = 1.5;   // O-Ring-Schnurstärke (O-Ring 18 x 1,5 NBR)
oring_nut_tief = 1.0;   // Nuttiefe; O-Ring steht 0,5 mm über
rad_kern_d     = rad_d - 2*(oring_schnur - oring_nut_tief);   // 21
nut_grund_d    = rad_d - 2*oring_schnur;                      // 19
rad_nabe_d     = 7;     // Nabe innen
rad_nabe_l     = 2;     // Nabe ragt nach innen
y_rad          = spur_mitte/2;          // Radmitte quer
y_rad_innen    = y_rad - rad_b/2;       // 11
y_rad_aussen   = y_rad + rad_b/2;       // 15

// ---------------------------------------------------------------------
// 3) Achsen, Lager, Radstand
// ---------------------------------------------------------------------
achse_d        = 3;     // Silberstahl 3 mm (h9)
z_achse        = rad_d/2 - rille_tiefe;  // 8 mm über Schienenoberkante
radstand       = 34;    // klein halten -> enge Brio-Kurven! (siehe tools/auslegung.py)
x_achse        = radstand/2;             // Achsen bei x = +-17
lager_d        = 6;     // Kugellager MR63ZZ  3 x 6 x 2,5
lager_b        = 2.5;
press          = 0.10;  // Übermaß für Presssitz (Drucker-abhängig!)
spiel          = 0.25;  // allgemeines Spiel für lose Passungen

// ---------------------------------------------------------------------
// 4) Motor N20 (Getriebemotor 6 V, 300 U/min, 3-mm-D-Welle)
// ---------------------------------------------------------------------
n20_b          = 12;    // Breite (liegt in x)
n20_h          = 10;    // Höhe   (liegt in z, Abflachungen oben/unten)
n20_getr_l     = 9;     // Getriebelänge (je nach Untersetzung 9-10 mm!)
n20_mot_l      = 15;    // Motorlänge
n20_kappe_l    = 1.5;   // Kappe mit Lötfahnen
n20_welle_l    = 10;
n20_welle_d    = 3;
n20_welle_flach= 2.5;   // Maß über Abflachung (D-Welle)
n20_l          = n20_getr_l + n20_mot_l;  // 24 (ohne Kappe)

// ---------------------------------------------------------------------
// 5) Zahnräder (Stirnräder, Modul 1, 20° Eingriffswinkel)
//    Motor-Rad z=24 treibt Achs-Rad z=10 -> Übersetzung ins Schnelle 2,4
// ---------------------------------------------------------------------
modul          = 1.0;
z_ritzel       = 10;    // auf der Achse
z_motorrad     = 24;    // auf der Motorwelle
zahn_b         = 4;     // Zahnbreite
flanken_spiel  = 0.15;  // zusätzlicher Achsabstand
achsabstand    = modul*(z_ritzel + z_motorrad)/2 + flanken_spiel; // 17.15
z_motor        = z_achse + achsabstand;      // Motormitte 25.15 über Schiene

// Lage quer (alles aus der Spurweite abgeleitet):
//   Rad | 0,5 Nabe | Zahnrad 4 | 0,8 Nase + 0,2 Spiel | Lager in der Wand
y_zahn_innen   = y_rad_aussen + 0.5;           // 15.5
y_zahn_aussen  = y_zahn_innen + zahn_b;        // 19.5
y_wand_innen   = y_zahn_aussen + 1.0;          // 20.5  Innenseite Seitenwand unten (Lagersitz)
y_getr_flansch = y_zahn_innen - 3 - 2;         // 10.5  Getriebe-Stirnseite (2 mm Luft zur Zahnradnabe)

// ---------------------------------------------------------------------
// 6) Fahrgestell / Gehäuse
// ---------------------------------------------------------------------
lok_l          = 120;   // Länge ohne Kupplungen
wand_unten     = 3.5;   // Seitenwand im Lagerbereich (Lagersitz 2,5 + 1 mm)
lok_b          = 2*(y_wand_innen + wand_unten);   // 48 Breite
boden_z        = 2;     // Bodenfreiheit über Schienenoberkante
boden_d        = 2;     // Bodenstärke
wand_oben      = 2;     // Seitenwand oberhalb z_wandstufe
z_wandstufe    = 16;
stirnwand      = 2.5;
z_fg_oben      = z_motor + n20_h/2 - 0.15;   // Oberkante Fahrgestell ~ 30
rampe_x        = 30;    // ab hier steigt der Boden zu den Enden an
rampe_steig    = 0.2;   // 20 % -> Ende 6 mm höher (Rampenübergänge!)

// Ballastfach in der Mitte (zwischen den Achsen)
ballast_x      = x_achse - 12.5 - 1.2;      // Innenseite der Trennwand (3.3); Wand endet am Radausschnitt -> keine Stützen
ballast_h      = 17.5;  // Oberkante Trennwände (Motorzahnrad läuft darüber)

// Akkuträger-Platte
platte_d       = 2;
z_platte_oben  = z_fg_oben + platte_d;

// 18650-Halter (1 Zelle, z. B. Keystone 1042 oder China-Halter mit Lötfahnen)
halter_l       = 78;
halter_b       = 21;
halter_h       = 19;

// Schrauben M2 (Gehäuse + Platte + Fahrgestell in einem Rutsch)
schraube_d     = 2.2;   // Durchgang
kern_d         = 1.6;   // Kernloch für M2 in Kunststoff
schraub_pos    = [[ 54,  21], [ 54, -21], [-58,  19], [-58, -19]];

// Kupplung (Neodym-Scheibenmagnet 10 x 3 mm)
magnet_d       = 10;
magnet_h       = 3;
magnet_haut    = 0.6;   // Deckschicht vor dem Magneten (3 Schichten à 0,2 mm)
kupplung_z     = 14;    // Magnetmitte über Schiene – an Brio-Wagen nachmessen!
kupplung_l     = 12;    // Arm ragt so weit über die Stirnwand
kopf_d         = 13;

// Gehäuse
kessel_r       = 17;    // Kesselradius
z_umlauf       = z_platte_oben + 9;   // Oberkante "Umlauf" (Trittblech)
z_kessel       = z_umlauf + 1;        // Kesselmitte
fh_x0          = -55;   // Führerhaus von x = fh_x0 ...
fh_x1          = -20;   //            ... bis x = fh_x1
fh_hoehe       = 66;    // Dachunterkante über Schiene
schornstein_x  = 48;
poti_gewinde_d = 7.4;   // Loch für Poti-Gewinde M7

// USB-C-Öffnung (Lademodul TP4056 Typ C), rechte Seite hinten
usb_x          = -42;
usb_z          = 10.5;
usb_b          = 11;
usb_h          = 6;

// Schiebeschalter in der hinteren Stirnwand
schalter_pos   = [[  9, 23], [ -9, 23]];   // [y, z]  (links: Hauptschalter, rechts: Fahrtrichtung)
schalter_loch  = [7, 3.5];                 // Öffnung [y, z]
