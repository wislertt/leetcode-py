import pytest

from leetcode_py import logged_test

from .helpers import assert_sum_of_beauties, run_sum_of_beauties
from .solution import Solution


class TestSumOfBeautyInTheArray:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums, expected",
        [
            ([1, 2, 3], 2),
            ([2, 4, 6, 4], 1),
            ([3, 2, 1], 0),
            ([1, 1, 1], 0),
            ([1, 2, 2], 0),
            ([1, 2, 3, 4, 5], 6),
            ([5, 4, 3, 2, 1], 0),
            ([1, 100000, 100000], 0),
            ([1, 50000, 100000], 2),
            ([2, 1, 3, 4], 2),
            ([1, 3, 4, 2, 5], 1),
            ([3, 1, 2, 4], 1),
            ([1, 3, 2, 4, 5], 2),
            ([1, 2, 3, 1, 4, 5, 6], 5),
            ([4, 7, 19, 1, 17], 1),
            ([4, 9, 30, 7, 30, 16, 10, 28], 1),
            ([6, 10, 10, 27, 20, 1, 28, 7, 25, 25], 0),
        ],
    )
    def test_sum_of_beauties(self, nums: list[int], expected: int):
        result = run_sum_of_beauties(Solution, nums)
        assert_sum_of_beauties(result, expected)

    @pytest.mark.parametrize(
        "nums, expected",
        [(list(range(1, 100001)), 199996), (list(range(100000, 0, -1)), 0), ([100000] * 100000, 0)],
    )
    def test_sum_of_beauties_near_limits(self, nums: list[int], expected: int):
        result = run_sum_of_beauties(Solution, nums)
        assert_sum_of_beauties(result, expected)
