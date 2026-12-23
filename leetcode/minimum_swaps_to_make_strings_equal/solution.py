class Solution:
    # Time: O(n)
    # Space: O(1)
    def minimum_swap(self, s1: str, s2: str) -> int:
        xy = yx = 0
        for a, b in zip(s1, s2, strict=True):
            if a == "x" and b == "y":
                xy += 1
            elif a == "y" and b == "x":
                yx += 1
        if (xy + yx) % 2:
            return -1
        # A same-type pair takes one swap, a leftover xy and yx take two.
        return xy // 2 + yx // 2 + 2 * (xy % 2)
