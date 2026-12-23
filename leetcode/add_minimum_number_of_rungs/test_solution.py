import pytest

from leetcode_py import logged_test

from .helpers import assert_add_rungs, run_add_rungs
from .solution import Solution


class TestAddMinimumNumberOfRungs:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "rungs, dist, expected",
        [
            ([1, 3, 5, 10], 2, 2),
            ([3, 6, 8, 10], 3, 0),
            ([3, 4, 6, 7], 2, 1),
            ([5], 10, 0),
            ([5], 5, 0),
            ([6], 5, 1),
            ([5], 1, 4),
            ([1], 1, 0),
            ([4, 8, 12], 4, 0),
            ([5, 10, 15], 4, 3),
            ([1, 2, 3, 100], 10, 9),
            ([1000000000], 1, 999999999),
            ([1000000000], 1000000000, 0),
            ([1, 1000000000], 1, 999999998),
            ([15, 23, 34, 36], 1, 32),
            ([2, 6, 7, 9, 20, 33, 48], 2, 19),
            ([9, 10, 14, 24, 26, 58], 5, 8),
            ([14, 17, 26, 29, 30, 37, 43, 46], 7, 2),
            ([22, 57], 4, 13),
            ([27, 36, 38, 47], 7, 5),
        ],
    )
    def test_add_rungs(self, rungs: list[int], dist: int, expected: int):
        result = run_add_rungs(Solution, rungs, dist)
        assert_add_rungs(result, expected)

    @pytest.mark.parametrize(
        "rungs, dist, expected",
        [
            (list(range(1, 100001)), 1, 0),
            (list(range(2, 200001, 2)), 1, 100000),
            (list(range(10000, 1000000001, 10000)), 1, 999900000),
            (list(range(10000, 1000000001, 10000)), 10000, 0),
        ],
    )
    def test_add_rungs_near_limits(self, rungs: list[int], dist: int, expected: int):
        result = run_add_rungs(Solution, rungs, dist)
        assert_add_rungs(result, expected)
