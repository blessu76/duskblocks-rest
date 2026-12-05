---
title: Thirty Fixed Boards: How Challenge Mode Works in Dusk Blocks
date: 2026-12-05
time: "17:24"
slug: thirty-fixed-challenge-boards
lang: en
translation_of: ko
description: Challenge mode in Dusk Blocks is 30 fixed puzzles. Each one gives you a partly filled board and a set list of pieces. Here is how the boards are made and how stars are counted.
category: design
---

[한국어로 읽기 →](/ko/journal/thirty-fixed-challenge-boards/)

Endless and Daily are about score. Challenge mode asks a different question: can you fit every piece you are given? There are 30 levels, and each one is a fixed puzzle.

## What a level looks like

A level starts with a board that is already partly filled, plus a fixed list of pieces. The pieces come into the tray three at a time. When the tray is empty, the next group arrives. Lines still clear as usual, and clearing them is often the only way to make room.

The number of pieces grows with the level:

- levels 1–8: 3 pieces
- levels 9–16: 4 pieces
- levels 17–24: 5 pieces
- levels 25–30: 6 pieces

If you place every piece, the level is cleared. If the pieces in the tray no longer fit anywhere, the game says you are stuck, and you can retry right away.

## How the boards are made

We do not draw the levels by hand. Each level number has a fixed seed, so level 7 is the same board on every phone, every time. From that seed the game fills a board with random pieces and picks the pieces you will get. A solver then tries the pieces in different orders and positions. A board is kept only if it can be solved.

The solver also counts how many solutions it finds. Later levels only accept boards with fewer solutions, so they leave less room for mistakes.

## Stars

When you clear a level, the game counts the filled cells left on the board. The solver has already worked out the fewest cells a solution can leave. Match that and you get three stars. Within four cells of it, two stars. Otherwise, one. So a clear always earns a star, and a tidy clear earns three. Only your best result for each level is kept.

## What is free

Levels 1–10 are free. One purchase opens levels 11–30 for good, with no subscription, and you can restore it in Settings. Endless, Daily, My stats and all settings are free, and there are no ads.
