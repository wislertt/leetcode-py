from collections import Counter


class Solution:
    # Time: O(n)
    # Space: O(1)
    def balanced_string(self, s: str) -> int:
        limit = len(s) // 4
        outside = Counter(s)
        if all(count <= limit for count in outside.values()):
            return 0
        best = len(s)
        left = 0
        for right, char in enumerate(s):
            outside[char] -= 1
            while all(count <= limit for count in outside.values()):
                best = min(best, right - left + 1)
                outside[s[left]] += 1
                left += 1
        return best
