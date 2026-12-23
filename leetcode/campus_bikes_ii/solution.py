class Solution:
    # Time: O(m * 2^m)
    # Space: O(2^m)
    def assign_bikes(self, workers: list[list[int]], bikes: list[list[int]]) -> int:
        n, m = len(workers), len(bikes)
        unreached = n * 2000
        dp = [unreached] * (1 << m)
        dp[0] = 0
        ans = unreached
        for mask in range(1 << m):
            i = mask.bit_count()
            if i == n:
                ans = min(ans, dp[mask])
            if i >= n:
                continue
            wx, wy = workers[i]
            for j, (bx, by) in enumerate(bikes):
                if not mask >> j & 1:
                    taken = mask | 1 << j
                    dp[taken] = min(dp[taken], dp[mask] + abs(wx - bx) + abs(wy - by))
        return ans
