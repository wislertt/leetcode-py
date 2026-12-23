from math import perm


class Solution:
    # Time: O(log n), at most 10 digits with at most 10 choices each
    # Space: O(log n)
    def num_dup_digits_at_most_n(self, n: int) -> int:
        digits = [int(c) for c in str(n + 1)]
        size = len(digits)

        # Numbers with distinct digits that are shorter than n + 1
        distinct = sum(9 * perm(9, length - 1) for length in range(1, size))

        # Numbers of the same length: share a prefix with n + 1, then take a smaller digit
        used: set[int] = set()
        for i, digit in enumerate(digits):
            choices = sum(d not in used for d in range(0 if i else 1, digit))
            distinct += choices * perm(9 - i, size - i - 1)
            if digit in used:
                break
            used.add(digit)

        return n - distinct
