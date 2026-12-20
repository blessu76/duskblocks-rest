---
title: Progress That Never Goes Backwards: How Dusk Blocks Syncs Between Devices
date: 2026-12-09
time: "16:23"
slug: progress-never-goes-backwards
lang: en
translation_of: ko
description: Dusk Blocks keeps your progress in step across your Apple devices through iCloud. The rule behind it is simple: when two devices disagree, nothing you earned is lost. Here is how that works.
category: design
---

[한국어로 읽기 →](/ko/journal/progress-never-goes-backwards/)

If you play Dusk Blocks on a phone and a tablet with the same Apple account, your progress follows you. Best scores, badges, challenge stars and settings are shared through iCloud. The hard part is deciding what to do when two devices have different numbers.

## One rule: never go backwards

We do not let the newest copy simply win. If it did, a device that was offline for a week could come back and wipe out a week of play. Instead, every item is merged so that it can only stay the same or improve:

- **Bests and totals** keep the larger number.
- **Badges** and the **one-time purchase** are kept if either device has them.
- **Challenge stars** keep the best result for each level.
- **The daily streak** follows whichever device finished a daily board more recently.
- **Settings** such as sound, haptics, patterns, theme and language take the most recent change, item by item.

One honest limit: if you play on two devices, the game count keeps the higher of the two. It does not add them, because the app has no way to tell which games were already counted.

## What is not synced

The game you are in the middle of stays on its device. It changes with every move, and uploading it that often would run into iCloud's limits. Your score history and the reminder setting also stay local.

## The new-device problem

A freshly installed app has empty progress, and an early build could upload that empty state before your real progress arrived. Now, if iCloud looks empty when the app starts, it holds off uploading for up to 60 seconds so your saved progress has time to arrive, and the merge rules above stop an empty copy from replacing a full one.

## Small things

Changes are gathered for two seconds and sent together, and sent right away when the app goes to the background. Sync uses iCloud's small key-value storage, so it works even when iCloud Drive is off. If iCloud is off, or you play on Android, everything simply stays on your device.
