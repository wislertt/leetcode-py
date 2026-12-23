class Solution:
    # Time: O(1)
    # Space: O(1)
    def min_operations(self, n: int) -> int:
        # Every element ends at n, so this is the sum of n - (2i + 1) over the lower half
        return n * n // 4
