# 3732. Maximum Product of Three Elements After One Replacement (Medium)

https://leetcode.com/problems/maximum-product-of-three-elements-after-one-replacement/

Replace exactly one element with any integer in `[-10^5, 10^5]`, then return the maximum product of any three elements at distinct indices.

## Approach
1. Pick two elements `x` and `y` to keep, and replace some third element with `10^5` or `-10^5`, whichever makes the product `x * y * (+/-10^5)` non-negative. That gives `|x| * |y| * 10^5`.
2. No product of three values can beat this, since every value has absolute value at most `10^5`.
3. So the answer is the two largest absolute values multiplied together and by `10^5`, found in one pass.

## Complexity
- Time: O(n).
- Space: O(1).
