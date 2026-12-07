---
title: Share a Board Without Spoilers: What the Share Button Sends
date: 2026-12-07
time: "16:52"
slug: share-a-board-without-spoilers
lang: en
translation_of: ko
description: The Share button on the Dusk Blocks game-over screen sends a short piece of text. For the daily board it adds a grid of coloured squares. Here is exactly what is in it, and what we left out.
category: design
---

[한국어로 읽기 →](/ko/journal/share-a-board-without-spoilers/)

When a game ends, the result card has a **Share** button under New game. It opens your phone's normal share sheet, so you can send the result to a chat, a note or anywhere else your phone can share text. We wanted the message to be small, readable anywhere, and fair to people who have not played yet.

## What it sends

After an Endless game, the text is two lines: the app name with the mode, `Dusk Blocks · Endless`, then your score on the next line.

After a Daily game, the first line has the date instead of the mode, and the message adds the final board as eight rows of coloured squares. Each of the six block colours gets its own square, and empty cells are black squares. The squares will not match the exact colours on your screen, but they show the shape of the board clearly.

## What it leaves out

Everyone plays the same Daily board each day, so a shared result could easily spoil it. The message only shows how your board looked at the end. It does not include the order the pieces came in, the seed, or any moves. A friend can compare final boards with you, but they cannot use your message to play their own game ahead of time.

There is also no link and no store address in the text. It is your result, not an advert.

## Small details

Sharing is plain text, so it works in apps that do not show pictures. On iPad the share sheet opens next to the button. If you close the share sheet without sending, nothing happens: no error, no second prompt. The game just waits on the result card until you start a new game.

We kept the button below New game on purpose. Playing again is the main action. Sharing is there when you want it.
