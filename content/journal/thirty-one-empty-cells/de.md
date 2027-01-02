---
title: Spielende mit 31 freien Feldern
date: 2027-01-02
time: "12:53"
slug: thirty-one-empty-cells
lang: de
translation_of: ko
description: In einem unserer Tests für den Modus Endlos ist das Brett erst halb voll. Zwei Steine liegen noch in der Ablage. Mit dem kleineren machst du schon den letzten Zug.
category: design
copy_review: iris 2026-12-30
---

[Read in English →](/journal/thirty-one-empty-cells/)

Auf den ersten Blick könnte diese Partie noch eine ganze Weile dauern. Auf dem Brett mit 8×8 Feldern sind nur 32 belegt. In der Ablage liegen ein einzelnes Kästchen und ein Quadrat von 2×2 Feldern. Wie viele Züge bleiben dir noch?

## Die Lücken berühren sich an den Ecken

Mit diesem Aufbau testen wir, wann eine Partie im Modus **Endlos** endet. Beginne oben links und belege jedes zweite Feld mit einem Block. In der nächsten Reihe lässt du das erste Feld frei. Nach acht abwechselnd gelegten Reihen hast du ein Schachbrettmuster.

Such dir ein freies Feld aus. Schau von dort ein Feld nach oben, unten, links und rechts. Jeder Nachbar in diesen Richtungen auf dem Brett ist besetzt. Zum nächsten freien Feld kommst du mit einem Schritt nur diagonal.

## Das zweite Feld von links

Im Test setzen wir das einzelne Kästchen in der obersten Reihe auf das zweite Feld von links. In seiner Reihe und seiner Spalte liegen jetzt jeweils fünf Blöcke. Keine Linie verschwindet, also wird auch kein neuer Platz frei.

Noch sind **31 Felder frei**. Das Quadrat braucht zwei freie Felder nebeneinander und zwei weitere direkt darunter. Schon das erste Paar ist nirgends zu finden. Hier endet die Partie.

## Und wenn du eine andere Lücke wählst?

Das Ergebnis bleibt gleich. Am Anfang lagen in jeder Reihe und jeder Spalte genau vier Blöcke. Mit einem einzigen Kästchen lässt sich da keine Linie vervollständigen. Du hattest 32 Plätze zur Auswahl und genau einen Zug übrig.
