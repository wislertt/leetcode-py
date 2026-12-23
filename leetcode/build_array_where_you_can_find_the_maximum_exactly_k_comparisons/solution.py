class Solution:
    # Time: O(n * m * k)
    # Space: O(m * k)
    def num_of_arrays(self, n: int, m: int, k: int) -> int:
        if k == 0:
            return 0
        mod = 1_000_000_007
        # dp[v][c]: arrays with maximum v + 1 and search cost c + 1
        dp = [[1] + [0] * (k - 1) for _ in range(m)]
        for _ in range(n - 1):
            prefix = [0] * k
            for v, row in enumerate(dp):
                updated = [((v + 1) * row[0]) % mod]
                updated.extend(((v + 1) * row[c] + prefix[c - 1]) % mod for c in range(1, k))
                prefix = [(total + ways) % mod for total, ways in zip(prefix, row, strict=True)]
                dp[v] = updated
        return sum(row[k - 1] for row in dp) % mod
