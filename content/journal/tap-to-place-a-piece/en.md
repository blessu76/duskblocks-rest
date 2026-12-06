---
title: Tap to Place: Playing Dusk Blocks Without Dragging
date: 2026-12-06
time: "14:52"
slug: tap-to-place-a-piece
lang: en
translation_of: ko
description: Dusk Blocks has a setting that lets you place pieces with taps instead of a drag. Here is how it works, why it is off by default, and what it does for screen readers.
category: design
---

[한국어로 읽기 →](/ko/journal/tap-to-place-a-piece/)

Dusk Blocks is built around dragging. You hold a piece, slide it over the board, and let go. But a drag asks a lot of one finger: you have to press, move and release in one steady motion. Not everyone can do that comfortably, and a screen reader makes it harder still.

So Settings has a switch called **Tap to place**. It is off by default, and the hint under it says what it does: tap a piece, then tap a board cell twice to place it.

## How it works

1. Tap a piece in the tray to pick it up.
2. Tap a cell on the board. The piece appears there as a preview, with its top-left corner on that cell. If the move would clear a line, that is previewed too.
3. Tap the same cell again to place it.

If the preview is not where you want it, tap a different cell and it moves. If you change your mind, tap the same piece in the tray again to put it back. If the piece does not fit where you tapped, the game tells you so and nothing is placed.

The two taps are on purpose. One tap only shows you the result. The second one commits. You never place a piece by accident.

## Dragging still works

Turning the setting on does not take dragging away. If your finger moves far enough on a piece, it becomes a normal drag.

## Screen readers

Tap to place was made with screen readers in mind. Every board cell has a label with its row, column and state. Picking up a piece, putting it back and an illegal spot are all announced. A preview also says whether the piece fits and how many lines it will clear. When the same message comes twice in a row, the game clears it for a moment first, so it is read out again instead of being skipped.

None of this changes the rules. A piece placed with taps scores exactly the same as one placed with a drag.
