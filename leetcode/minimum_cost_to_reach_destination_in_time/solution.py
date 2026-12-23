class Solution:
    # Time: O(maxTime * (n + E))
    # Space: O(maxTime * n)
    def min_cost(self, max_time: int, edges: list[list[int]], passing_fees: list[int]) -> int:
        n = len(passing_fees)
        unreached = 10**9
        # dp[t][city]: lowest fee total of a walk from city 0 that takes exactly t minutes
        dp = [[unreached] * n for _ in range(max_time + 1)]
        dp[0][0] = passing_fees[0]
        for t in range(1, max_time + 1):
            row = dp[t]
            for x, y, minutes in edges:
                if minutes > t:
                    continue
                prev = dp[t - minutes]
                if prev[x] + passing_fees[y] < row[y]:
                    row[y] = prev[x] + passing_fees[y]
                if prev[y] + passing_fees[x] < row[x]:
                    row[x] = prev[y] + passing_fees[x]
        best = min(row[n - 1] for row in dp)
        return best if best < unreached else -1
