from bisect import bisect_left
from itertools import accumulate


class Solution:
    # Time: O(n log n)
    # Space: O(n)
    def maximum_beauty(
        self, flowers: list[int], new_flowers: int, target: int, full: int, partial: int
    ) -> int:
        gardens = sorted(min(count, target) for count in flowers)
        n = len(gardens)
        prefix = [0, *accumulate(gardens)]
        complete = bisect_left(gardens, target)

        best = 0
        level_count = complete
        # Keep the top `top` gardens complete and raise the minimum of the others
        for top in range(n - complete, n + 1):
            rest = n - top
            remaining = new_flowers - (top * target - (prefix[n] - prefix[rest]))
            if remaining < 0:
                break
            if rest == 0:
                best = max(best, top * full)
                continue
            level_count = min(level_count, rest)
            while gardens[level_count - 1] * level_count - prefix[level_count] > remaining:
                level_count -= 1
            lowest = min(target - 1, (remaining + prefix[level_count]) // level_count)
            best = max(best, top * full + lowest * partial)
        return best
