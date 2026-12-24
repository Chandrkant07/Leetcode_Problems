# 319. Bulb Switcher (Medium)

https://leetcode.com/problems/bulb-switcher/

There are `n` bulbs, all off. In round `i` every `i`-th bulb is toggled. Return how many bulbs are on after `n` rounds.

## Approach
1. Bulb `i` is toggled once for each divisor of `i`, so it ends on only if `i` has an odd number of divisors.
2. Divisors come in pairs `(d, i / d)`, except when `d * d == i`. So only perfect squares have an odd count.
3. The number of perfect squares from 1 to `n` is `floor(sqrt(n))`. `math.isqrt` computes it exactly, with no floating-point error.

## Complexity
- Time: O(1) for the given limits (one integer square root).
- Space: O(1).
