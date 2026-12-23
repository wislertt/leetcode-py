class Solution:
    # Time: O(n)
    # Space: O(1)
    def num_sub(self, s: str) -> int:
        mod = 1_000_000_007
        run = total = 0
        for char in s:
            run = run + 1 if char == "1" else 0
            total = (total + run) % mod
        return total
