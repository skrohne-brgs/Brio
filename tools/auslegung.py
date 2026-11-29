#!/usr/bin/env python3
"""
Physikalische Auslegung der Brio-E-Lok.

Aufruf:  python3 tools/auslegung.py            (Tabelle)
         python3 tools/auslegung.py --plot     (zusätzlich bilder/kennlinie.png)

Alle Motordaten sind typische Datenblattwerte günstiger N20-Getriebemotoren
(6 V, 300 U/min). Sie schwanken je nach Hersteller um +-30 % – nach dem Kauf
am besten Leerlaufdrehzahl und Blockierstrom selbst messen und hier eintragen.
"""
import math
import sys

g = 9.81

# ----------------------------------------------------------------- Eingaben
d_rad = 0.022            # m, wirksamer Raddurchmesser (mit O-Ring)
i_zahn = 24 / 10         # Übersetzung ins Schnelle (Motorrad z24 -> Ritzel z10)
eta_zahn = 0.90          # Wirkungsgrad Stirnradstufe
n_motoren = 2

U_nenn = 6.0             # V (Step-up-Wandler eingestellt auf 6 V)
n0_motor = 300           # U/min Leerlauf bei 6 V
M_block = 0.6 * 0.0981   # N*m  (0,6 kg*cm Blockiermoment)
I_block = 0.6            # A Blockierstrom je Motor
I_leer = 0.06            # A Leerlaufstrom je Motor

m_lok = 0.235            # kg (siehe Massenbilanz unten)
mu_haft = 0.5            # NBR-O-Ring auf lackiertem/geöltem Buchenholz (vorsichtig)
mu_roll = 0.03           # Rollwiderstandszahl Holzwagen (inkl. Lagerreibung)

m_wagen = 0.050          # kg je Brio-Wagen
n_wagen = 10
steigung = 0.10          # Brio-Rampe ca. 10 % (nachmessen!)

v_ziel = 0.5             # m/s

kurven = {              # Radius Gleismitte (m); Innenradien laut woodenrailway.info
    "kurz (E1, r_innen 90 mm)": 0.110,
    "groß (E, r_innen 182 mm)": 0.202,
}
radstand = 0.034
rad_b = 4.0              # mm
rille_b = 6.0            # mm
rille_t = 3.0            # mm
h_schwerpunkt = 0.0226   # m über Schienenoberkante (aus Massenbilanz)
spur = 0.026             # m Rillenmitte-Abstand (gemessen: innen 20, außen 32 mm)

akku_Wh = 3.6 * 2.5      # 18650, 2500 mAh
eta_wandler = 0.85
eta_motor = 0.45         # N20 im Teillastbetrieb

# ----------------------------------------------------------------- Massenbilanz
massen = {  # Name: (Masse in g, Schwerpunkthöhe in mm)
    "18650-Zelle + Halter":          (54, 41),
    "2 x N20-Motor":                 (20, 25),
    "Räder, Achsen, Lager, Zahnräder": (18, 9),
    "Fahrgestell (PETG)":            (38, 12),
    "Platte + Gehäuse (PETG)":       (45, 45),
    "Elektronik + Kabel":            (15, 12),
    "Ballast Stahl (Mitte + Enden)": (45, 10),
}


def massenbilanz():
    m = sum(v[0] for v in massen.values())
    h = sum(v[0] * v[1] for v in massen.values()) / m
    return m / 1000, h / 1000


def motor_kraft_am_rad(v):
    """Zugkraft aller Motoren am Radumfang (N) bei Fahrgeschwindigkeit v (m/s)."""
    r = d_rad / 2
    v0 = n0_motor / 60 * i_zahn * math.pi * d_rad        # Leerlauf-Fahrgeschw.
    F_block = M_block / i_zahn * eta_zahn / r            # je Motor
    return n_motoren * F_block * max(0.0, 1 - v / v0), v0, F_block


def main():
    m, h = massenbilanz()
    print("=" * 64)
    print(" Auslegung Brio-E-Lok  (2 x N20, Allrad)")
    print("=" * 64)
    print(f"Masse der Lok (Bilanz)          m   = {m*1000:6.0f} g")
    print(f"Schwerpunkthöhe                 h_S = {h*1000:6.1f} mm")

    n_rad = v_ziel / (math.pi * d_rad) * 60
    print(f"\nRaddrehzahl für {v_ziel} m/s         n   = {n_rad:6.0f} U/min")
    print(f"nötige Motordrehzahl (i = {i_zahn:.1f})   n_M = {n_rad / i_zahn:6.0f} U/min")

    F_max, v0, F_block = motor_kraft_am_rad(0)
    F_v = motor_kraft_am_rad(v_ziel)[0]
    print(f"\nLeerlaufgeschwindigkeit         v_0 = {v0:6.2f} m/s")
    print(f"Blockier-Zugkraft (beide Mot.)  F_B = {F_max:6.2f} N")
    print(f"Motor-Zugkraft bei {v_ziel} m/s      F   = {F_v:6.2f} N")

    F_haft = mu_haft * m * g
    print(f"Haftgrenze (Allrad)  mu*m*g     F_H = {F_haft:6.2f} N"
          + ("   <- begrenzt (Räder drehen durch)" if F_haft < F_v else ""))

    m_zug = n_wagen * m_wagen
    F_roll = mu_roll * (m + m_zug) * g
    alpha = math.atan(steigung)
    F_hang = (m + m_zug) * g * math.sin(alpha)
    F_eben = F_roll
    F_rampe = F_roll * math.cos(alpha) + F_hang
    print(f"\nZug: {n_wagen} Wagen à {m_wagen*1000:.0f} g")
    print(f"  benötigt eben                 F   = {F_eben:6.2f} N")
    print(f"  benötigt Rampe {steigung*100:.0f} %          F   = {F_rampe:6.2f} N")
    F_nutz = min(F_v, F_haft)
    print(f"  Reserve Rampe bei {v_ziel} m/s      {F_nutz / F_rampe:6.1f} x")
    # max. Wagenzahl auf der Rampe (haftbegrenzt)
    k = 0
    while True:
        mz = (k + 1) * m_wagen
        need = mu_roll * (m + mz) * g * math.cos(alpha) + (m + mz) * g * math.sin(alpha)
        if need > F_nutz:
            break
        k += 1
    print(f"  max. Wagen auf {steigung*100:.0f}-%-Rampe          ~ {k}")

    P_mech = F_eben * v_ziel
    P_el = P_mech / eta_motor + n_motoren * I_leer * U_nenn
    P_akku = P_el / eta_wandler
    print(f"\nLeistung eben bei {v_ziel} m/s: mechanisch {P_mech:.2f} W,"
          f" aus dem Akku ca. {P_akku:.2f} W")
    print(f"Laufzeit 18650 (2500 mAh)       t   ~ {akku_Wh / P_akku:6.1f} h")
    I_akku_block = n_motoren * I_block * U_nenn / eta_wandler / 3.6
    print(f"Akkustrom bei blockierten Motoren ~ {I_akku_block:.1f} A"
          " (TP4056-Schutz löst bei ca. 3 A aus)")

    # Kurven: Kippen und Schräglauf der starren Achsen in der Rille
    a_kipp = (spur / 2) / h * g
    print(f"\nKippgrenze a_kipp = (s/2)/h_S * g = {a_kipp:.2f} m/s^2")
    r_rad = d_rad / 2 * 1000
    sehne = 2 * math.sqrt(r_rad ** 2 - (r_rad - rille_t) ** 2)   # Radteil in der Rille
    for name, r in kurven.items():
        a_q = v_ziel ** 2 / r
        v_kipp = math.sqrt(a_kipp * r)
        theta = math.atan((radstand / 2) / r)
        belegt = sehne * math.sin(theta) + rad_b * math.cos(theta)
        print(f"Kurve {name}: a_q = {a_q:.2f} m/s^2, Sicherheit {a_kipp / a_q:.1f},"
              f" v_kipp = {v_kipp:.2f} m/s")
        print(f"   Schräglauf {math.degrees(theta):.1f}°, Rad belegt {belegt:.1f} mm"
              f" von {rille_b:.0f} mm Rille" + ("  (eng, testen!)" if belegt > rille_b else "  ok"))

    if "--plot" in sys.argv:
        plot(m, F_haft, F_eben, F_rampe, v0)


def plot(m, F_haft, F_eben, F_rampe, v0):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    vs = [i / 100 * v0 for i in range(101)]
    Fs = [motor_kraft_am_rad(v)[0] for v in vs]
    fig, ax = plt.subplots(figsize=(8, 4.8), dpi=150)
    ax.plot(vs, Fs, color="#2a6fdb", lw=2.2, label="Motor-Zugkraft (2 × N20, 6 V)")
    ax.axhline(F_haft, color="#d9480f", lw=1.6, ls="--", label=f"Haftgrenze µ·m·g = {F_haft:.2f} N")
    ax.axhline(F_rampe, color="#2b8a3e", lw=1.6, ls=":", label=f"Bedarf 10 Wagen, 10 % Rampe = {F_rampe:.2f} N")
    ax.axhline(F_eben, color="#868e96", lw=1.4, ls="-.", label=f"Bedarf 10 Wagen, eben = {F_eben:.2f} N")
    ax.axvline(v_ziel, color="black", lw=0.8)
    ax.text(v_ziel + 0.01, max(Fs) * 0.55, "Ziel 0,5 m/s", fontsize=9)
    ax.set_xlabel("Geschwindigkeit v in m/s")
    ax.set_ylabel("Zugkraft F in N")
    ax.set_title("Kennlinie der Brio-E-Lok")
    ax.set_xlim(0, v0)
    ax.set_ylim(0, max(Fs) * 1.05)
    ax.grid(alpha=0.3)
    ax.legend(fontsize=8, loc="upper right", framealpha=0.95)
    fig.tight_layout()
    fig.savefig("bilder/kennlinie.png")
    print("\nDiagramm gespeichert: bilder/kennlinie.png")


if __name__ == "__main__":
    main()
