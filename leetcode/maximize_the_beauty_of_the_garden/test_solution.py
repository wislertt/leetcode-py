import pytest

from leetcode_py import logged_test

from .helpers import assert_maximum_beauty, run_maximum_beauty
from .solution import Solution


class TestMaximizeTheBeautyOfTheGarden:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "flowers, expected",
        [
            ([1, 2, 3, 1, 2], 8),
            ([100, 1, 1, -3, 1], 3),
            ([-1, -2, 0, -1], -2),
            ([0, 0], 0),
            ([-10000, -10000], -20000),
            ([10000, 10000], 20000),
            ([5, -1, -2, 5], 10),
            ([1, 2, 3, 4, 5, 1], 16),
            ([-5, 10, 20, -5], 20),
            ([3, 3, 3, 3], 12),
            ([1, 2, 2, 1], 6),
            ([-3, -3, -1, -1], -2),
            ([7, -8, 9, -8, 7], 23),
            ([2, 100, 100, 3, 2], 207),
            ([0, -6, -5, 5, 6, -4, -4, -3], -8),
            ([-3, 3, 1, 6, -5, 4, -3, 4, 3], 21),
            ([4, 0, -4, 4, 4, 0, -4, 3, 3, 2], 12),
            ([2, 4, -5, -5, -6, -3], -10),
        ],
    )
    def test_maximum_beauty(self, flowers: list[int], expected: int):
        result = run_maximum_beauty(Solution, flowers)
        assert_maximum_beauty(result, expected)

    @pytest.mark.parametrize(
        "flowers, expected",
        [
            pytest.param([10000] * 100000, 1000000000, id="all-max"),
            pytest.param([-10000] * 100000, -20000, id="all-min"),
            pytest.param([-1] + [10000] * 99998 + [-1], 999980000, id="large-middle"),
            pytest.param([*range(-10000, 10001), -10000], 49985000, id="distinct-then-repeat"),
        ],
    )
    def test_maximum_beauty_near_limits(self, flowers: list[int], expected: int):
        result = run_maximum_beauty(Solution, flowers)
        assert_maximum_beauty(result, expected)
