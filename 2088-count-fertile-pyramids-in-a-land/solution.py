from typing import List


class Solution:
    def countPyramids(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])

        def count(rows: List[List[int]]) -> int:
            # h[j] = height of the largest pyramid with apex at (row, j),
            # built from rows below it (in the given order).
            total = 0
            below = [0] * n
            for r in range(len(rows) - 1, -1, -1):
                row = rows[r]
                cur = [0] * n
                for j in range(n):
                    if row[j]:
                        if r == len(rows) - 1 or j == 0 or j == n - 1:
                            cur[j] = 1
                        else:
                            cur[j] = 1 + min(below[j - 1], below[j], below[j + 1])
                        total += cur[j] - 1
                below = cur
            return total

        return count(grid) + count(grid[::-1])
