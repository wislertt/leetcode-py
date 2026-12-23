class Solution:
    # Time: O(n)
    # Space: O(1)
    def count_homogenous(self, s: str) -> int:
        mod = 1_000_000_007
        total = run = 0
        prev = ""
        for char in s:
            run = run + 1 if char == prev else 1
            prev = char
            total += run
        return total % mod
