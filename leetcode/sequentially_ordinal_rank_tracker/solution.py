import heapq


class SORTracker:
    # Two heaps: _best holds one entry per get() so far (worst on top), _rest the others.
    # Names are at most 10 characters, so building and comparing a key is O(1).

    # Time: O(1)
    # Space: O(1)
    def __init__(self) -> None:
        self._best: list[tuple[int, tuple[int, ...], str]] = []
        self._rest: list[tuple[int, str]] = []

    # Time: O(log n)
    # Space: O(1), O(n) for all n stored locations
    def add(self, name: str, score: int) -> None:
        # Negated codes with a trailing 0 reverse the name order, prefixes included
        reverse_name = (*(-ord(char) for char in name), 0)
        worst_score, _, worst_name = heapq.heappushpop(self._best, (score, reverse_name, name))
        heapq.heappush(self._rest, (-worst_score, worst_name))

    # Time: O(log n)
    # Space: O(1)
    def get(self) -> str:
        negated_score, name = heapq.heappop(self._rest)
        reverse_name = (*(-ord(char) for char in name), 0)
        heapq.heappush(self._best, (-negated_score, reverse_name, name))
        return name
