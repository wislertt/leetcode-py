class Solution:
    # Time: O(log n)
    # Space: O(log n)
    def base_neg2(self, n: int) -> str:
        if n == 0:
            return "0"

        digits: list[str] = []
        while n:
            digit = n & 1
            digits.append(str(digit))
            n = (n - digit) // -2
        return "".join(reversed(digits))
