class Solution:
    # Time: O(n)
    # Space: O(1)
    def min_swaps(self, data: list[int]) -> int:
        total = sum(data)
        in_window = 0
        best = 0
        for right, value in enumerate(data):
            in_window += value
            if right >= total:
                in_window -= data[right - total]
            best = max(best, in_window)
        return total - best
