class Solution:
    # Time: O(n^2)
    # Space: O(n)
    def stone_game_vii(self, stones: list[int]) -> int:
        n = len(stones)
        # best[j]: margin of the player to move on stones[i..j]
        best = [0] * n
        for i in range(n - 2, -1, -1):
            total = stones[i]
            for j in range(i + 1, n):
                total += stones[j]
                best[j] = max(total - stones[i] - best[j], total - stones[j] - best[j - 1])
        return best[-1]
