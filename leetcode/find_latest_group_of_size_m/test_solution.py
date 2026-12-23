import pytest

from leetcode_py import logged_test

from .helpers import assert_find_latest_step, run_find_latest_step
from .solution import Solution


class TestFindLatestGroupOfSizeM:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "arr, m, expected",
        [
            ([3, 5, 1, 2, 4], 1, 4),
            ([3, 1, 5, 4, 2], 2, -1),
            ([1], 1, 1),
            ([2, 1], 1, 1),
            ([2, 1], 2, 2),
            ([1, 2, 3, 4, 5], 1, 1),
            ([5, 4, 3, 2, 1], 3, 3),
            ([1, 3, 5, 2, 4], 1, 4),
            ([1, 2, 4, 5, 3], 2, 4),
            ([4, 3, 2, 1, 5], 4, 4),
            ([1, 3, 5, 7, 2, 4, 6], 3, 5),
            ([7, 6, 3, 8, 2, 1, 5, 4], 2, 5),
            ([5, 6, 4, 2, 1, 7, 3, 9, 8], 3, 5),
            ([7, 2, 3, 4, 5, 6, 1, 8, 9], 2, 3),
            ([4, 3, 6, 5, 2, 1], 4, 4),
        ],
    )
    def test_find_latest_step(self, arr: list[int], m: int, expected: int):
        result = run_find_latest_step(Solution, arr, m)
        assert_find_latest_step(result, expected)

    @pytest.mark.parametrize(
        "arr, m, expected",
        [
            (list(range(1, 100001)), 1, 1),
            (list(range(100000, 0, -1)), 50000, 50000),
            (list(range(1, 100001)), 100000, 100000),
            ([*range(1, 100001, 2), *range(2, 100001, 2)], 1, 99998),
            ([*range(1, 100001, 2), *range(2, 100001, 2)], 2, -1),
        ],
    )
    def test_find_latest_step_near_limits(self, arr: list[int], m: int, expected: int):
        result = run_find_latest_step(Solution, arr, m)
        assert_find_latest_step(result, expected)
