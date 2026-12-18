from typing import List


class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)
        pn = [0] * (n + 1)
        pc = [0] * (n + 1)
        for i in range(n):
            pn[i + 1] = pn[i] + nums[i]
            pc[i + 1] = pc[i] + cost[i]
        total = pc[n]
        # dp[l] = min cost to split nums[l:], where the k * i term is
        # counted as k * (cost of everything from each subarray start to the end).
        dp = [0] * (n + 1)
        for l in range(n - 1, -1, -1):
            base = k * (total - pc[l])
            best = None
            for r in range(l + 1, n + 1):
                val = pn[r] * (pc[r] - pc[l]) + dp[r]
                if best is None or val < best:
                    best = val
            dp[l] = best + base
        return dp[0]
