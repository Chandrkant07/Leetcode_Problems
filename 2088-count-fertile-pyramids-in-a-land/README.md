# 2088. Count Fertile Pyramids in a Land (Hard)

https://leetcode.com/problems/count-fertile-pyramids-in-a-land/

Given a binary grid of fertile (1) and barren (0) cells, count all pyramidal and inverse pyramidal plots (height at least 2) made only of fertile cells.

## Approach
1. Let `h[r][c]` be the height of the tallest pyramid with apex at `(r, c)`. A pyramid of height `k` at `(r, c)` exists exactly when `(r, c)` is fertile and the three cells below, `(r+1, c-1)`, `(r+1, c)`, `(r+1, c+1)`, each have a pyramid of height `k - 1`.
2. So, going from the bottom row up: `h[r][c] = 1 + min(h[r+1][c-1], h[r+1][c], h[r+1][c+1])` for fertile cells (1 on the last row or edge columns), and 0 for barren cells.
3. Each apex contributes `h - 1` pyramids (heights 2..h). Sum them.
4. Inverse pyramids are the same thing on the grid flipped upside down, so run the same count on `grid[::-1]` and add.

## Complexity
- Time: O(m * n).
- Space: O(n), keeping only the row below.
