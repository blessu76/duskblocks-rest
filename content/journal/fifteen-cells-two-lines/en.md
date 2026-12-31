---
title: Fifteen cells disappear. Why does that count as two lines?
date: 2026-12-31
time: "13:23"
slug: fifteen-cells-two-lines
lang: en
translation_of: ko
description: The top row and the left column share a corner. Here’s how a single square earns 401 points on a board we use to test Dusk Blocks.
category: design
copy_review: iris 2026-12-30
---

[한국어로 읽기 →](/ko/journal/fifteen-cells-two-lines/)

Draw an 8×8 grid on paper. Leave the top left corner blank. Colour in the seven cells to its right and the seven below it, all in the same colour. Leave the rest blank. We use this board to test what happens when two lines fill up together.

## Count the corner twice

Put a single square of the same colour in the corner. Run a finger along the top row, counting from the left. Eight. Go back to the corner and count down the column. Eight again. That little square at the corner got counted twice.

The game finds the full lines before it empties any cells. If it erased the row first and then checked the column, the column would be one short. Both lines clear together, taking **15 cells** with them.

## One square earns 401 points

Say your combo was at zero before this move. You get 1 point for placing the square and 40 for clearing two lines at once. Both lines are a single colour, so you earn another 30 points for each one. That brings the move to 101 points.

Look back at the paper. Every mark is gone. Emptying the board adds 300 points, bringing this one move to **401 points**.

## One more mark

Start with the same drawing and colour in the bottom right corner too. Play the same square at the top left. The same two lines disappear. This time a single mark survives at the bottom right, and the move is worth 101 points.
