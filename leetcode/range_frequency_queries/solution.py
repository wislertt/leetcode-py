from bisect import bisect_left, bisect_right


class RangeFreqQuery:
    # Time: O(n)
    # Space: O(n)
    def __init__(self, arr: list[int]) -> None:
        self.positions: dict[int, list[int]] = {}
        for index, num in enumerate(arr):
            self.positions.setdefault(num, []).append(index)

    # Time: O(log n)
    # Space: O(1)
    def query(self, left: int, right: int, value: int) -> int:
        indices = self.positions.get(value, [])
        return bisect_right(indices, right) - bisect_left(indices, left)
