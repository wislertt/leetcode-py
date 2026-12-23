class Solution:
    # Time: O(1)
    # Space: O(1)
    def min_flips(self, a: int, b: int, c: int) -> int:
        # a, b and c have at most 30 bits
        # one flip per wrong bit, plus one where a and b both set a bit that c lacks
        return ((a | b) ^ c).bit_count() + (a & b & ~c).bit_count()
