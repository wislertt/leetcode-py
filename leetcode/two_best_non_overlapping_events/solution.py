from bisect import bisect_right


class Solution:
    # Time: O(n log n)
    # Space: O(n)
    def max_two_events(self, events: list[list[int]]) -> int:
        by_start = sorted(events)
        starts = [start for start, _, _ in by_start]
        # suffix_best[i] is the largest value among by_start[i:]
        suffix_best = [0] * (len(by_start) + 1)
        for i in range(len(by_start) - 1, -1, -1):
            suffix_best[i] = max(suffix_best[i + 1], by_start[i][2])
        return max(value + suffix_best[bisect_right(starts, end)] for _, end, value in by_start)
