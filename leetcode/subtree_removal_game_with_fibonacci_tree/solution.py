class Solution:
    # Time: O(1)
    # Space: O(1)
    def find_game_winner(self, n: int) -> bool:
        # Grundy value of a root is the xor of (child value + 1); it is 0 only when n % 6 == 1
        return n % 6 != 1
