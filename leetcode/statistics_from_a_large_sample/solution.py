from bisect import bisect_left
from itertools import accumulate


class Solution:
    # Time: O(k), k = len(count)
    # Space: O(k)
    def sample_stats(self, count: list[int]) -> list[float]:
        prefix = list(accumulate(count))
        size = prefix[-1]

        minimum = bisect_left(prefix, 1)
        maximum = bisect_left(prefix, size)
        mean = sum(value * freq for value, freq in enumerate(count)) / size
        lower_middle = bisect_left(prefix, (size + 1) // 2)
        upper_middle = bisect_left(prefix, size // 2 + 1)
        median = (lower_middle + upper_middle) / 2
        mode = count.index(max(count))

        return [float(minimum), float(maximum), mean, median, float(mode)]
