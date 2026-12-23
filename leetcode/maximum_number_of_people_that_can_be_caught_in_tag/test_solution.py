import pytest

from leetcode_py import logged_test

from .helpers import assert_catch_maximum_amountof_people, run_catch_maximum_amountof_people
from .solution import Solution


class TestMaximumNumberOfPeopleThatCanBeCaughtInTag:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "team, dist, expected",
        [
            ([0, 1, 0, 1, 0], 3, 2),
            ([1], 1, 0),
            ([0], 1, 0),
            ([1, 0], 1, 1),
            ([0, 1], 1, 1),
            ([1, 1, 1, 1], 2, 0),
            ([0, 0, 0, 0], 4, 0),
            ([1, 0, 0, 0], 1, 1),
            ([1, 0, 1, 0, 1, 0], 1, 3),
            ([0, 0, 0, 1], 2, 1),
            ([1, 0, 0, 1], 1, 2),
            ([1, 1, 0, 0, 0], 1, 1),
            ([1, 1, 0, 0, 0], 3, 2),
            ([1, 0, 0, 0, 0, 1], 6, 2),
            ([0, 0, 1, 1, 1, 0, 0], 2, 3),
            ([0, 0, 0, 1, 0, 0, 1, 0], 3, 2),
            ([1, 1, 1, 1, 1, 0, 1, 0, 0, 1, 0, 1], 3, 4),
            ([0, 0, 0, 1, 0, 0, 1, 1, 0, 1, 1, 0, 1], 2, 5),
            ([0, 0, 0, 1, 1, 0, 0, 1], 3, 3),
        ],
    )
    def test_catch_maximum_amountof_people(self, team: list[int], dist: int, expected: int):
        result = run_catch_maximum_amountof_people(Solution, team, dist)
        assert_catch_maximum_amountof_people(result, expected)

    @pytest.mark.parametrize(
        "team, dist, expected",
        [
            pytest.param([1, 0] * 50000, 1, 50000, id="alternating"),
            pytest.param([1] * 50000 + [0] * 50000, 100000, 50000, id="halves-full-reach"),
            pytest.param([0] * 50000 + [1] * 50000, 1, 1, id="halves-short-reach"),
            pytest.param([1] + [0] * 99999, 100000, 1, id="single-it"),
        ],
    )
    def test_catch_maximum_amountof_people_near_limits(
        self, team: list[int], dist: int, expected: int
    ):
        result = run_catch_maximum_amountof_people(Solution, team, dist)
        assert_catch_maximum_amountof_people(result, expected)
