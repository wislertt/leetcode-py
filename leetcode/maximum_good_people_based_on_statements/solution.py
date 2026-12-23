class Solution:
    # Time: O(n^2 + n * 2^n)
    # Space: O(n)
    def maximum_good(self, statements: list[list[int]]) -> int:
        says_good = [sum(1 << j for j, v in enumerate(row) if v == 1) for row in statements]
        says_bad = [sum(1 << j for j, v in enumerate(row) if v == 0) for row in statements]
        people = range(len(statements))

        best = 0
        for good in range(1 << len(statements)):
            if good.bit_count() > best and all(
                good & says_good[i] == says_good[i] and not good & says_bad[i]
                for i in people
                if good >> i & 1
            ):
                best = good.bit_count()
        return best
