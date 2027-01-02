---
title: Fin de la partida con 31 casillas libres
date: 2027-01-02
time: "12:53"
slug: thirty-one-empty-cells
lang: es
translation_of: ko
description: En una de nuestras pruebas del modo Sin fin, la mitad del tablero está vacía. Quedan dos piezas en la bandeja y colocar la de una casilla es la última jugada.
category: design
copy_review: iris 2026-12-30
---

[Read in English →](/journal/thirty-one-empty-cells/)

A primera vista, parece que esta partida va a durar un buen rato. En el tablero de 8×8 solo hay 32 casillas ocupadas. En la bandeja quedan una pieza de una casilla y un cuadrado de 2×2. ¿Cuántas jugadas más puedes hacer?

## Los huecos se tocan por las esquinas

Preparamos este tablero para comprobar cuándo termina una partida en el modo **Sin fin**. Empieza por la esquina superior izquierda y coloca un bloque en una casilla sí y otra no. Deja libre la primera casilla de la fila siguiente. Alterna así las ocho filas y tendrás un tablero de ajedrez.

Elige una casilla vacía. Mira justo arriba, abajo, a la izquierda y a la derecha. Todas las casillas vecinas que hay en esas direcciones están ocupadas. Para llegar a otro hueco con un solo paso tienes que ir en diagonal.

## La segunda casilla por la izquierda

En la prueba colocamos la pieza de una casilla en ese lugar de la fila de arriba. Ahora hay cinco bloques en su fila y otros cinco en su columna. No se borra ninguna línea, así que no se abre ningún hueco nuevo.

Quedan **31 casillas vacías**. El cuadrado necesita dos casillas libres una al lado de la otra y dos más justo debajo. Ni siquiera se encuentra el primer par. Aquí termina la partida.

## ¿Y si eliges otro hueco?

El resultado es el mismo. Al principio solo había cuatro bloques en cada fila y en cada columna. Añadir una casilla no basta para completar ninguna línea. Tenías 32 sitios para elegir y te quedaba una sola jugada.
