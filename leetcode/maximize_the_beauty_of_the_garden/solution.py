class Solution:
    # Time: O(n)
    # Space: O(n)
    def maximum_beauty(self, flowers: list[int]) -> int:
        # first_positive[v]: sum of positive flowers up to and including the first v
        first_positive: dict[int, int] = {}
        positive = 0
        best: int | None = None
        for value in flowers:
            if value in first_positive:
                total = 2 * value + positive - first_positive[value]
                best = total if best is None else max(best, total)
            positive += max(value, 0)
            first_positive.setdefault(value, positive)
        assert best is not None
        return best
