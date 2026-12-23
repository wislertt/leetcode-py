import pytest

from leetcode_py import logged_test

from .helpers import assert_min_space_wasted_k_resizing, run_min_space_wasted_k_resizing
from .solution import Solution


class TestMinimumTotalSpaceWastedWithKResizingOperations:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums, k, expected",
        [
            ([10, 20], 0, 10),
            ([10, 20, 30], 1, 10),
            ([10, 20, 15, 30, 20], 2, 15),
            ([1], 0, 0),
            ([1000000], 0, 0),
            ([5, 5, 5, 5], 0, 0),
            ([1, 1000000], 0, 999999),
            ([1, 1000000], 1, 0),
            ([30, 20, 10], 1, 10),
            ([10, 20, 30, 40, 50], 4, 0),
            ([50, 10, 50, 10, 50], 2, 40),
            ([7, 7, 3, 3, 9, 9, 1, 1], 3, 0),
            ([100, 1, 1, 1, 100], 2, 0),
            ([85, 75, 1, 95, 5, 69], 3, 74),
            ([95, 3, 36, 80, 40, 68, 34, 52], 2, 159),
            ([95, 78, 64, 59, 2, 29, 64, 47, 41, 28], 4, 74),
            ([24, 15, 9, 16, 41, 99, 46, 31, 43, 78, 51, 67], 5, 64),
        ],
    )
    def test_min_space_wasted_k_resizing(self, nums: list[int], k: int, expected: int):
        result = run_min_space_wasted_k_resizing(Solution, nums, k)
        assert_min_space_wasted_k_resizing(result, expected)

    @pytest.mark.parametrize(
        "nums, k, expected",
        [
            ([1000000] * 200, 0, 0),
            (list(range(1, 201)), 0, 19900),
            (list(range(1, 201)), 199, 0),
            (list(range(1, 201)), 99, 100),
            ([1, 1000000] * 100, 0, 99999900),
        ],
    )
    def test_min_space_wasted_k_resizing_near_limits(self, nums: list[int], k: int, expected: int):
        result = run_min_space_wasted_k_resizing(Solution, nums, k)
        assert_min_space_wasted_k_resizing(result, expected)
