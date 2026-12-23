class Solution:
    # Time: O(log max_sum)
    # Space: O(1)
    def max_value(self, n: int, index: int, max_sum: int) -> int:
        def side_sum(length: int, peak: int) -> int:
            # Values fall from peak - 1 by one per step, then stay at 1
            falling = min(length, peak - 1)
            return falling * (2 * peak - falling - 1) // 2 + length - falling

        low, high = 1, max_sum
        while low < high:
            mid = (low + high + 1) // 2
            if mid + side_sum(index, mid) + side_sum(n - index - 1, mid) <= max_sum:
                low = mid
            else:
                high = mid - 1
        return low
