import pytest

from leetcode_py import logged_test

from .helpers import assert_create_target_array, run_create_target_array
from .solution import Solution


class TestCreateTargetArrayInTheGivenOrder:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums, index, expected",
        [
            ([0, 1, 2, 3, 4], [0, 1, 2, 2, 1], [0, 4, 1, 3, 2]),
            ([1, 2, 3, 4, 0], [0, 1, 2, 3, 0], [0, 1, 2, 3, 4]),
            ([1], [0], [1]),
            ([0], [0], [0]),
            ([100], [0], [100]),
            ([1, 2], [0, 0], [2, 1]),
            ([1, 2], [0, 1], [1, 2]),
            ([7, 7, 7], [0, 1, 0], [7, 7, 7]),
            ([5, 4, 3, 2, 1], [0, 0, 0, 0, 0], [1, 2, 3, 4, 5]),
            ([1, 2, 3, 4, 5], [0, 1, 2, 3, 4], [1, 2, 3, 4, 5]),
            ([10, 20, 30, 40], [0, 0, 1, 1], [20, 40, 30, 10]),
            ([6, 100, 69, 21, 54, 29], [0, 1, 2, 0, 2, 4], [21, 6, 54, 100, 29, 69]),
            (
                [62, 1, 69, 54, 28, 58, 60, 35],
                [0, 1, 2, 0, 0, 0, 2, 7],
                [58, 28, 60, 54, 62, 1, 69, 35],
            ),
            (
                [53, 31, 53, 1, 76, 86, 57, 1, 31, 9],
                [0, 1, 1, 1, 1, 0, 5, 0, 0, 8],
                [31, 1, 86, 53, 76, 1, 53, 57, 9, 31],
            ),
        ],
    )
    def test_create_target_array(self, nums: list[int], index: list[int], expected: list[int]):
        result = run_create_target_array(Solution, nums, index)
        assert_create_target_array(result, expected)

    @pytest.mark.parametrize(
        "nums, index, expected",
        [
            (list(range(100)), list(range(100)), list(range(100))),
            (list(range(100)), [0] * 100, list(range(99, -1, -1))),
            ([100] * 100, list(range(100)), [100] * 100),
        ],
    )
    def test_create_target_array_near_limits(
        self, nums: list[int], index: list[int], expected: list[int]
    ):
        result = run_create_target_array(Solution, nums, index)
        assert_create_target_array(result, expected)
