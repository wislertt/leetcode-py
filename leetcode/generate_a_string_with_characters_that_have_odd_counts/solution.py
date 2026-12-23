class Solution:
    # Time: O(n)
    # Space: O(n)
    def generate_the_string(self, n: int) -> str:
        if n % 2:
            return "a" * n
        return "a" * (n - 1) + "b"
