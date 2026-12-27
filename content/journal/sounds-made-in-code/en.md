---
title: The notes behind a line clear
date: 2026-12-27
time: "12:37"
slug: sounds-made-in-code
lang: en
translation_of: ko
description: Dusk Blocks builds its sound effects in code. A few frequencies and a slight offset between notes give us everything from a single tick to a rising chord.
category: making
copy_review: iris 2026-12-20
---

[한국어로 읽기 →](/ko/journal/sounds-made-in-code/)

Turn **Sound effects** off and back on in **Settings**. The sound you get when you switch it on is the one for placing a piece. It’s a single 660 Hz tone, just 80 milliseconds long. Picking up a piece has a higher, shorter tick at 880 Hz.

## Building a chord

For a line clear we start with three notes of a major chord. Instead of starting them together, we space their beginnings 70 milliseconds apart. The second note starts while the first is fading. The third follows at the same interval.

The game can move the whole pattern up in pitch. Clearing more lines at once or continuing a combo can raise the starting note. At the top two pitch levels a fourth note joins in, an octave above the first.

## Another four notes

From a combo of three, the game can add a quick four-note flourish. Its starting note rises at four and again at five. From five onwards it stays at that pitch. If the move empties the board, a five-note climb takes the place of that flourish.

## The length of a sound

The game makes these effects from sine waves that fade quickly. Each synthesized effect lasts at most 0.4 seconds. A clear and its extra flourish can play together.

Sound effects are on by default. The switch for **Vibration** is separate, so you can feel a move even with the notes turned off.
