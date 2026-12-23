class Solution:
    # Time: O(n + k), as every value after the first transform is at most 1000
    # Space: O(n)
    def get_lucky(self, s: str, k: int) -> int:
        digits = "".join(str(ord(char) - ord("a") + 1) for char in s)
        total = sum(int(digit) for digit in digits)
        for _ in range(k - 1):
            total = sum(int(digit) for digit in str(total))
        return total
