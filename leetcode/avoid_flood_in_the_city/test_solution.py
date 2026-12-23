import pytest

from leetcode_py import logged_test

from .helpers import assert_avoid_flood, run_avoid_flood
from .solution import Solution


class TestAvoidFloodInTheCity:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "rains, expected",
        [
            ([1, 2, 3, 4], [-1, -1, -1, -1]),
            ([1, 2, 0, 0, 2, 1], [-1, -1, 2, 1, -1, -1]),
            ([1, 2, 0, 1, 2], []),
            ([0], [1]),
            ([1], [-1]),
            ([1, 1], []),
            ([1, 0, 1], [-1, 1, -1]),
            ([0, 1, 1], []),
            ([1, 0, 2, 0, 2, 1], [-1, 1, -1, 2, -1, -1]),
            ([1, 2, 0, 0, 1, 2], [-1, -1, 1, 2, -1, -1]),
            ([69, 0, 0, 0, 69], [-1, 69, 1, 1, -1]),
            ([0, 0, 0], [1, 1, 1]),
            ([1000000000, 0, 1000000000], [-1, 1000000000, -1]),
            ([1, 2, 0, 2, 3, 0, 1], [-1, -1, 2, -1, -1, 1, -1]),
            ([2, 3, 0, 0, 3, 1, 0, 1, 0, 2, 2], []),
        ],
    )
    def test_avoid_flood(self, rains: list[int], expected: list[int]):
        result = run_avoid_flood(Solution, rains)
        assert_avoid_flood(result, expected, rains)

    @pytest.mark.parametrize(
        "rains, expected",
        [
            (list(range(1, 100_001)), [-1] * 100_000),
            ([10**9, 0] * 50_000, [*[-1, 10**9] * 49_999, -1, 1]),
            ([0] * 100_000, [1] * 100_000),
            ([*range(1, 50_001), *[0] * 49_998, 1, 1], []),
            (
                [*range(1, 25_001), *[0] * 25_000, *range(25_000, 0, -1)],
                [*[-1] * 25_000, *range(25_000, 0, -1), *[-1] * 25_000],
            ),
        ],
    )
    def test_avoid_flood_near_limits(self, rains: list[int], expected: list[int]):
        result = run_avoid_flood(Solution, rains)
        assert_avoid_flood(result, expected, rains)
