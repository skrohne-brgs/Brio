// Einfache Evolventen-Stirnräder (2D-Profil + Extrusion)
// zahnrad_2d(z, m, alpha)  -> 2D-Profil, Mittelpunkt im Ursprung

function _rad(a) = a*PI/180;
function _inv(a) = tan(a) - _rad(a);                 // Evolventenfunktion (rad)
function _pol(r, w) = [r*cos(w), r*sin(w)];

module zahnrad_2d(z, m = 1, alpha = 20, schritte = 8) {
    rp = m*z/2;                  // Teilkreis
    rb = rp*cos(alpha);          // Grundkreis
    ra = rp + m;                 // Kopfkreis
    rf = rp - 1.25*m;            // Fußkreis
    // halber Zahndickenwinkel auf dem Grundkreis (Grad)
    beta = 90/z + _inv(alpha)*180/PI;
    r0 = max(rb, rf);
    // Punkte einer Flanke von r0 bis ra
    flanke = [for (i = [0:schritte])
                let(r   = r0 + (ra - r0)*i/schritte,
                    phi = _inv(acos(min(1, rb/r)))*180/PI)
                [r, beta - phi]];
    union() {
        circle(r = rf + 0.01, $fn = 4*z);
        for (k = [0:z-1]) rotate(k*360/z)
            polygon(concat(
                [_pol(rf - 0.3, -beta)],
                [for (p = flanke) _pol(p[0], -p[1])],
                [for (i = [len(flanke)-1:-1:0]) _pol(flanke[i][0], flanke[i][1])],
                [_pol(rf - 0.3, beta)]
            ));
    }
}

module zahnrad(z, m = 1, b = 4, alpha = 20) {
    linear_extrude(height = b) zahnrad_2d(z, m, alpha);
}

// D-Bohrung für N20-Welle (Durchmesser d, Maß über Abflachung f)
module d_bohrung_2d(d = 3.1, f = 2.6) {
    intersection() {
        circle(d = d, $fn = 32);
        translate([-d, -d/2]) square([f + d/2, d]);   // Abflachung bei x = f - d/2
    }
}
