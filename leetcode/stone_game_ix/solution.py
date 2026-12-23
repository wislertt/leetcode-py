class Solution:
    # Time: O(n)
    # Space: O(1)
    def stone_game_ix(self, stones: list[int]) -> bool:
        counts = [0, 0, 0]
        for stone in stones:
            counts[stone % 3] += 1
        zeros, ones, twos = counts
        # Each multiple of 3 only passes the turn, so just their parity matters
        if zeros % 2 == 0:
            return ones > 0 and twos > 0
        return abs(ones - twos) > 2
