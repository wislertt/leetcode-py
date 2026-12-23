class Solution:
    # Time: O(n)
    # Space: O(1) beyond the output
    def max_depth_after_split(self, seq: str) -> list[int]:
        # A bracket pair at depth d opens at an index of parity d - 1 and closes at the other parity
        return [i % 2 if char == "(" else 1 - i % 2 for i, char in enumerate(seq)]
