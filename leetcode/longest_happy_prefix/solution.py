class Solution:
    # Time: O(n)
    # Space: O(n)
    def longest_prefix(self, s: str) -> str:
        # KMP failure function: border[i] is the longest happy prefix length of s[:i + 1]
        border = [0] * len(s)
        k = 0
        for i in range(1, len(s)):
            while k and s[i] != s[k]:
                k = border[k - 1]
            if s[i] == s[k]:
                k += 1
            border[i] = k
        return s[:k]
