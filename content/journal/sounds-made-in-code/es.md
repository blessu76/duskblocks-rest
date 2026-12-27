---
title: Las notas que suenan al borrar una línea
date: 2026-12-27
time: "12:37"
slug: sounds-made-in-code
lang: es
translation_of: ko
description: Dusk Blocks genera sus efectos de sonido con código. Unas frecuencias y un pequeño desfase entre las notas bastan para pasar de un toque a un acorde ascendente.
category: making
copy_review: iris 2026-12-20
---

[Read in English →](/journal/sounds-made-in-code/)

En **Ajustes**, desactiva la opción **Efectos de sonido** y vuelve a activarla. Ese sonido es el de colocar una pieza. Es un solo tono de 660 Hz que dura 80 milisegundos. Al levantar la pieza suena un toque más breve y agudo, de 880 Hz.

## Cómo se arma el acorde

Para crear el sonido de una línea que se borra, partimos de las tres notas de un acorde mayor. El inicio de cada nota se separa del anterior por 70 milisegundos. La segunda empieza mientras la primera se apaga. La tercera entra con el mismo intervalo.

Borrar varias líneas de golpe o continuar un combo puede elevar todo el patrón. En los dos niveles más agudos se suma una cuarta nota, una octava por encima de la primera.

## Cuatro notas más

A partir de un combo de tres puede añadirse un adorno rápido de cuatro notas. La nota inicial sube al llegar a un combo de cuatro y vuelve a subir al llegar a cinco. A partir de ahí mantiene la misma altura. Si la jugada vacía el tablero, cinco notas ascendentes sustituyen al adorno.

## Cuánto dura un sonido

El juego usa ondas sinusoidales que se atenúan enseguida. Cada efecto dura como máximo 0,4 segundos. El sonido de la línea y el adorno pueden superponerse.

Los efectos están activados de forma predeterminada. **Vibración** tiene su propio interruptor para que puedas sentir la jugada incluso sin sonido.
