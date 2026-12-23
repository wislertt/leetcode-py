class Solution:
    # Time: O(1)
    # Space: O(1)
    def xor_operation(self, n: int, start: int) -> int:
        # nums is 2 * (half + i) plus the parity of start, so XOR a run of consecutive integers
        half = start >> 1
        last_bit = start & n & 1

        def prefix_xor(x: int) -> int:
            return (x, 1, x + 1, 0)[x % 4]

        return ((prefix_xor(half - 1) ^ prefix_xor(half + n - 1)) << 1) | last_bit
