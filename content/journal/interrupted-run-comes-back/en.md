---
title: If You Leave a Dusk Blocks Run, It Is Waiting When You Return
date: 2026-11-22
time: "16:00"
slug: interrupted-run-comes-back
lang: en
translation_of: ko
description: Dusk Blocks saves the run in progress as a small piece of text and checks it strictly on load. Here is what is stored, and what happens to a save that does not pass.
category: design
---

[한국어로 읽기 →](/ko/journal/interrupted-run-comes-back/)

A phone game gets interrupted all the time. A call comes in, the app goes to the background, the battery dies. A run in Dusk Blocks should not be lost to any of that, so the game keeps the current run on the device.

## What is saved

Each mode keeps its own run, one for the endless game and one for the daily puzzle. A saved run is a short JSON text holding:

- the board, written as 64 characters: a dot for an empty cell, a digit from 0 to 5 for the colour of a filled one
- the three pieces in the tray, with an empty slot for a piece already placed
- the score, the combo, the moves since the last clear, the total moves, the lines cleared and the trays dealt
- the seed and the state of the random generator, so the next trays come out exactly as they would have

Because the generator state is saved too, quitting and coming back does not change which pieces you get next.

## Checked on load

A save is read back strictly. It is discarded if the text is broken, the version is unknown, the board is not 64 cells, a colour is out of range, the tray does not have three slots, or a number is negative. A board that already contains a full row or column is also rejected, since a legal game would have cleared it.

## What a bad save costs

Only that run. The best scores are stored separately, so a save that fails the check never takes a high score with it.

The daily run has one more rule: it carries the day's key, and if that key is not today's, the saved run is dropped. Yesterday's unfinished puzzle does not follow you into today's.

## What it does not do

The save lives on the device. This article describes that and nothing more.
