import pytest

from leetcode_py import logged_test

from .helpers import assert_maximum_beauty, run_maximum_beauty
from .solution import Solution


class TestMaximumTotalBeautyOfTheGardens:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "flowers, new_flowers, target, full, partial, expected",
        [
            ([1, 3, 1, 1], 7, 6, 12, 1, 14),
            ([2, 4, 5, 3], 10, 5, 2, 6, 30),
            ([1], 1, 1, 5, 7, 5),
            ([1], 1, 2, 5, 7, 7),
            ([1], 3, 10, 100, 2, 8),
            ([5, 5, 5], 1, 5, 4, 9, 12),
            ([8, 9, 10], 100, 3, 7, 100000, 21),
            ([1, 1, 1, 1], 4, 2, 10, 1, 40),
            ([1, 2, 3, 4, 5], 5, 6, 3, 3, 12),
            ([20, 1, 15, 17, 18, 19], 14, 20, 2, 9, 137),
            ([1, 1, 1], 10000000000, 100000, 100000, 100000, 10000100000),
            ([21, 21, 20, 4, 17], 78, 29, 49, 3, 280),
            ([16, 7, 24, 15, 2, 2, 5, 12], 31, 30, 32, 8, 112),
            ([2, 29, 24, 6, 14], 39, 21, 12, 8, 200),
            ([12, 30, 14, 24, 1, 1, 7, 23], 54, 19, 12, 4, 136),
        ],
    )
    def test_maximum_beauty(
        self,
        flowers: list[int],
        new_flowers: int,
        target: int,
        full: int,
        partial: int,
        expected: int,
    ):
        result = run_maximum_beauty(Solution, flowers, new_flowers, target, full, partial)
        assert_maximum_beauty(result, expected)

    @pytest.mark.parametrize(
        "flowers, new_flowers, target, full, partial, expected",
        [
            ([1] * 100_000, 10_000_000_000, 100_000, 100_000, 100_000, 19_999_800_000),
            ([1] * 100_000, 10_000_000_000, 100_000, 1, 100_000, 9_999_999_999),
            ([100000] * 100_000, 1, 100_000, 100_000, 100_000, 10_000_000_000),
            ([1] * 100_000, 100_000, 100_000, 100_000, 1, 100_001),
        ],
    )
    def test_maximum_beauty_near_limits(
        self,
        flowers: list[int],
        new_flowers: int,
        target: int,
        full: int,
        partial: int,
        expected: int,
    ):
        result = run_maximum_beauty(Solution, flowers, new_flowers, target, full, partial)
        assert_maximum_beauty(result, expected)
