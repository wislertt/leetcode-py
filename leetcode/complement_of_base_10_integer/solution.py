class Solution:
    # Time: O(log n)
    # Space: O(1)
    def bitwise_complement(self, n: int) -> int:
        # Zero has bit_length 0 but is written as one bit
        mask = (1 << max(n.bit_length(), 1)) - 1
        return n ^ mask
