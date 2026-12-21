from functools import lru_cache


class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        n1, n2 = len(s1), len(s2)

        @lru_cache(maxsize=None)
        def dfs(i: int, j: int, diff: int) -> bool:
            # diff = (chars covered by s1) - (chars covered by s2)
            if i == n1 and j == n2:
                return diff == 0
            if i < n1 and s1[i].isdigit():
                k, val = i, 0
                while k < n1 and s1[k].isdigit():
                    val = val * 10 + int(s1[k])
                    k += 1
                    if dfs(k, j, diff + val):
                        return True
                return False
            if j < n2 and s2[j].isdigit():
                k, val = j, 0
                while k < n2 and s2[k].isdigit():
                    val = val * 10 + int(s2[k])
                    k += 1
                    if dfs(i, k, diff - val):
                        return True
                return False
            if diff > 0:
                return j < n2 and dfs(i, j + 1, diff - 1)
            if diff < 0:
                return i < n1 and dfs(i + 1, j, diff + 1)
            return i < n1 and j < n2 and s1[i] == s2[j] and dfs(i + 1, j + 1, 0)

        return dfs(0, 0, 0)
