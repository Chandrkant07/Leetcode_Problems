from typing import List


class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        # Replace some third element with +/-10^5 (sign chosen to make the
        # product positive); the best pair is the two largest absolute values.
        a = b = 0
        for x in nums:
            v = abs(x)
            if v > a:
                a, b = v, a
            elif v > b:
                b = v
        return a * b * 100000
