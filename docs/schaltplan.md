# Schaltplan und Verdrahtung

```
  USB-C (5 V, Laden)
        │
  ┌─────┴──────────────────────┐
  │ TP4056 USB-C mit Schutz    │  B+ ──── 18650 (+)
  │                            │  B− ──── 18650 (−)
  └─────┬───────────────┬──────┘
      OUT+            OUT−
        │               │
   Hauptschalter        │
   (SS12D00)            │
        │               │
  ┌─────┴───────────────┴──────┐
  │ MT3608 Step-up  VIN+ VIN−  │   Trimmer auf 6,0 V einstellen!
  │                VOUT+ VOUT− │
  └─────┬───────────────┬──────┘
        │ 6,0 V         │
  ┌─────┴───────────────┴──────┐
  │ PWM-Regler  IN+      IN−   │ ◄── Poti (abgesetzt, im Schornstein)
  │             M+       M−    │
  └─────┬───────────────┬──────┘
        │               │
  ┌─────┴───────────────┴──────┐
  │ Fahrtrichtungsschalter     │   2 × UM, kreuzverdrahtet (siehe unten)
  │ Ausgang  A           B     │
  └─────┬───────────────┬──────┘
        A               B
        │               │
        ├─(+) Motor (−)─┤     Motor vorn, 100 nF an den Fahnen
        │      vorn     │
        │               │
        └─(−) Motor (+)─┘     Motor hinten, 100 nF an den Fahnen
               hinten         ◄ VERPOLT angeschlossen!
```

## Fahrtrichtungsschalter (2 × UM) richtig verdrahten

Ein Schiebeschalter 2 × UM hat 6 Anschlüsse in zwei Reihen. Die mittleren Pins (A, B) sind die Ausgänge zu den Motoren. Die äußeren Pins werden **über Kreuz** verbunden:

```
   Reihe 1:   1a ── A ── 1b
   Reihe 2:   2a ── B ── 2b

   M+  → 1a  und  2b
   M−  → 2a  und  1b
   A, B → Motoren
```

Steht der Schieber auf der „a“-Seite, liegt A = +, B = −. Auf der „b“-Seite ist es genau umgekehrt.

## Warum ist der hintere Motor verpolt?

Die beiden Motoren sind um 180° gedreht eingebaut (Zahnrad vorn rechts, hinten links). Bei gleicher Polung würden sie gegeneinander arbeiten. Deshalb wird der hintere Motor **andersherum angeschlossen**. Prüfe das vor dem Schließen des Gehäuses: Jeder Motor muss einzeln die Lok in **dieselbe** Richtung schieben.

## Wichtige Hinweise

1. **MT3608 zuerst einstellen!** Schließe den Wandler ohne Last an den Akku an, miss den Ausgang mit dem Multimeter und stelle mit dem Trimmer genau **6,0 V** ein. Ab Werk können über 20 V anliegen, das zerstört Motoren und PWM-Modul.
2. **Poti absetzen**: Löte das Poti vom PWM-Modul ab und verbinde ein Poti gleichen Werts (mit M7-Gewinde) über drei ca. 12 cm lange Litzen. Es wird von innen durch den Kessel gesteckt und mit der Mutter festgeschraubt.
3. Der **Hauptschalter** trennt nur den Step-up-Wandler ab. Laden funktioniert auch bei ausgeschalteter Lok, weil das TP4056-Modul direkt am Akku hängt.
4. Ein **100-nF-Kondensator** direkt an den Motorfahnen dämpft die Störungen der Bürstenmotoren.
5. Verwende Litze mit 0,14–0,25 mm². Isoliere alle Lötstellen mit Schrumpfschlauch. Unter der Platte darf keine blanke Stelle die Zahnräder berühren.
6. **Kabelführung**: Die Motorkabel laufen seitlich zwischen Motor-Ende und Seitenwand. Die Kabel zum Poti und zum Akku gehen durch die Schlitze in der Akkuträger-Platte (vorne und hinten).

## Wo sitzt was?

| Bauteil | Ort |
|---|---|
| MT3608 + PWM-Regler | Fahrgestell vorne, übereinander mit Schaumklebeband |
| TP4056 USB-C | Fahrgestell hinten, Buchse bündig in der seitlichen Öffnung (Höhe mit Klebeband anpassen) |
| Schalter | hintere Stirnwand. Links (in Fahrtrichtung, +y): Hauptschalter, rechts: Fahrtrichtung |
| Akkuhalter | oben auf der Akkuträger-Platte (doppelseitiges Klebeband) |
| Poti | im Kessel unter dem Schornstein |
