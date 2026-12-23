from collections import Counter


class Solution:
    # Time: O(n * 2^n) to sort the sums, then halving rounds add O(2^n + n)
    # Space: O(2^n + n)
    def recover_array(self, n: int, sums: list[int]) -> list[int]:
        remaining = sorted(sums)
        result: list[int] = []
        for _ in range(n):
            diff = remaining[1] - remaining[0]
            counts = Counter(remaining)
            low: list[int] = []
            high: list[int] = []
            for value in remaining:
                if counts[value]:
                    counts[value] -= 1
                    counts[value + diff] -= 1
                    low.append(value)
                    high.append(value + diff)
            # The half holding the empty subset (0) is the one without this element
            if 0 in low:
                result.append(diff)
                remaining = low
            else:
                result.append(-diff)
                remaining = high
        return result
