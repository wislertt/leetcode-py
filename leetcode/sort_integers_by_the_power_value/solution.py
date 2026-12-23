class Solution:
    # n = hi - lo + 1, m = distinct chain values visited
    # Time: O(m + n log n)
    # Space: O(m + n)
    def get_kth(self, lo: int, hi: int, k: int) -> int:
        power: dict[int, int] = {1: 0}

        def steps(x: int) -> int:
            path: list[int] = []
            while x not in power:
                path.append(x)
                x = x // 2 if x % 2 == 0 else 3 * x + 1
            total = power[x]
            for value in reversed(path):
                total += 1
                power[value] = total
            return total

        return sorted(range(lo, hi + 1), key=lambda x: (steps(x), x))[k - 1]
