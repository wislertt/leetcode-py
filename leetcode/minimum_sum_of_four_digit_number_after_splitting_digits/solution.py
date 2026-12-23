class Solution:
    # Time: O(1)
    # Space: O(1)
    def minimum_sum(self, num: int) -> int:
        # The two smallest digits lead two two-digit numbers
        a, b, c, d = sorted(int(digit) for digit in str(num))
        return 10 * (a + b) + c + d
