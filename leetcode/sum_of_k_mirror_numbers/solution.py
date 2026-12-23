from itertools import count


class Solution:
    # Time: O(sqrt(v) * log v), v is the n-th k-mirror number (v depends on n and k)
    # Space: O(log v)
    def k_mirror(self, k: int, n: int) -> int:
        total = 0
        found = 0
        for length in count(1):
            half = (length + 1) // 2
            for root in range(10 ** (half - 1), 10**half):
                digits = str(root)
                value = int(digits + digits[::-1][length % 2 :])

                rest, mirrored = value, 0
                while rest:
                    rest, digit = divmod(rest, k)
                    mirrored = mirrored * k + digit

                if mirrored == value:
                    total += value
                    found += 1
                    if found == n:
                        return total
        return total
