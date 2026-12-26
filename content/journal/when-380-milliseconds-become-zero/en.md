---
title: When 380 milliseconds become zero
date: 2026-12-26
time: "16:37"
slug: when-380-milliseconds-become-zero
lang: en
translation_of: ko
description: The game-over card in Dusk Blocks grows and fades into view. A setting on your device can take that short animation down to zero.
category: design
copy_review: iris 2026-12-20
---

[한국어로 읽기 →](/ko/journal/when-380-milliseconds-become-zero/)

There’s a small movement at the end of a game. Watch the edges of the result card. They move outwards as the card fades in. The animation starts at 90% of the card’s final size, with the card transparent.

## Two durations for one card

The usual duration is 380 milliseconds, a little under four tenths of a second. When the device asks apps to reduce motion, the game sets that duration to zero. The card appears at full size and full opacity, with the result ready to read.

## Earlier in the game

The same request reaches the board. Ordinarily, clearing a line starts a visual effect over the cleared cells. With reduced motion, the game skips that effect. If the request arrives while the effect is running, the game stops it.

Try watching the board just after a clear. Look for the gaps where the line was. You can still use those spaces to plan your next move.

## Before the first move

The opening animation is skipped when reduced motion is on. On the home screen, the background behind the buttons stops moving. You can see the difference before you pick a board.

## What about sound?

Open **Settings**. **Sound effects** and **Vibration** each have a switch. You can keep the sound of a clear while taking the movement out of the result card.
