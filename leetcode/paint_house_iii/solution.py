class Solution:
    # Time: O(m * target * n)
    # Space: O(target * n)
    def min_cost(
        self, houses: list[int], cost: list[list[int]], m: int, n: int, target: int
    ) -> int:
        inf = 10**9
        # dp[k][c]: cheapest prefix with k + 1 neighborhoods that ends in color c
        dp = [[inf] * n for _ in range(target)]
        for c in range(n):
            if houses[0] in (0, c + 1):
                dp[0][c] = 0 if houses[0] else cost[0][c]

        for i in range(1, m):
            nxt = [[inf] * n for _ in range(target)]
            for k in range(min(i + 1, target)):
                # Two cheapest colors with one neighborhood fewer
                best, second, best_color = inf, inf, -1
                if k:
                    for c, value in enumerate(dp[k - 1]):
                        if value < best:
                            best, second, best_color = value, best, c
                        elif value < second:
                            second = value
                for c in range(n):
                    if houses[i] not in (0, c + 1):
                        continue
                    other = second if c == best_color else best
                    paint = 0 if houses[i] else cost[i][c]
                    nxt[k][c] = min(dp[k][c], other) + paint
            dp = nxt

        answer = min(dp[target - 1])
        return answer if answer < inf else -1
