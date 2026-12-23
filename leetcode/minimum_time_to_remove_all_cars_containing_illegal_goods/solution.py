class Solution:
    # Time: O(n)
    # Space: O(1)
    def minimum_time(self, s: str) -> int:
        n = len(s)
        best = n
        left = 0  # cheapest way to clear every illegal car in the prefix
        for i, car in enumerate(s):
            if car == "1":
                left = min(left + 2, i + 1)
            best = min(best, left + n - 1 - i)
        return best
