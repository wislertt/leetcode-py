class Solution:
    # Time: O(n)
    # Space: O(n)
    def check_palindrome_formation(self, a: str, b: str) -> bool:
        return self._can_form(a, b) or self._can_form(b, a)

    def _can_form(self, prefix_source: str, suffix_source: str) -> bool:
        left, right = 0, len(prefix_source) - 1
        while left < right and prefix_source[left] == suffix_source[right]:
            left += 1
            right -= 1
        return any(
            middle == middle[::-1]
            for middle in (s[left : right + 1] for s in (prefix_source, suffix_source))
        )
