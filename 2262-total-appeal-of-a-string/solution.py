class Solution:
    def appealSum(self, s: str) -> int:
        last = {}      # character -> index of its latest occurrence
        ending = 0     # total appeal of all substrings ending at index i
        total = 0
        for i, ch in enumerate(s):
            ending += i - last.get(ch, -1)
            last[ch] = i
            total += ending
        return total
