class Solution:
    # Time: O(n)
    # Space: O(1)
    def stone_game_viii(self, stones: list[int]) -> int:
        # Removing x stones scores prefix[x], and the next player must remove a longer prefix
        prefix = sum(stones)
        best = prefix
        for i in range(len(stones) - 1, 1, -1):
            prefix -= stones[i]
            best = max(best, prefix - best)
        return best
