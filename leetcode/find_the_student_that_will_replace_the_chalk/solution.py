class Solution:
    # Time: O(n)
    # Space: O(1)
    def chalk_replacer(self, chalk: list[int], k: int) -> int:
        k %= sum(chalk)
        for student, pieces in enumerate(chalk):
            if k < pieces:
                return student
            k -= pieces
        raise AssertionError("unreachable: k is below the sum of chalk")
