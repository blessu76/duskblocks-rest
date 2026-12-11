---
title: Moving the Play Screen onto a Game Engine Without Touching the Rules
date: 2026-12-11
time: "16:53"
slug: play-screen-on-a-game-engine
lang: en
translation_of: ko
description: Partway through making Dusk Blocks, we moved the board, the tray and the effects onto the Flame game engine. The rules did not change at all. Here is how we split the work and how the engine rests when nothing moves.
category: making
---

[한국어로 읽기 →](/ko/journal/play-screen-on-a-game-engine/)

Dusk Blocks started as an ordinary app screen. The board, the tray and the line-clear effects were all regular interface parts. That worked, but it made the effects and the feel of dragging harder to improve. So we decided the play screen should run on a real game engine, and we moved it onto Flame.

## What moved and what stayed

We drew a clear line. The board, the tray, the piece under your finger, the clear effects and the drag input all moved into one Flame game that covers the screen. Menus, the score bar, the message line, the result cards and Settings stayed as normal app screens, because they already worked well.

The rules did not move at all. Placing, clearing, scoring and the random tray live in their own code with their own tests. We did not edit those files or their tests during the move, and every test still passed.

## Small steps

We split the move into small steps, one commit each: preparation, the board and effects, the tray and dragging, then resting and cleanup. After each one, the full test gate had to pass before the next step began.

## Letting touches through

A game that covers the whole screen can swallow every touch. So only touches that start on a piece in the tray go to the game. Touches near the very edge of the screen are left alone, so the system back swipe on iPhone still works, and the buttons on top still work.

## Resting when nothing moves

A game engine normally redraws the screen many times a second, even when nothing changes. So the engine pauses itself after two quiet frames and wakes up as soon as something changes. It also stops while the app is in the background or another screen covers it. If Reduce Motion is on, the effects are skipped.

The app grew by between 0.68% and 1.27%, depending on the processor type. Later we moved this resting logic into a shared kit, and the test count went from 551 to 559 with no change in behaviour.
