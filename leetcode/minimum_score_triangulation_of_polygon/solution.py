class Solution:
    # Time: O(n^3)
    # Space: O(n^2)
    def min_score_triangulation(self, values: list[int]) -> int:
        n = len(values)
        # dp[i][j] = min score of the polygon with vertices i..j
        dp = [[0] * n for _ in range(n)]
        for i in range(n - 3, -1, -1):
            for j in range(i + 2, n):
                dp[i][j] = min(
                    dp[i][k] + dp[k][j] + values[i] * values[k] * values[j] for k in range(i + 1, j)
                )
        return dp[0][n - 1]
