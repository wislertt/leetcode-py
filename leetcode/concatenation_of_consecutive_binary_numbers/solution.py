class Solution:
    # Time: O(n)
    # Space: O(1)
    def concatenated_binary(self, n: int) -> int:
        mod = 1_000_000_007
        result = 0
        for i in range(1, n + 1):
            result = ((result << i.bit_length()) | i) % mod
        return result
