class Solution:
    # Time: O(n)
    # Space: O(1)
    def minimum_moves(self, s: str) -> int:
        moves = 0
        covered_until = 0
        for i, char in enumerate(s):
            if char == "X" and i >= covered_until:
                moves += 1
                covered_until = i + 3
        return moves
