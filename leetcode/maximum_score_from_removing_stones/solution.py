class Solution:
    # Time: O(1)
    # Space: O(1)
    def maximum_score(self, a: int, b: int, c: int) -> int:
        total = a + b + c
        return min(total // 2, total - max(a, b, c))
