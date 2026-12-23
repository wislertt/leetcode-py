import pytest

from leetcode_py import logged_test

from .helpers import assert_min_set_size, run_min_set_size
from .solution import Solution


class TestReduceArraySizeToTheHalf:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "arr, expected",
        [
            ([3, 3, 3, 3, 5, 5, 5, 2, 2, 7], 2),
            ([7, 7, 7, 7, 7, 7], 1),
            ([1, 9], 1),
            ([4, 4], 1),
            ([1, 2, 3, 4], 2),
            ([1, 1, 2, 2], 1),
            ([1, 1, 1, 2, 3, 4], 1),
            ([1, 1, 2, 2, 3, 3, 4, 4], 2),
            ([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 5),
            ([100000, 100000, 1, 100000], 1),
            ([9, 77, 63, 22, 92, 9, 14, 54, 8, 38, 18, 19, 38, 68, 58, 19], 5),
            ([5, 1, 5, 2, 1, 3, 3, 3], 2),
            ([3, 3, 4, 4, 5, 5, 3, 5, 5, 1, 3, 1, 2, 1, 4, 2], 2),
            ([1, 3, 2, 4, 5, 4, 4, 5, 5, 4, 3, 3, 4, 2], 2),
            ([3, 2, 1, 5, 3, 5, 3, 1], 2),
            ([2, 3, 1, 5, 3, 5, 1, 2, 4, 4, 2, 5, 5, 1, 4, 1], 2),
        ],
    )
    def test_min_set_size(self, arr: list[int], expected: int):
        result = run_min_set_size(Solution, arr)
        assert_min_set_size(result, expected)

    @pytest.mark.parametrize(
        "arr, expected",
        [(list(range(1, 100000 + 1)), 50000), ([100000] * 100000, 1), ([1, 2] * 50000, 1)],
    )
    def test_min_set_size_near_limits(self, arr: list[int], expected: int):
        result = run_min_set_size(Solution, arr)
        assert_min_set_size(result, expected)
