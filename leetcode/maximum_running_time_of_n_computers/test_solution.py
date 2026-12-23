import pytest

from leetcode_py import logged_test

from .helpers import assert_max_run_time, run_max_run_time
from .solution import Solution


class TestMaximumRunningTimeOfNComputers:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "n, batteries, expected",
        [
            (2, [3, 3, 3], 4),
            (2, [1, 1, 1, 1], 2),
            (1, [1], 1),
            (1, [5, 2, 4], 11),
            (3, [7, 7, 7], 7),
            (3, [10, 3, 5], 3),
            (2, [100, 1, 1], 2),
            (2, [1, 2, 3, 4, 5], 7),
            (3, [10, 10, 3, 5], 8),
            (4, [9, 9, 9, 1, 1, 1], 3),
            (2, [1000000000, 1000000000], 1000000000),
            (3, [30, 13, 18, 20, 8], 29),
            (5, [20, 15, 10, 8, 19, 23], 16),
            (7, [2, 4, 5, 7, 17, 2, 14, 19], 4),
            (8, [16, 20, 16, 16, 27, 23, 5, 20, 25, 4], 19),
            (8, [19, 12, 11, 17, 13, 1, 15, 8, 13, 6, 16, 24], 18),
        ],
    )
    def test_max_run_time(self, n: int, batteries: list[int], expected: int):
        result = run_max_run_time(Solution, n, batteries)
        assert_max_run_time(result, expected)

    @pytest.mark.parametrize(
        "n, batteries, expected",
        [
            (1, [10**9] * 100000, 10**14),
            (100000, [10**9] * 100000, 10**9),
            (100000, [1] * 100000, 1),
            (2, [10**9] + [1] * 99999, 99999),
            (50000, list(range(1, 100001)), 100001),
        ],
    )
    def test_max_run_time_near_limits(self, n: int, batteries: list[int], expected: int):
        result = run_max_run_time(Solution, n, batteries)
        assert_max_run_time(result, expected)
