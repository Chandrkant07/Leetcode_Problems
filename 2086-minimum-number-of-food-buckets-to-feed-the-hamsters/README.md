# 2086. Minimum Number of Food Buckets to Feed the Hamsters (Medium)

https://leetcode.com/problems/minimum-number-of-food-buckets-to-feed-the-hamsters/

Place buckets on empty cells so every hamster `H` has a bucket directly to its left or right. Return the minimum buckets, or -1 if impossible.

## Approach
Greedy, left to right. For each hamster not already fed by a bucket on its left, prefer placing a bucket on its right (it may also feed the next hamster). If the right is not empty, use the left empty cell. If neither is possible, return -1.

## Complexity
- Time: O(n).
- Space: O(n) for the mutable copy of the string.
