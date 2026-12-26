---
title: Cuando 380 milisegundos se quedan en cero
date: 2026-12-26
time: "16:37"
slug: when-380-milliseconds-become-zero
lang: es
translation_of: ko
description: La tarjeta de resultados de Dusk Blocks crece a medida que aparece. Un ajuste del dispositivo puede reducir esa breve animación a cero.
category: design
copy_review: iris 2026-12-20
---

[Read in English →](/journal/when-380-milliseconds-become-zero/)

Al terminar una partida, fíjate en los bordes de la tarjeta. Se desplazan hacia fuera a medida que la tarjeta se hace visible. Al principio la tarjeta es transparente y mide el 90 % de su tamaño final.

## Una tarjeta, dos duraciones

Lo habitual son 380 milisegundos, algo menos de cuatro décimas de segundo. Cuando el dispositivo pide reducir el movimiento, el juego fija la duración en cero. La tarjeta aparece a tamaño completo y totalmente opaca, lista para leer el resultado.

## Durante la partida

La misma petición llega al tablero. Al eliminar una línea suele aparecer un efecto visual sobre las casillas liberadas. Con el movimiento reducido, el juego omite ese efecto. Si la petición llega mientras se está reproduciendo, lo detiene.

Justo después de eliminar una línea, busca los huecos que ha dejado. Puedes usarlos para planear tu próxima jugada.

## Antes de la primera jugada

Al reducir el movimiento se omite la animación de inicio. En la pantalla principal, el fondo tras los botones se queda quieto. La diferencia se aprecia antes de elegir tablero.

## ¿Y el sonido?

Abre **Ajustes**. **Efectos de sonido** y **Vibración** tienen interruptores independientes. Puedes conservar el sonido de las líneas al desaparecer y quitar el movimiento de la tarjeta de resultados.
