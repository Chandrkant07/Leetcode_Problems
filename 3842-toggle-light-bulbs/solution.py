from typing import List


class Solution:
    def toggleLightBulbs(self, bulbs: List[int]) -> List[int]:
        # "on" holds the bulbs that are currently lit.
        # Toggling a bulb removes it if present, otherwise adds it.
        on = set()
        for bulb in bulbs:
            if bulb in on:
                on.remove(bulb)
            else:
                on.add(bulb)
        return sorted(on)
