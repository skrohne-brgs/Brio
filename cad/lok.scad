// =====================================================================
//  Brio-kompatible E-Lok mit 2 x N20 (Allrad), 18650-Akku, USB-C
//  Einzelteil wählen:  openscad -D 'teil="rad"' -o rad.stl lok.scad
//  teil = "baugruppe" | "fahrgestell" | "akkutraeger" | "gehaeuse" |
//         "rad" | "ritzel" | "motorrad" | "distanzhuelse" |
//         "kupplung" | "schornstein"
// =====================================================================
include <parameter.scad>
use <zahnrad_lib.scad>

teil = "baugruppe";

if      (teil == "baugruppe")     baugruppe();
else if (teil == "schnitt")       intersection() { baugruppe(); translate([-100, -100, -10]) cube([200, 100 + y_rad, 100]); }
else if (teil == "antrieb")       antrieb_einbau();
else if (teil == "fahrgestell")   fahrgestell();
else if (teil == "akkutraeger")   translate([0, 0, z_platte_oben]) mirror([0, 0, 1]) akkutraeger();
else if (teil == "gehaeuse")      translate([0, 0, -z_platte_oben]) gehaeuse();
else if (teil == "rad")           rad();
else if (teil == "ritzel")        ritzel();
else if (teil == "motorrad")      motorrad();
else if (teil == "distanzhuelse") translate([0, 0, hulse_l]) mirror([0, 0, 1]) distanzhuelse();
else if (teil == "kupplung")      kupplung();
else if (teil == "schornstein")   schornstein();

// ---------------------------------------------------------------------
//  Kleinteile (in Druckorientierung modelliert)
// ---------------------------------------------------------------------

// Laufrad: z = 0 ist die Außenseite, Nabe zeigt nach innen (+z)
module rad() {
    difference() {
        union() {
            cylinder(d = rad_kern_d, h = rad_b);
            translate([0, 0, rad_b - 0.01]) cylinder(d = rad_nabe_d, h = rad_nabe_l);
        }
        // Nut für den O-Ring (Gummireifen)
        translate([0, 0, rad_b/2 - (oring_schnur + 0.1)/2])
            difference() {
                cylinder(d = rad_kern_d + 1, h = oring_schnur + 0.1);
                translate([0, 0, -1]) cylinder(d = nut_grund_d, h = 5);
            }
        // Achsbohrung (Presssitz)
        translate([0, 0, -1]) cylinder(d = achse_d - press, h = 20, $fn = 32);
        // Zierring außen
        translate([0, 0, -0.01]) difference() { cylinder(d = 16, h = 0.6); cylinder(d = 8, h = 1); }
    }
}

// Achs-Ritzel z = 10: Nabe zum Rad, Zähne, Nase zum Lager-Innenring
ritzel_nabe = y_zahn_innen - y_rad_aussen;   // 1,0
module ritzel() {
    difference() {
        union() {
            cylinder(d = rad_nabe_d, h = ritzel_nabe + 0.01);
            translate([0, 0, ritzel_nabe]) zahnrad(z_ritzel, modul, zahn_b);
            translate([0, 0, ritzel_nabe + zahn_b - 0.01]) cylinder(d = 3.9, h = 0.81);
        }
        translate([0, 0, -1]) cylinder(d = achse_d - press, h = 20, $fn = 32);
    }
}

// Motor-Zahnrad z = 24 mit D-Bohrung für die N20-Welle
module motorrad() {
    difference() {
        union() {
            cylinder(d = 8, h = 3.01);
            translate([0, 0, 3]) zahnrad(z_motorrad, modul, zahn_b);
        }
        translate([0, 0, -1]) linear_extrude(20)
            d_bohrung_2d(n20_welle_d + 0.1, n20_welle_flach + 0.1);
    }
}

// Distanzhülse (Lager-Innenring <-> Rad) auf der Seite ohne Zahnrad
hulse_l = (lok_b/2 - wand_unten) - y_rad_aussen - 0.2;   // 5,55
module distanzhuelse() {
    difference() {
        union() {
            cylinder(d = 3.9, h = 0.61);
            translate([0, 0, 0.6]) cylinder(d = 5, h = hulse_l - 0.6);
        }
        translate([0, 0, -1]) cylinder(d = achse_d + 0.25, h = 20, $fn = 32);
    }
}

// Magnetkupplung: Magnetseite liegt auf dem Druckbett (z = 0).
// Der Magnet wird beim Drucken EINGESCHLOSSEN (Druckpause, siehe docs/druck.md)
// -> kann nicht herausfallen und verschluckt werden.
module kupplung() {
    arm_l = kupplung_l - 6;
    difference() {
        union() {
            cylinder(d = kopf_d, h = 6);
            translate([-3, -3, 5.99]) cube([6, 6, arm_l + 0.02]);
            translate([-2.85, -2.85, 6 + arm_l]) cube([5.7, 5.7, 8.5]);   // Zapfen
        }
        translate([0, 0, magnet_haut]) cylinder(d = magnet_d + 0.3, h = magnet_h + 0.15);
    }
}

// Schornstein = Drehknopf für das Poti (6-mm-Welle); Druck: Krone unten
module schornstein() {
    difference() {
        union() {
            cylinder(d = 15, h = 3);
            translate([0, 0, 3]) cylinder(d1 = 13, d2 = 11, h = 9);
        }
        translate([0, 0, 3]) cylinder(d = 6.1, h = 20, $fn = 32);
    }
}

// ---------------------------------------------------------------------
//  Fahrgestell
// ---------------------------------------------------------------------
function boden_unten(x) = boden_z + max(0, abs(x) - rampe_x)*rampe_steig;

module boden() {
    L = lok_l; xs = [-L/2, -rampe_x, rampe_x, L/2];
    rotate([90, 0, 0]) linear_extrude(height = lok_b, center = true)
        polygon(concat([for (x = xs) [x, boden_unten(x)]],
                       [for (i = [3:-1:0]) [xs[i], boden_unten(xs[i]) + boden_d]]));
}

module rampen() {
    for (m = [0, 1]) mirror([m, 0, 0])
        rotate([90, 0, 0]) linear_extrude(height = lok_b + 2, center = true)
            polygon([[rampe_x, -5], [rampe_x, boden_z],
                     [lok_l/2 + 1, boden_unten(lok_l/2 + 1)], [lok_l/2 + 1, -5]]);
}

// Halterungen für EINEN Antrieb (vorne); hinten = um 180° gedreht
module antrieb_halter() {
    xa = x_achse;
    // Mittelsäule unter dem Motor (Achse läuft frei hindurch)
    translate([xa - n20_b/2, -5, boden_z]) cube([n20_b, 10, z_motor - n20_h/2 - boden_z]);
    // Endstütze unter dem Motorende (an der Seitenwand, 45°-druckbar)
    hull() {
        translate([xa - n20_b/2, -lok_b/2, z_motor - n20_h/2 - 1.2]) cube([n20_b, lok_b/2 - 13.5, 1.2]);
        translate([xa - n20_b/2, -lok_b/2, z_wandstufe - 4]) cube([n20_b, wand_unten, 1]);
    }
}

module antrieb_aussparung() {
    xa = x_achse;
    yi = lok_b/2 - wand_unten;          // Wand-Innenseite unten (18)
    // Lagersitze (von innen eingepresst) + Achsdurchgang
    translate([xa, yi - 0.01, z_achse]) rotate([-90, 0, 0]) cylinder(d = lager_d + 0.05, h = lager_b);
    translate([xa, -yi + 0.01, z_achse]) rotate([90, 0, 0]) cylinder(d = lager_d + 0.05, h = lager_b);
    translate([xa, 0, z_achse]) rotate([90, 0, 0]) cylinder(d = 3.6, h = lok_b + 2, center = true);
    // Bohrung in der Mittelsäule
    translate([xa, 0, z_achse]) rotate([90, 0, 0]) cylinder(d = 5, h = 12, center = true);
    // Radausschnitte im Boden
    for (s = [-1, 1])
        translate([xa - 12.5, s > 0 ? y_rad_innen - 0.75 : -y_rad_aussen - 0.75, -1])
            cube([25, rad_b + 1.5, boden_z + boden_d + 1.5]);
    // Ausschnitt für das Achs-Ritzel
    translate([xa - 7.5, y_zahn_innen - 0.75, -1]) cube([15, yi - y_zahn_innen + 0.76, 6]);
}

module fahrgestell() {
    L = lok_l; B = lok_b; H = z_fg_oben;
    difference() {
        intersection() {
            union() {
                boden();
                for (s = [-1, 1]) {
                    translate([-L/2, s > 0 ? B/2 - wand_unten : -B/2, boden_z]) cube([L, wand_unten, z_wandstufe - boden_z]);
                    translate([-L/2, s > 0 ? B/2 - wand_oben  : -B/2, boden_z]) cube([L, wand_oben, H - boden_z]);
                    translate([s > 0 ? L/2 - stirnwand : -L/2, -B/2, boden_z]) cube([stirnwand, B, H - boden_z]);
                    // Dom für den Kupplungszapfen
                    translate([s > 0 ? L/2 - 9 : -L/2, -6, boden_z]) cube([9, 12, kupplung_z + 5 - boden_z]);
                    // Trennwände des Ballastfachs (Mitte, zwischen den Rädern)
                    translate([s > 0 ? ballast_x : -ballast_x - 1.2, -B/2 + 1, boden_z]) cube([1.2, B - 2, ballast_h - boden_z]);
                }
                for (p = schraub_pos) translate([p[0], p[1], boden_z]) cylinder(d = 6, h = H - boden_z);
                for (k = [0, 1]) rotate([0, 0, 180*k]) antrieb_halter();
            }
            translate([-L/2, -B/2, 0]) cube([L, B, H]);
        }
        rampen();
        for (k = [0, 1]) rotate([0, 0, 180*k]) antrieb_aussparung();
        // Kernlöcher für die M2-Schrauben
        for (p = schraub_pos) translate([p[0], p[1], boden_z + 4]) cylinder(d = kern_d, h = H);
        // Taschen für die Kupplungszapfen
        for (s = [-1, 1])
            translate([s > 0 ? L/2 - 8.8 : -L/2 - 0.1, -3.1, kupplung_z - 3.1]) cube([8.9, 6.2, 6.2]);
        // USB-C-Öffnung (linke Seite, hinten)
        translate([usb_x - usb_b/2, B/2 - wand_unten - 1, usb_z - usb_h/2]) cube([usb_b, wand_unten + 2, usb_h]);
        // Schiebeschalter in der hinteren Stirnwand
        for (p = schalter_pos)
            translate([-L/2 - 1, p[0] - schalter_loch[0]/2, p[1] - schalter_loch[1]/2])
                cube([stirnwand + 2, schalter_loch[0], schalter_loch[1]]);
    }
}

// ---------------------------------------------------------------------
//  Akkuträger-Platte (klemmt die Motoren von oben)
// ---------------------------------------------------------------------
module motor_rippen() {
    zo = z_fg_oben; xa = x_achse;
    ym = y_getr_flansch - n20_l;                       // Motorende (-16)
    for (s = [-1, 1])
        translate([xa + s*(n20_b/2 + 0.2) + (s > 0 ? 0 : -1.2), ym + 2, zo - 4]) cube([1.2, n20_l - 4, 4.01]);
    translate([xa - 5, y_getr_flansch + 0.2, zo - 2.5]) cube([10, 1.2, 2.51]);          // Anschlag Getriebe
    translate([xa - 5, ym - n20_kappe_l - 1.4, zo - 3]) cube([10, 1.2, 3.01]);         // Anschlag Kappe
}

module akkutraeger() {
    difference() {
        union() {
            translate([-lok_l/2, -lok_b/2, z_fg_oben]) cube([lok_l, lok_b, platte_d]);
            for (k = [0, 1]) rotate([0, 0, 180*k]) motor_rippen();
        }
        for (p = schraub_pos) translate([p[0], p[1], 0]) cylinder(d = schraube_d + 0.2, h = 100);
        for (k = [0, 1]) rotate([0, 0, 180*k])
            translate([x_achse - 14, y_zahn_innen - 0.5, 0]) cube([28, zahn_b + 1, 100]);   // Zahnrad-Schlitz
        for (s = [-1, 1]) translate([s*46 - 5, -4, 0]) cube([10, 8, 100]);                    // Kabel
    }
}

// ---------------------------------------------------------------------
//  Gehäuse (Kessel + Führerhaus), offen nach unten
// ---------------------------------------------------------------------
module gehaeuse_aussen() {
    zp = z_platte_oben; zu = z_umlauf; zk = z_kessel;
    translate([-lok_l/2, -lok_b/2, zp]) cube([lok_l, lok_b, zu - zp]);                       // Umlauf
    translate([fh_x1 - 1, 0, zk]) rotate([0, 90, 0]) cylinder(r = kessel_r, h = lok_l/2 - 2 - fh_x1 + 1);
    for (x = [2, 28]) translate([x, 0, zk]) rotate([0, 90, 0]) cylinder(r = kessel_r + 0.6, h = 1.6); // Kesselbänder
    translate([lok_l/2 - 2 - 0.01, 0, zk]) rotate([0, 90, 0]) cylinder(d = 24, h = 1);         // Rauchkammertür
    translate([fh_x0, -lok_b/2, zp]) cube([fh_x1 - fh_x0, lok_b, fh_hoehe - zp]);            // Führerhaus
    translate([fh_x0 - 2, -lok_b/2 - 1, fh_hoehe]) hull() {                                   // Dach
        cube([fh_x1 - fh_x0 + 4, lok_b + 2, 1.5]);
        translate([0, 8, 0]) cube([fh_x1 - fh_x0 + 4, lok_b + 2 - 16, 3.5]);
    }
    translate([8, 0, zk + kessel_r - 3]) { cylinder(d = 12, h = 6); translate([0, 0, 6]) scale([1, 1, 0.5]) sphere(d = 12); } // Dampfdom
    translate([schornstein_x, 0, zk + kessel_r - 3]) cylinder(d = 12, h = 4);                // Poti-Sockel
}

module gehaeuse_innen() {
    zp = z_platte_oben; zu = z_umlauf; zk = z_kessel; w = 2;
    ri = kessel_r - 1.5;
    translate([-lok_l/2 + w, -lok_b/2 + w, zp - 1]) cube([lok_l - 2*w, lok_b - 2*w, zu - w - zp + 1]);
    // Kessel innen tropfenförmig -> stützenfrei druckbar, flache Decke unter dem Poti
    translate([fh_x0 + w, 0, zk]) rotate([0, 90, 0]) linear_extrude(lok_l/2 - w - (fh_x0 + w))
        intersection() {
            hull() { circle(r = ri); translate([-ri*sqrt(2), 0]) circle(r = 0.01); }
            translate([-ri, -50]) square([100, 100]);
        }
    translate([fh_x0 + w, -lok_b/2 + w, zp - 1]) cube([fh_x1 - fh_x0 - 2*w, lok_b - 2*w, fh_hoehe - zp + 1]);
}

module gehaeuse() {
    zp = z_platte_oben; zu = z_umlauf; zk = z_kessel;
    intersection() {
        difference() {
            union() {
                difference() { gehaeuse_aussen(); gehaeuse_innen(); }
                for (p = schraub_pos) translate([p[0], p[1], zp]) cylinder(d = 5.5, h = zu - zp);
            }
            for (p = schraub_pos) {
                translate([p[0], p[1], zp - 1]) cylinder(d = schraube_d, h = 50);
                translate([p[0], p[1], zu - 1.5]) cylinder(d = 4.2, h = 10);          // Senkung Kopf
            }
            translate([schornstein_x, 0, zk]) cylinder(d = poti_gewinde_d, h = 40);   // Poti-Gewinde
            // Fenster (nur 1 mm tief, nicht durchgehend -> Akku unerreichbar)
            for (s = [-1, 1]) translate([fh_x0 + 6, s > 0 ? lok_b/2 - 1 : -lok_b/2 - 1, 50])
                cube([fh_x1 - fh_x0 - 12, 2, 12]);
            for (s = [-1, 1]) translate([fh_x1 - 1, s > 0 ? 9 : -20, 56]) cube([2, 11, 7]);
        }
        translate([-100, -100, zp]) cube([200, 200, 100]);
    }
}

// ---------------------------------------------------------------------
//  Zukaufteile als Platzhalter (nur zur Kontrolle der Baugruppe)
// ---------------------------------------------------------------------
module n20_dummy() {   // Getriebe-Stirnseite bei y = y_getr_flansch, Welle zeigt nach +y
    yf = y_getr_flansch;
    color("Gold")  translate([-n20_b/2, yf - n20_getr_l, -n20_h/2]) cube([n20_b, n20_getr_l, n20_h]);
    color("Silver") translate([0, yf - n20_getr_l, 0]) rotate([90, 0, 0])
        intersection() { cylinder(d = n20_b, h = n20_mot_l); translate([-10, -n20_h/2, 0]) cube([20, n20_h, 20]); }
    color("Black") translate([-5, yf - n20_l - n20_kappe_l, -4]) cube([10, n20_kappe_l, 8]);
    color("Silver") translate([0, yf, 0]) rotate([-90, 0, 0]) cylinder(d = n20_welle_d, h = n20_welle_l);
}

module antrieb_einbau() {
    xa = x_achse; yi = lok_b/2 - wand_unten;
    color("Silver") translate([xa, 0, z_achse]) rotate([90, 0, 0]) cylinder(d = achse_d, h = lok_b - 0.5, center = true);
    color("BurlyWood") {
        translate([xa,  y_rad_aussen, z_achse]) rotate([ 90, 0, 0]) rad();
        translate([xa, -y_rad_aussen, z_achse]) rotate([-90, 0, 0]) rad();
    }
    color("Black") for (s = [-1, 1]) translate([xa, s*y_rad, z_achse]) rotate([90, 0, 0])
        rotate_extrude($fn = 48) translate([nut_grund_d/2 + oring_schnur/2, 0]) circle(d = oring_schnur, $fn = 16);
    color("OrangeRed") translate([xa, y_rad_aussen, z_achse]) rotate([-90, 0, 0]) ritzel();
    color("OrangeRed") translate([xa, -yi, z_achse]) rotate([-90, 0, 0]) distanzhuelse();
    color("DimGray") for (s = [-1, 1]) translate([xa, s*(yi + lager_b/2), z_achse]) rotate([90, 0, 0])
        difference() { cylinder(d = lager_d, h = lager_b, center = true); cylinder(d = 3, h = 3, center = true); }
    translate([xa, 0, z_motor]) n20_dummy();
    color("OrangeRed") translate([xa, y_getr_flansch + 2, z_motor]) rotate([-90, 0, 0]) motorrad();
}

module baugruppe() {
    color("SteelBlue") fahrgestell();
    color("LightGray") akkutraeger();
    color("FireBrick", 0.55) gehaeuse();
    for (k = [0, 1]) rotate([0, 0, 180*k]) antrieb_einbau();
    color("Goldenrod") for (k = [0, 1]) rotate([0, 0, 180*k])
        translate([lok_l/2 + kupplung_l, 0, kupplung_z]) rotate([0, -90, 0]) kupplung();
    color("Goldenrod") translate([schornstein_x, 0, z_kessel + kessel_r + 1 + 1 + 12]) mirror([0, 0, 1]) schornstein();
    // 18650-Halter + Zelle
    color("DarkGreen") translate([-halter_l/2, -halter_b/2, z_platte_oben]) cube([halter_l, halter_b, 3]);
    color("LimeGreen") translate([-65/2, 0, z_platte_oben + 2 + 9]) rotate([0, 90, 0]) cylinder(d = 18, h = 65);
    // Elektronik (Platzhalter)
    color("Blue")   translate([35, -18, 8])  cube([16, 36, 6]);    // MT3608 Step-up
    color("Purple") translate([35, -12, 16]) cube([16, 24, 8]);    // PWM-Regler
    color("Blue")   translate([usb_x - 8.5, -10, 7.5]) cube([17, 28, 1.6]);   // TP4056 USB-C
    color("Black")  translate([schornstein_x, 0, z_kessel + kessel_r - 1.5 - 9]) cylinder(d = 16, h = 9);  // Poti
}
