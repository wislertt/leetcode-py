class Solution:
    # Time: O(1)
    # Space: O(1)
    def clumsy(self, n: int) -> int:
        if n <= 4:
            return (1, 2, 6, 7)[n - 1]
        # k * (k - 1) // (k - 2) == k + 1 for k >= 5, so each "+ (k + 1)" cancels the next product
        return n + (1, 2, 2, -1)[n % 4]
