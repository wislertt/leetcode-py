class Solution:
    # Nim theorem: the first player wins exactly when the xor of all piles is nonzero.
    # Time: O(n)
    # Space: O(1)
    def nim_game(self, piles: list[int]) -> bool:
        nim_sum = 0
        for stones in piles:
            nim_sum ^= stones
        return nim_sum != 0
