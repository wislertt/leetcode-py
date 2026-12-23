class Solution:
    # Time: O(n)
    # Space: O(1)
    def min_cost_to_move_chips(self, position: list[int]) -> int:
        # Moves of 2 are free, so only the parity of a position matters
        odd = sum(p % 2 for p in position)
        return min(odd, len(position) - odd)
