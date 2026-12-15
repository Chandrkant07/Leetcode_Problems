# 1992. Find All Groups of Farmland (Medium)

https://leetcode.com/problems/find-all-groups-of-farmland/

Given a binary matrix where the 1s form non-adjacent rectangles of farmland, return the top-left and bottom-right corners of every rectangle.

## Approach
1. A farmland cell is the top-left corner of its group exactly when the cell above it and the cell to its left are not farmland. Each group has one such cell.
2. Every group is a full rectangle, so from that corner walk down the first column to find the last row, and right along the first row to find the last column.
3. Record `[r1, c1, r2, c2]`. No visited array is needed and the input is not changed.

## Complexity
- Time: O(m * n). The walks only cover the first row and first column of each group.
- Space: O(1) besides the output.
