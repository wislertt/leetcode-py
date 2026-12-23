class Solution:
    # Time: O(n log n), sorting both strings of length n
    # Space: O(n) for the two sorted lists
    def check_if_can_break(self, s1: str, s2: str) -> bool:
        first, second = sorted(s1), sorted(s2)
        return all(a >= b for a, b in zip(first, second, strict=True)) or all(
            b >= a for a, b in zip(first, second, strict=True)
        )
