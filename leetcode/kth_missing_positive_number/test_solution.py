import pytest

from leetcode_py import logged_test

from .helpers import assert_find_kth_positive, run_find_kth_positive
from .solution import Solution


class TestKthMissingPositiveNumber:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "arr, k, expected",
        [
            ([2, 3, 4, 7, 11], 5, 9),
            ([1, 2, 3, 4], 2, 6),
            ([1], 1, 2),
            ([2], 1, 1),
            ([2], 2, 3),
            ([5], 4, 4),
            ([5], 5, 6),
            ([1000], 999, 999),
            ([1000], 1000, 1001),
            ([1, 3], 1, 2),
            ([3, 10], 2, 2),
            ([3, 10], 3, 4),
            ([4, 5, 6], 3, 3),
            ([4, 5, 6], 4, 7),
            ([1, 10, 21, 22, 25], 12, 14),
        ],
    )
    def test_find_kth_positive(self, arr: list[int], k: int, expected: int):
        result = run_find_kth_positive(Solution, arr, k)
        assert_find_kth_positive(result, expected)

    @pytest.mark.parametrize(
        "arr, k, expected",
        [
            (list(range(1, 1001)), 1000, 2000),
            (list(range(1, 1001)), 1, 1001),
            (list(range(2, 1001, 2)), 500, 999),
            (list(range(2, 1001, 2)), 1000, 1500),
        ],
    )
    def test_find_kth_positive_near_limits(self, arr: list[int], k: int, expected: int):
        result = run_find_kth_positive(Solution, arr, k)
        assert_find_kth_positive(result, expected)
