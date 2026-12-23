class Solution:
    # Time: O(n)
    # Space: O(1)
    def add_rungs(self, rungs: list[int], dist: int) -> int:
        added = 0
        previous = 0
        for rung in rungs:
            added += (rung - previous - 1) // dist
            previous = rung
        return added
