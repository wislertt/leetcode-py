class Solution:
    # Time: O(2^n)
    # Space: O(2^n) for the output
    def circular_permutation(self, n: int, start: int) -> list[int]:
        # XOR with start keeps the Gray code's one-bit steps and moves its first value to start
        return [start ^ i ^ (i >> 1) for i in range(1 << n)]
