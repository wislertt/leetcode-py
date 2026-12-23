class Solution:
    # Time: O(n)
    # Space: O(n) for the reversed copy
    def remove_palindrome_sub(self, s: str) -> int:
        # All 'a's then all 'b's are each palindromes, so two steps always suffice
        return 1 if s == s[::-1] else 2
