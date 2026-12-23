class Solution:
    # Time: O(n^2 * k) for the partition DP, plus O(n^2) for the change costs
    # Space: O(n^2) for the change costs, plus O(n) for the DP row
    def palindrome_partition(self, s: str, k: int) -> int:
        n = len(s)

        # cost[i][j]: changes that make s[i..j] a palindrome
        cost = [[0] * n for _ in range(n)]
        for i in range(n - 2, -1, -1):
            for j in range(i + 1, n):
                inner = cost[i + 1][j - 1] if j - i > 1 else 0
                cost[i][j] = inner + (s[i] != s[j])

        # best[end]: fewest changes to split s[:end] into the current number of parts
        best = [0] + [cost[0][end] for end in range(n)]
        for parts in range(2, k + 1):
            # Descending end keeps best[start] for start < end at the previous part count
            for end in range(n, parts - 1, -1):
                best[end] = min(
                    best[start] + cost[start][end - 1] for start in range(parts - 1, end)
                )

        return best[n]
