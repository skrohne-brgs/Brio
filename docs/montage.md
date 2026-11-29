# Montage und Inbetriebnahme

Zeitbedarf: ca. 2–3 Stunden (ohne Druckzeit).

**Orientierung:** Vorne ist der Kessel mit dem Schornstein, hinten das Führerhaus. „Links/rechts“ gilt in Fahrtrichtung. Die vordere Achse hat ihr Zahnrad **links**, die hintere **rechts**.

![Antrieb einer Achse](../bilder/antrieb.png)

## 1. Achsen vorbereiten

1. Zwei Stücke Silberstahl Ø 3 mm auf **48 mm** absägen, Enden anfasen und entgraten.
2. Die 4 Kugellager MR63ZZ **von innen** in die Lagersitze des Fahrgestells drücken, bis sie bündig sind. Ein Lager sollte sich anschließend leicht drehen.

## 2. Achsen einbauen

Die Teile werden innen im Fahrgestell auf die Achse gefädelt. Beispiel für die **vordere Achse** (Zahnrad links); die hintere Achse wird spiegelbildlich aufgebaut:

1. Achse von **rechts außen** durch das rechte Lager schieben.
2. Innen nacheinander auffädeln:
   1. **Distanzhülse**, die schmale Nase zeigt zum Lager
   2. **Rad**, die Außenseite mit dem Zierring zeigt zur Wand, die Nabe zur Mitte
   3. durch die **Bohrung der Mittelsäule**
   4. **Rad**, die Nabe zeigt zur Mitte
   5. **Ritzel**, die breite Nabe zeigt zum Rad, die Nase zum Lager
3. Achse durch das linke Lager schieben, bis sie auf beiden Seiten bündig ist.
4. Die Räder auf **26 mm Abstand von Radmitte zu Radmitte** (= Rillenabstand) ausrichten und mittig zu den Bodenausschnitten setzen. Ritzel und Distanzhülse gegen die Lager-Innenringe schieben. **Axialspiel ca. 0,2 mm**, die Achse muss sich frei drehen.
5. Räder und Ritzel mit einem Tropfen Fügekleber oder Sekundenkleber sichern. Vorsicht, nicht ins Lager laufen lassen.
6. Die **O-Ringe** in die Radnuten ziehen.

## 3. Motoren vorbereiten

1. An jeden Motor zwei Litzen (ca. 15 cm) und einen **100-nF-Kondensator** direkt an die Fahnen löten. Die Litzen zeigen nach oben oder zur Seite, nicht nach hinten, dort sitzt der Anschlag.
2. Das **Motorrad** mit der Nabe voran auf die D-Welle schieben, bis zwischen Getriebe und Nabe **2 mm** Luft bleiben (ein 2-mm-Inbusschlüssel dient als Lehre). Mit Sekundenkleber sichern.

## 4. Motoren einsetzen

1. Den Motor auf die Mittelsäule legen (sie trägt ihn auf ca. zwei Drittel seiner Länge; das Motorende liegt frei über dem Rad). Die Welle zeigt zur Seite des Ritzels.
2. Kontrollieren, dass die Zahnräder **auf voller Breite** und mit etwas Flankenspiel kämmen. Die Achse von Hand drehen: Es darf nichts haken.
3. **Probelauf** mit 3–6 V direkt am Motor: Beide Motoren einzeln anschließen und die Polung so wählen, dass **jeder Motor die Lok vorwärts schiebt**. Die Kabel markieren (Edding/Schrumpfschlauch), damit die Zuordnung klar ist (siehe [schaltplan.md](schaltplan.md)).

## 5. Ballast

Stahl-Klebegewichte (ca. 30 g) in das Fach zwischen den Achsen kleben. Weitere ca. 15 g kommen flach in den Boden der vorderen und hinteren Elektronikbucht, damit die Lok gleichmäßig belastet ist. Alles mit Heißkleber oder Silikon fixieren, damit nichts klappert und nichts die Zahnräder erreicht.

## 6. Elektronik

1. **MT3608 an den Akku anschließen (ohne Last) und auf 6,0 V einstellen.** Das ist der wichtigste Schritt.
2. Das Poti vom PWM-Modul ablöten und über Litzen ein Panel-Poti gleichen Werts anschließen.
3. Alles nach [schaltplan.md](schaltplan.md) verlöten und die Lötstellen mit Schrumpfschlauch isolieren.
4. Einbauen:
   - **vorne**: MT3608 unten, PWM-Modul darüber, jeweils mit Schaumklebeband
   - **hinten**: TP4056, die USB-C-Buchse **bündig** in der linken Seitenöffnung. Höhe mit Klebebandlagen anpassen und einmal Stecker einstecken, bevor der Kleber fest ist.
   - **Schalter** von innen in die Schlitze der hinteren Stirnwand setzen und mit 2K-Epoxid einkleben. Links Hauptschalter, rechts Fahrtrichtung.

## 7. Akkuträger und Akku

1. Die Kabel für Poti und Akku durch die Schlitze der Platte führen.
2. Die Platte auflegen. Die Rippen auf der Unterseite umschließen die Motoren und klemmen sie fest.
3. Den 18650-Halter mit doppelseitigem Klebeband mittig auf die Platte kleben und anlöten.
4. Die **Zelle polrichtig** einsetzen und zum Test einschalten: Die Lok muss beim Drehen des Knopfs fahren.

## 8. Gehäuse

1. Das Poti von innen durch das Loch oben im Kessel stecken und mit der Mutter von außen festziehen.
2. Das Gehäuse aufsetzen. Darauf achten, dass keine Litze eingeklemmt wird oder an die Zahnräder kommt.
3. **4 × M2 × 20** durch Gehäuse und Platte in das Fahrgestell schrauben. Mäßig anziehen, sie schneiden ihr Gewinde selbst.
4. Den Schornstein (Drehknopf) auf die Poti-Welle drücken und ggf. mit einem Tropfen Kleber sichern.

## 9. Kupplungen

Die Magnete sind bereits beim Druck eingeschlossen worden. **Polung vor dem Druck festlegen:**

- Die **vordere** Lok-Kupplung muss die **hintere** Kupplung eines Brio-Wagens anziehen.
- Die **hintere** Lok-Kupplung muss die **vordere** Kupplung eines Brio-Wagens anziehen.

So geht's: Den Magneten an die Wagenkupplung halten, die anziehende Seite zeigt später nach außen. Diese Seite mit Edding markieren. In der Druckpause liegt die markierte Seite **unten** (Richtung Druckbett = Außenseite der Kupplung).

Danach den Zapfen der Kupplung mit 2K-Epoxid in die Tasche der Stirnwand kleben.

## 10. Inbetriebnahme und Geschwindigkeit einstellen

1. Den Akku über USB-C voll laden. Am TP4056 leuchtet die LED dann blau oder grün (je nach Modul).
2. **Geschwindigkeit messen**: 10 gerade Schienen A (je 144 mm) ergeben **1,44 m**. Bei 0,5 m/s braucht die Lok dafür **2,9 s**. Den Knopf so lange verstellen, bis die Zeit passt, und die Stellung am Schornstein markieren.
3. **Zugtest**: 10 Wagen in der Ebene, dann eine Rampe. Drehen die Räder durch, mehr Ballast einbauen oder die O-Ringe prüfen.
4. **Kurventest**: Erst die große Kurve E, dann langsam die kurze E1 (siehe README bzw. Kapitel 1 „Übersicht“, Abschnitt „Bekannte Unsicherheiten“).

## Fehlersuche

| Problem | Ursache / Abhilfe |
|---|---|
| Lok ruckelt, ein Motor bremst | Motoren arbeiten gegeneinander → hinteren Motor umpolen |
| Zahnräder klackern | Motor sitzt nicht fest → Platte prüfen, ggf. 0,5 mm Schaumband zwischen Rippe und Motor |
| Räder drehen durch | mehr Ballast (Mitte), O-Ringe säubern |
| Lok hakt in Kurven | Achsspiel prüfen, Räder genau auf 26 mm ausrichten; bei E1: `radstand` verkleinern |
| Lok geht unter Last aus | Schutzschaltung TP4056 oder MT3608 überlastet → nicht blockieren lassen; Akku geladen? |
| Lok fährt nicht | Hauptschalter an? 6 V am MT3608-Ausgang? Fahrtrichtungsschalter in Endstellung? |
