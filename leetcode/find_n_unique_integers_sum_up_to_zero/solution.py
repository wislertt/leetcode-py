class Solution:
    # Time: O(n)
    # Space: O(n) for the output
    def sum_zero(self, n: int) -> list[int]:
        # Values step by 2 and are symmetric around 0, so they cancel out
        return list(range(1 - n, n, 2))
