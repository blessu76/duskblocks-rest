---
title: Fin de partie avec encore 31 cases libres
date: 2027-01-02
time: "12:53"
slug: thirty-one-empty-cells
lang: fr
translation_of: ko
description: Dans l’un de nos tests du mode Infini, la grille est à moitié vide. Il reste deux pièces, et poser celle d’une seule case suffit à terminer la partie.
category: design
copy_review: iris 2026-12-30
---

[Read in English →](/journal/thirty-one-empty-cells/)

À première vue, cette partie pourrait durer encore un bon moment. Sur les 64 cases de la grille, seules 32 sont occupées. Il reste deux pièces sur le présentoir, un petit carré d’une case et un carré de 2×2 cases. Combien de coups pouvez-vous encore jouer ?

## Les cases vides se touchent par les coins

Nous avons préparé cette grille pour vérifier quand se termine une partie en mode **Infini**. En partant du coin supérieur gauche d’une grille de 8×8 cases, posez un bloc une case sur deux. Commencez la rangée suivante par une case vide. Alternez ainsi sur huit rangées pour obtenir un damier.

Choisissez une case vide. Regardez juste au-dessus, en dessous, à gauche et à droite. Toutes les cases voisines dans ces directions sont occupées. Pour atteindre une autre case vide en un seul pas, il faut aller en diagonale.

## La deuxième case en partant de la gauche

Dans le test, nous posons le petit carré sur cette case de la rangée du haut. La rangée et la colonne comptent désormais cinq blocs chacune. Aucune ligne ne s’efface. Aucune place ne se libère.

Il reste **31 cases vides**. Le grand carré exige deux cases libres côte à côte et deux autres juste en dessous. Impossible de trouver ne serait-ce que la première paire. La partie s’arrête là.

## Et si vous aviez choisi une autre case ?

Le résultat serait le même. Au départ, chaque rangée et chaque colonne ne comptaient que quatre blocs. Ajouter une seule case ne suffit nulle part à compléter une ligne. Vous aviez le choix entre 32 places et il ne vous restait qu’un coup à jouer.
