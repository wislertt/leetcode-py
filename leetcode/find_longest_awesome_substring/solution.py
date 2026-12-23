class Solution:
    # Time: O(n * d + 2^d), n = len(s), d = 10 digits
    # Space: O(2^d)
    def longest_awesome(self, s: str) -> int:
        n = len(s)
        first = [n] * 1024
        first[0] = -1
        mask = 0
        best = 0
        for i, digit in enumerate(s):
            mask ^= 1 << int(digit)
            best = max(best, i - first[mask])
            for bit in range(10):
                best = max(best, i - first[mask ^ (1 << bit)])
            first[mask] = min(first[mask], i)
        return best
