from typing import List


class Solution:
    def findFarmland(self, land: List[List[int]]) -> List[List[int]]:
        m, n = len(land), len(land[0])
        groups = []

        for r in range(m):
            for c in range(n):
                # Only a top-left corner has no farmland above it or to its left.
                if land[r][c] == 0:
                    continue
                if r > 0 and land[r - 1][c] == 1:
                    continue
                if c > 0 and land[r][c - 1] == 1:
                    continue

                # Groups are rectangles, so walk down and right to the far corner.
                r2, c2 = r, c
                while r2 + 1 < m and land[r2 + 1][c] == 1:
                    r2 += 1
                while c2 + 1 < n and land[r][c2 + 1] == 1:
                    c2 += 1
                groups.append([r, c, r2, c2])

        return groups
