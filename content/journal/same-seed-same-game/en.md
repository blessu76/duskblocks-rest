---
title: Same Seed, Same Game: How Dusk Blocks Makes Its Randomness Repeatable
date: 2026-11-23
time: "13:30"
slug: same-seed-same-game
lang: en
translation_of: ko
description: Dusk Blocks uses its own small random number generator so a seed and a list of moves always produce the same game. Here is why that helps testing and the daily puzzle.
category: design
---

[한국어로 읽기 →](/ko/journal/same-seed-same-game/)

A block puzzle needs randomness: which pieces come next. But for a game you build and test, randomness that cannot be repeated is a problem. If a bug appears once in a thousand runs and you cannot replay that run, you cannot fix it.

## Our own generator

We did not use the platform's random numbers. The game has a small generator called mulberry32, written by hand, that turns one whole number, the seed, into an endless but fixed sequence. The same seed always gives the same numbers, on any device.

We checked it against known values. Seed 1 must produce 2693262067, then 11749833, then 2265367787. If a future change alters even one of them, a test fails.

## What it buys us

- **Replayable runs.** The same seed plus the same list of moves gives the same state, step by step. A test can play a whole game and compare the result.
- **A daily puzzle.** The seed for the daily puzzle comes from the date, so everyone starts from the same first tray that day. Later trays can differ between players, because the game checks each new tray against the current board.
- **Saves that continue exactly.** The generator's state is part of the saved run, so coming back later does not change what is dealt next.

## No clock inside the generator

The tray generator and the solver that checks fairness never stop on a timer. They stop after a fixed number of steps instead. A slow phone and a fast phone therefore reach the same answer, which a time limit could not promise.

## What it does not do

Repeatable is not the same as predictable. Within a run you cannot guess the next piece, and nothing in the game shows a seed. This article is about how the game is built, not about a feature you will see.
