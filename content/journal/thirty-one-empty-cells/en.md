---
title: Game over with 31 empty cells
date: 2027-01-02
time: "12:53"
slug: thirty-one-empty-cells
lang: en
translation_of: ko
description: Half the board is empty in one of our tests for Endless mode. Two pieces remain in the tray. Placing the single square ends the game.
category: design
copy_review: iris 2026-12-30
---

[한국어로 읽기 →](/ko/journal/thirty-one-empty-cells/)

At first glance this game looks as though it could go on for a while. Only 32 of the 64 cells on the board hold blocks. There are two pieces left in the tray, a single square and a 2×2 square. How many more moves can you make?

## The gaps meet at the corners

We use this board to check when the game ends in **Endless** mode. Start at the top left of an 8×8 grid and put a block in every other cell. Start the next row with a gap. Keep alternating for eight rows and you have a chequerboard.

Pick an empty cell. Look one step up, down, left or right. Every neighbour in those directions on the board is occupied. To reach another gap in one step, you have to go diagonally.

## Second from the left

In the test we put the single square in the second cell from the left in the top row. Its row and column now hold five blocks each. No line clears, so no new space opens up.

There are **31 empty cells** left. The square needs two empty cells side by side and two more directly underneath. You can’t even find the first pair. The game ends here.

## What if you picked a different gap?

Every choice gives the same result. Each row and each column started with just four blocks. Adding one square can’t complete a line anywhere on this board. You had 32 places to choose from and exactly one move left.
