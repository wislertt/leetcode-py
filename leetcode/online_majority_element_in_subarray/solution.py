from bisect import bisect_left, bisect_right
from collections import defaultdict


class MajorityChecker:
    # Time: O(n)
    # Space: O(n)
    def __init__(self, arr: list[int]) -> None:
        self.size = len(arr)
        self.positions: defaultdict[int, list[int]] = defaultdict(list)
        for i, value in enumerate(arr):
            self.positions[value].append(i)

        # Each segment tree node holds a Boyer-Moore vote: (candidate, surplus)
        self.votes: list[tuple[int, int]] = [(-1, 0)] * self.size + [(value, 1) for value in arr]
        for node in range(self.size - 1, 0, -1):
            self.votes[node] = self._merge(self.votes[2 * node], self.votes[2 * node + 1])

    # Time: O(log n)
    # Space: O(1)
    def query(self, left: int, right: int, threshold: int) -> int:
        vote = (-1, 0)
        lo, hi = left + self.size, right + self.size + 1
        while lo < hi:
            if lo % 2:
                vote = self._merge(vote, self.votes[lo])
                lo += 1
            if hi % 2:
                hi -= 1
                vote = self._merge(vote, self.votes[hi])
            lo //= 2
            hi //= 2

        candidate, surplus = vote
        if surplus == 0:
            return -1
        indices = self.positions[candidate]
        count = bisect_right(indices, right) - bisect_left(indices, left)
        return candidate if count >= threshold else -1

    # Time: O(1)
    # Space: O(1)
    @staticmethod
    def _merge(a: tuple[int, int], b: tuple[int, int]) -> tuple[int, int]:
        if a[0] == b[0]:
            return a[0], a[1] + b[1]
        return (a[0], a[1] - b[1]) if a[1] >= b[1] else (b[0], b[1] - a[1])
