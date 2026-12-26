# 3842. Toggle Light Bulbs (Easy)

https://leetcode.com/problems/toggle-light-bulbs/

There are 100 light bulbs, all off. Each number in `bulbs` toggles that bulb. Return the bulbs that are on at the end, in ascending order.

## Approach
1. Keep a set of the bulbs that are currently on.
2. For each number, remove it from the set if it is there (switch off), otherwise add it (switch on).
3. Return the set sorted.

## Complexity
- Time: O(n log n), for sorting at most n lit bulbs.
- Space: O(n).
