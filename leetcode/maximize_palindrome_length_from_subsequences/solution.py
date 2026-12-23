class Solution:
    # Time: O((m + n)^2)
    # Space: O(m + n)
    def longest_palindrome(self, word1: str, word2: str) -> int:
        s = word1 + word2
        size = len(s)
        split = len(word1)
        # dp[j] is the longest palindromic subsequence of s[i..j] for the current i
        dp = [0] * size
        best = 0
        for i in range(size - 1, -1, -1):
            dp[i] = 1
            inner = 0
            for j in range(i + 1, size):
                below = dp[j]
                if s[i] == s[j]:
                    dp[j] = inner + 2
                    if i < split <= j:
                        best = max(best, dp[j])
                else:
                    dp[j] = max(below, dp[j - 1])
                inner = below
        return best
