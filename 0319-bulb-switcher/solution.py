from math import isqrt


class Solution:
    def bulbSwitch(self, n: int) -> int:
        # Bulb i is toggled once per divisor, so it ends on only if i has an
        # odd number of divisors, i.e. i is a perfect square.
        return isqrt(n)
