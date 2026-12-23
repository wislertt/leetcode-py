import pytest

from leetcode_py import logged_test

from .helpers import assert_max_result, run_max_result
from .solution import Solution


class TestJumpGameVI:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums, k, expected",
        [
            ([1, -1, -2, 4, -7, 3], 2, 7),
            ([10, -5, -2, 4, 0, 3], 3, 17),
            ([1, -5, -20, 4, -1, 3, -6, -3], 2, 0),
            ([5], 1, 5),
            ([-10000], 100000, -10000),
            ([3, -4], 1, -1),
            ([1, 2, 3, 4, 5], 1, 15),
            ([-1, -2, -3, -4, -5], 2, -9),
            ([0, -1, -1, -1, 0], 10, 0),
            ([2, 2, 2, 2], 3, 8),
            ([100, -100, -100, -100, 100], 3, 100),
            ([-5, 10, -5, 10, -5], 2, 10),
            ([-19, -8, 5, -8, -20, 17, 14], 2, 9),
            ([-6, 10, 4, 20, -14, -1, -13, 5, 2, -11], 3, 23),
            ([1, -20, -14, -13, -15, 5, 20, -17, -13, 18, 5, 15, -3, 2, -16], 4, 37),
            (
                [-10, -4, 0, 6, -13, 18, 10, 18, 2, 0, -18, -17, -10, -17, 5, 13, -6, 6, 2, -17],
                5,
                53,
            ),
        ],
    )
    def test_max_result(self, nums: list[int], k: int, expected: int):
        result = run_max_result(Solution, nums, k)
        assert_max_result(result, expected)

    @pytest.mark.parametrize(
        "nums, k, expected",
        [
            pytest.param([10000] * 100000, 1, 10**9, id="all-max-k1"),
            pytest.param([-10000] * 100000, 1, -(10**9), id="all-min-k1"),
            pytest.param([-10000] * 100000, 100000, -20000, id="all-min-big-k"),
            pytest.param([10000, -10000] * 50000, 2, 500000000 - 10000, id="alternating-k2"),
        ],
    )
    def test_max_result_near_limits(self, nums: list[int], k: int, expected: int):
        result = run_max_result(Solution, nums, k)
        assert_max_result(result, expected)
