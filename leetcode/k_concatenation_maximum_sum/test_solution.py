import pytest

from leetcode_py import logged_test

from .helpers import assert_k_concatenation_max_sum, run_k_concatenation_max_sum
from .solution import Solution


class TestKConcatenationMaximumSum:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "arr, k, expected",
        [
            ([1, 2], 3, 9),
            ([1, -2, 1], 5, 2),
            ([-1, -2], 7, 0),
            ([5], 1, 5),
            ([-5], 1, 0),
            ([0], 100000, 0),
            ([-10000], 100000, 0),
            ([10000], 100000, 1000000000),
            ([3, -1, 2], 1, 4),
            ([4, -10, 5], 1, 5),
            ([4, -10, 5], 2, 9),
            ([4, -10, 5], 100000, 9),
            ([-3, 7, -2], 4, 13),
            ([-2, 7, -3], 4, 13),
            ([5, -5], 6, 5),
            ([1, -1, 0], 3, 1),
            ([-1, 6, -8, 3, 2, -1], 2, 9),
            ([-1, 6, -8, 3, 4, -1], 3, 14),
            ([2, 2, -9, 8, -9, 2, 1], 10, 8),
            ([-5, -2, 0, 0, 3, 9, -2, -5, 4], 5, 20),
            ([0, 0, 0], 4, 0),
        ],
    )
    def test_k_concatenation_max_sum(self, arr: list[int], k: int, expected: int):
        result = run_k_concatenation_max_sum(Solution, arr, k)
        assert_k_concatenation_max_sum(result, expected)

    @pytest.mark.parametrize(
        "arr, k, expected",
        [
            ([10000] * 100000, 1, 1000000000),
            ([10000] * 100000, 2, 999999993),
            ([10000] * 100000, 100000, 999300007),
            ([-10000] * 100000, 100000, 0),
            ([10000, -10000] * 50000, 100000, 10000),
            ([10000] * 50000 + [-10000] * 49999 + [1], 100000, 500089992),
            ([-10000] * 50000 + [10000] * 50000, 100000, 500000000),
        ],
    )
    def test_k_concatenation_max_sum_near_limits(self, arr: list[int], k: int, expected: int):
        result = run_k_concatenation_max_sum(Solution, arr, k)
        assert_k_concatenation_max_sum(result, expected)
