class Solution:
    # Time: O(n * log(M / eps)), M = max(buckets), eps = 1e-6 search width
    # Space: O(1)
    def equalize_water(self, buckets: list[int], loss: int) -> float:
        # Binary search the level: it is reachable iff the surplus covers the deficit after loss
        keep = (100 - loss) / 100
        low, high = 0.0, float(max(buckets))
        while high - low > 1e-6:
            level = (low + high) / 2
            balance = 0.0
            for water in buckets:
                diff = water - level
                balance += diff * keep if diff > 0 else diff
            if balance >= 0:
                low = level
            else:
                high = level
        return low
