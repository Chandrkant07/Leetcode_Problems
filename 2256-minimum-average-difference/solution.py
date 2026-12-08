from typing import List


class Solution:
    def minimumAverageDifference(self, nums: List[int]) -> int:
        n = len(nums)
        total = sum(nums)
        prefix = 0
        best_idx, best_diff = 0, float("inf")
        for i, x in enumerate(nums):
            prefix += x
            left = prefix // (i + 1)
            right = (total - prefix) // (n - i - 1) if i < n - 1 else 0
            diff = abs(left - right)
            if diff < best_diff:
                best_diff, best_idx = diff, i
        return best_idx
