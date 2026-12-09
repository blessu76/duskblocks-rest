---
title: A Reminder That Stays Off Until You Ask: The Daily Board Notification
date: 2026-12-08
time: "12:23"
slug: reminder-off-by-default
lang: en
translation_of: ko
description: Dusk Blocks can remind you once a day that a new daily board is ready. It is off by default, it never asks for permission at launch, and it runs entirely on your phone.
category: design
---

[한국어로 읽기 →](/ko/journal/reminder-off-by-default/)

A new daily board comes every day. Some players like a nudge so they don't forget. Others want a quiet phone. So Dusk Blocks has a reminder, but you have to turn it on yourself.

## Off until you switch it on

In Settings there is a **Daily board reminder** switch, with the hint "Once a day, only on this device". It starts off. The app does not ask for notification permission when you first open it. It only asks when you turn the switch on, so the question comes at the moment it makes sense.

The default time is 20:00, and you can change it. If you later turn notifications off for Dusk Blocks in your phone's settings, the switch in the app turns itself off too and a short hint explains why.

## What it says

The notification reads "Today's board is ready", with a short line underneath inviting you to drop in for a quick game whenever you like. That is all. There is no streak count, no warning that you will lose something, and only one notification a day.

## Only on this device

The reminder is a local notification. Your phone schedules it by itself. There is no server, no push token, and nothing is sent anywhere. That is also why the setting is not synced through iCloud like your other settings: notification permission belongs to each device, so each device keeps its own reminder.

## Keeping the time right

The next reminder is set by calendar date, not by adding 24 hours. So when the clocks change for daylight saving, the reminder still comes at the time you picked. If your chosen time does not exist on a given day because the clocks jump forward, that day is skipped. The reminder is also set again when you change the app's language or move to another time zone.

On Android, the reminder is restored after the phone restarts. Android may deliver it a few minutes late, because the app asks for an approximate time rather than an exact alarm.
