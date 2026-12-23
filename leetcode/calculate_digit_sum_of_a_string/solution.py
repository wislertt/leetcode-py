class Solution:
    # Time: O(n)
    # Space: O(n)
    def digit_sum(self, s: str, k: int) -> str:
        while len(s) > k:
            s = "".join(str(sum(map(int, s[i : i + k]))) for i in range(0, len(s), k))
        return s
