from math import gcd


class Solution:
    # Time: O(n^2 / g + log n), n = len(s), g = gcd(b, n)
    # Space: O(n)
    def find_lex_smallest_string(self, s: str, a: int, b: int) -> str:
        n = len(s)
        step = gcd(a, 10)
        # an odd b moves odd indices to even ones, so both parities can be added to
        parities = (0, 1) if b % 2 else (1,)
        best = s
        for start in range(0, n, gcd(b, n)):
            digits = [int(c) for c in s[start:] + s[:start]]
            for parity in parities:
                # adding a repeatedly can lower this digit to its remainder mod step
                shift = digits[parity] % step - digits[parity]
                digits[parity::2] = [(d + shift) % 10 for d in digits[parity::2]]
            best = min(best, "".join(map(str, digits)))
        return best
