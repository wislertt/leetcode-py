import pytest

from leetcode_py import logged_test

from .helpers import assert_smaller_numbers_than_current, run_smaller_numbers_than_current
from .solution import Solution


class TestHowManyNumbersAreSmallerThanTheCurrentNumber:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums, expected",
        [
            ([8, 1, 2, 2, 3], [4, 0, 1, 1, 3]),
            ([6, 5, 4, 8], [2, 1, 0, 3]),
            ([7, 7, 7, 7], [0, 0, 0, 0]),
            ([0, 0], [0, 0]),
            ([100, 0], [1, 0]),
            ([0, 100], [0, 1]),
            ([1, 2, 3, 4, 5], [0, 1, 2, 3, 4]),
            ([5, 4, 3, 2, 1], [4, 3, 2, 1, 0]),
            ([100, 100, 100], [0, 0, 0]),
            ([0, 50, 100, 50, 0], [0, 2, 4, 2, 0]),
            ([3, 1, 3, 1, 2], [3, 0, 3, 0, 2]),
            ([32, 57, 38, 81, 71, 61, 30, 16, 71], [2, 4, 3, 8, 6, 5, 1, 0, 6]),
            ([12, 49, 31, 87], [0, 2, 1, 3]),
            ([97, 23, 8, 65, 38, 49, 5, 5, 11, 87], [9, 4, 2, 7, 5, 6, 0, 0, 3, 8]),
            ([11, 44, 37, 6, 90, 2], [2, 4, 3, 1, 5, 0]),
        ],
    )
    def test_smaller_numbers_than_current(self, nums: list[int], expected: list[int]):
        result = run_smaller_numbers_than_current(Solution, nums)
        assert_smaller_numbers_than_current(result, expected)

    @pytest.mark.parametrize(
        "nums, expected",
        [
            ([100] * 500, [0] * 500),
            ([0] * 499 + [100], [0] * 499 + [499]),
            (
                [i % 101 for i in range(500)],
                [5 * v if v <= 96 else 480 + 4 * (v - 96) for v in (i % 101 for i in range(500))],
            ),
        ],
    )
    def test_smaller_numbers_than_current_near_limits(self, nums: list[int], expected: list[int]):
        result = run_smaller_numbers_than_current(Solution, nums)
        assert_smaller_numbers_than_current(result, expected)
