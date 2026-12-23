class Solution:
    # Time: O(n)
    # Space: O(n)
    def max_value(self, n: str, x: int) -> str:
        digit = str(x)
        negative = n[0] == "-"
        for i in range(1 if negative else 0, len(n)):
            if (n[i] > digit) if negative else (n[i] < digit):
                return n[:i] + digit + n[i:]
        return n + digit
