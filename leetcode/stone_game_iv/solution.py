class Solution:
    # Time: O(n * sqrt(n))
    # Space: O(n)
    def winner_square_game(self, n: int) -> bool:
        wins = [False] * (n + 1)
        # From each losing position, every position one square above it is winning
        for stones in range(n + 1):
            if wins[stones]:
                continue
            root = 1
            while stones + root * root <= n:
                wins[stones + root * root] = True
                root += 1
        return wins[n]
