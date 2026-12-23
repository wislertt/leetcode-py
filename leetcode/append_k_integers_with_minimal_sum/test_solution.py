import pytest

from leetcode_py import logged_test

from .helpers import assert_minimal_k_sum, run_minimal_k_sum
from .solution import Solution


class TestAppendKIntegersWithMinimalSum:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums, k, expected",
        [
            ([1, 4, 25, 10, 25], 2, 5),
            ([5, 6], 6, 25),
            ([1], 1, 2),
            ([2], 1, 1),
            ([1000000000], 1, 1),
            ([1, 2, 3], 3, 15),
            ([3, 3, 3], 4, 12),
            ([2, 4, 6, 8], 4, 16),
            ([4, 3, 2], 2, 6),
            ([4, 13, 5, 11, 5, 15], 14, 142),
            ([23, 27, 10, 29, 9, 23, 5, 30], 15, 147),
            ([22, 8, 15, 26, 1, 16, 4, 25, 12], 11, 97),
            ([11, 13, 23], 2, 3),
            ([24, 4, 23, 10, 8, 20, 25, 15, 17], 10, 69),
            ([30, 26, 4, 20], 12, 87),
        ],
    )
    def test_minimal_k_sum(self, nums: list[int], k: int, expected: int):
        result = run_minimal_k_sum(Solution, nums, k)
        assert_minimal_k_sum(result, expected)

    @pytest.mark.parametrize(
        "nums, k, expected",
        [
            ([1], 10**8, 5000000150000000),
            ([10**9] * 100_000, 10**8, 5000000050000000),
            (list(range(1, 100_001)), 10**8, 5010000050000000),
            (list(range(2, 200_001, 2)), 10**8, 5009995049950000),
        ],
    )
    def test_minimal_k_sum_near_limits(self, nums: list[int], k: int, expected: int):
        result = run_minimal_k_sum(Solution, nums, k)
        assert_minimal_k_sum(result, expected)
