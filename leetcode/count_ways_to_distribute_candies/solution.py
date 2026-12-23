class Solution:
    # Time: O(n * k)
    # Space: O(k)
    def ways_to_distribute(self, n: int, k: int) -> int:
        mod = 1_000_000_007
        # ways[j] is the Stirling number of the second kind S(i, j) after i candies
        ways = [1] + [0] * k
        for i in range(1, n + 1):
            for j in range(min(i, k), 0, -1):
                ways[j] = (ways[j] * j + ways[j - 1]) % mod
            ways[0] = 0
        return ways[k]
