class Solution:
    # Time: O(n)
    # Space: O(n)
    def break_palindrome(self, palindrome: str) -> str:
        n = len(palindrome)
        if n == 1:
            return ""
        # the middle of an odd length is skipped: changing it alone keeps a palindrome
        for i in range(n // 2):
            if palindrome[i] != "a":
                return f"{palindrome[:i]}a{palindrome[i + 1 :]}"
        return f"{palindrome[:-1]}b"
