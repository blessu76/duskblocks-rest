---
title: Quand 380 millisecondes deviennent zéro
date: 2026-12-26
time: "16:37"
slug: when-380-milliseconds-become-zero
lang: fr
translation_of: ko
description: Dans Dusk Blocks, la carte de résultat grandit à mesure qu’elle apparaît. Un réglage de votre appareil peut ramener cette courte animation à zéro.
category: design
copy_review: iris 2026-12-20
---

[Read in English →](/journal/when-380-milliseconds-become-zero/)

À la fin d’une partie, regardez les bords de la carte. Ils s’écartent à mesure que le résultat devient visible. Au départ, la carte est transparente et mesure 90 % de sa taille finale.

## Une carte, deux durées

L’animation dure habituellement 380 millisecondes, soit un peu moins de quatre dixièmes de seconde. Quand l’appareil demande aux applications de réduire les mouvements, le jeu fixe cette durée à zéro. La carte apparaît aussitôt en taille réelle, entièrement opaque. Le résultat est déjà lisible.

## Pendant la partie

Le plateau reçoit la même demande. En temps normal, un effet visuel se déclenche sur les cases d’une ligne qui vient de disparaître. Quand les mouvements sont réduits, le jeu saute cet effet. Si la demande arrive en cours d’animation, il l’arrête.

Regardez le plateau juste après avoir effacé une ligne. Les espaces libérés peuvent vous servir à préparer votre prochain coup.

## Avant le premier coup

Avec la réduction des mouvements, le jeu démarre sans l’animation d’ouverture. À l’accueil, le fond derrière les boutons reste immobile. La différence est visible avant même de choisir un plateau.

## Et le son ?

Ouvrez **Réglages**. Les options **Effets sonores** et **Vibrations** ont chacune leur interrupteur. Vous pouvez conserver le son des lignes qui disparaissent tout en supprimant le mouvement de la carte de résultat.
