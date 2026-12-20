from typing import List


class Solution:
    def subArrayRanges(self, nums: List[int]) -> int:
        # sum of ranges = sum over subarrays of max - sum over subarrays of min
        n = len(nums)

        def contribution(better) -> int:
            # total of nums[i] * (number of subarrays where nums[i] is the
            # chosen extreme), using a monotonic stack with a sentinel pass.
            total = 0
            stack: List[int] = []
            for right in range(n + 1):
                while stack and (right == n or better(nums[right], nums[stack[-1]])):
                    mid = stack.pop()
                    left = stack[-1] if stack else -1
                    total += nums[mid] * (mid - left) * (right - mid)
                stack.append(right)
            return total

        max_sum = contribution(lambda a, b: a > b)
        min_sum = contribution(lambda a, b: a < b)
        return max_sum - min_sum
