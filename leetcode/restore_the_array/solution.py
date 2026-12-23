class Solution:
    # Time: O(n * log k)
    # Space: O(n)
    def number_of_arrays(self, s: str, k: int) -> int:
        mod = 1_000_000_007
        n = len(s)
        ways = [0] * n + [1]
        for start in range(n - 1, -1, -1):
            if s[start] == "0":
                continue
            value = 0
            for end in range(start, n):
                value = value * 10 + int(s[end])
                if value > k:
                    break
                ways[start] = (ways[start] + ways[end + 1]) % mod
        return ways[0]
