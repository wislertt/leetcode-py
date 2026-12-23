from bisect import bisect_left


class Solution:
    # Time: O(n log n + n * k)
    # Space: O(n)
    def max_value(self, events: list[list[int]], k: int) -> int:
        ordered = sorted(events, key=lambda event: event[1])
        ends = [end for _, end, _ in ordered]
        # prior[i] counts the events that end before event i starts
        prior = [bisect_left(ends, start) for start, _, _ in ordered]
        # best[i] is the top value using the first i events
        best = [0] * (len(ordered) + 1)
        for _ in range(k):
            row = [0]
            for count, (_, _, value) in zip(prior, ordered, strict=True):
                row.append(max(row[-1], best[count] + value))
            best = row
        return best[-1]
