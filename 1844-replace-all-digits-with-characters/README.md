# 1844. Replace All Digits with Characters (Easy)

https://leetcode.com/problems/replace-all-digits-with-characters/

Given a string with letters at even indices and digits at odd indices, replace each digit `s[i]` with the letter that is `s[i]` positions after `s[i-1]`.

## Approach
1. Turn the string into a list of characters so it can be changed in place.
2. Walk the odd indices `1, 3, 5, ...`; for each, compute `chr(ord(s[i-1]) + int(s[i]))` and write it back.
3. Join the list back into a string.

## Complexity
- Time: O(n), n = length of `s`.
- Space: O(n) for the character list.
