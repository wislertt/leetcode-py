class Solution:
    # Time: O(n)
    # Space: O(1)
    def min_flips(self, target: str) -> int:
        flips = 0
        current = "0"
        for bit in target:
            if bit != current:
                flips += 1
                current = bit
        return flips
