# Physikalische Auslegung

Alle Zahlen erzeugt `python3 tools/auslegung.py --plot`. Wenn du Werte wie Motordaten oder gemessene Massen änderst, rechnet das Skript alles neu.

![Kennlinie](../bilder/kennlinie.png)

## 1. Drehzahl für 0,5 m/s

$$n_\text{Rad} = \frac{v}{\pi d} = \frac{0{,}5\ \text{m/s}}{\pi \cdot 0{,}022\ \text{m}} = 7{,}2\ \text{s}^{-1} \approx 434\ \text{U/min}$$

Die Stirnradstufe z24 → z10 übersetzt **ins Schnelle** (i = 2,4). Der Motor braucht also nur ca. 181 U/min. Ein N20 mit 300 U/min (Leerlauf) liefert bei dieser Drehzahl noch rund 40 % seines Blockiermoments. Diese Reserve ist gewollt, die genaue Geschwindigkeit stellt der PWM-Regler ein.

Warum übersetzt die Stufe ins Schnelle? Das Ritzel auf der Achse darf höchstens ca. 12 mm Durchmesser haben, sonst schleift es auf der Schiene (Achshöhe nur 8 mm). Der Motor muss über dem Rad sitzen, also ca. 17 mm höher. Das große Zahnrad gehört deshalb auf den Motor.

## 2. Zugkraft: Motor oder Haftung?

Motor-Kennlinie (vereinfacht linear):

$$F(v) = F_B \left(1 - \frac{v}{v_0}\right),\qquad F_B = n_\text{Mot} \cdot \frac{M_B\,\eta}{i\,r} \approx 4{,}0\ \text{N},\quad v_0 \approx 0{,}83\ \text{m/s}$$

Bei 0,5 m/s ergibt das F ≈ 1,6 N.

Die Haftgrenze bei Allradantrieb, also dem ganzen Gewicht auf angetriebenen Rädern:

$$F_H = \mu_H \, m \, g = 0{,}5 \cdot 0{,}235\ \text{kg} \cdot 9{,}81\ \text{m/s}^2 \approx 1{,}15\ \text{N}$$

**Folgerung:** Nicht der Motor begrenzt die Zugkraft, sondern die Haftung. Daher kommen die drei wichtigsten Entscheidungen:

- **Allrad** (2 Motoren): Das gesamte Gewicht drückt auf angetriebene Räder. Mit nur einer Achse wäre F_H nur halb so groß.
- **Ballast** (ca. 45 g Stahl, tief und mittig): Mehr Masse bedeutet mehr Haftkraft.
- **O-Ringe** als Gummireifen: µ steigt von ca. 0,25 (PETG auf Holz) auf ca. 0,5.

## 3. Was muss die Lok ziehen?

10 Brio-Wagen à 50 g, Rollwiderstandszahl µ_R ≈ 0,03:

| Fall | Formel | F |
|---|---|---|
| eben | µ_R (m_Lok + m_Zug) g | 0,22 N |
| Rampe 10 % | µ_R (m) g cos α + (m) g sin α | 0,93 N |

Die Lok schafft also 10 Wagen auch die Rampe hinauf (Reserve 1,2-fach, maximal ca. 13 Wagen).

## 4. Leistung und Laufzeit

$$P_\text{mech} = F \cdot v = 0{,}22\ \text{N} \cdot 0{,}5\ \text{m/s} \approx 0{,}11\ \text{W}$$

Mit Motor-Leerlaufverlusten und Wandler-Wirkungsgrad zieht die Lok ca. 1,1 W aus dem Akku. Eine 18650-Zelle mit 9 Wh reicht damit für **ca. 6–8 Stunden** Fahrt.

## 5. Kippen in der Kurve

Die Lok kippt, wenn das Moment der Zentrifugalkraft um die äußere Rille größer wird als das der Gewichtskraft:

$$m\frac{v^2}{r}\,h_S > m g \frac{s}{2} \quad\Rightarrow\quad v_\text{kipp} = \sqrt{\frac{g\,s\,r}{2\,h_S}}$$

Mit s = 26 mm (gemessener Rillenmitten-Abstand) und h_S ≈ 25 mm (Massenbilanz im Skript):

| Kurve | r (Gleismitte) | v_kipp | Sicherheit bei 0,5 m/s |
|---|---|---|---|
| kurz E1 | ≈ 110 mm | 0,74 m/s | 2,2 |
| groß E | ≈ 202 mm | 1,01 m/s | 4,0 |

Deshalb sitzt der schwere Ballast **unten**. Vollgas in der kurzen Kurve kann die Lok trotzdem umwerfen.

## 6. Starre Achsen in der Kurve: der Radstand

In der Kurve stehen die Achsen um den Winkel θ = arctan(a / 2r) schräg zur Rille (a = Radstand). Das Rad taucht 3 mm in die Rille ein. Der eingetauchte Teil hat die Sehnenlänge l ≈ 15 mm. Von oben belegt das schräge Rad die Breite

$$b_\text{belegt} = l \sin\theta + b_\text{Rad} \cos\theta$$

Diese Breite muss kleiner sein als die Rillenbreite von 6 mm. Bei a = 34 mm und b_Rad = 4 mm:

| Kurve | θ | belegt |
|---|---|---|
| groß E | 4,8° | 5,3 mm ✔ |
| kurz E1 | 8,8° | 6,3 mm (knapp) |

Das Modell ist konservativ, weil reale Rillen oben gefast sind. Deshalb ist der Radstand mit 34 mm so kurz wie möglich gewählt. Er ist durch die beiden Motoren und Zahnräder nach unten begrenzt.

## 7. Bodenfreiheit an Rampen

An einem Knick der Rampe (Winkeländerung Δα) senkt sich das Lok-Ende im Abstand d von der Achse um ≈ d · Δα. Bei d = 43 mm und Δα ≈ 6° sind das 4,5 mm. Die Bodenfreiheit beträgt aber nur 2 mm. Deshalb steigt der Boden ab 30 mm vor bzw. hinter der Mitte mit 20 % an und gewinnt bis zum Ende 6 mm.
