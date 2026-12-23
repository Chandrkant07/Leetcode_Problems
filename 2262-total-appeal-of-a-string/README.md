# 2262. Total Appeal of A String (Hard)

https://leetcode.com/problems/total-appeal-of-a-string/

The appeal of a string is its number of distinct characters. Return the total appeal of all substrings of `s`.

## Approach
1. Let `ending` be the total appeal of all substrings that end at index `i`. Moving to `i`, every substring ending at `i - 1` is extended by `s[i]`, and one new substring (`s[i]` alone) is added.
2. `s[i]` adds 1 only to substrings that do not already contain it: those starting after its previous occurrence `p` (`p = -1` if there is none). That is `i - p` substrings, so `ending += i - p`.
3. Sum `ending` over all `i`.

## Complexity
- Time: O(n).
- Space: O(1), at most 26 letters stored.
