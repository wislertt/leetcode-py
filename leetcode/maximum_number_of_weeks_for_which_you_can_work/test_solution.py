import pytest

from leetcode_py import logged_test

from .helpers import assert_number_of_weeks, run_number_of_weeks
from .solution import Solution


class TestMaximumNumberOfWeeksForWhichYouCanWork:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "milestones, expected",
        [
            ([1, 2, 3], 6),
            ([5, 2, 1], 7),
            ([1], 1),
            ([7], 1),
            ([1, 1], 2),
            ([1, 2], 3),
            ([1, 3], 3),
            ([4, 4], 8),
            ([2, 2, 2], 6),
            ([9, 3, 3], 13),
            ([6, 3, 3], 12),
            ([8, 3, 3], 13),
            ([1, 1, 1, 1, 10], 9),
            ([3, 1, 4, 1, 5], 14),
            ([1, 2, 3, 4, 5], 15),
            ([5, 4, 3, 2, 1], 15),
            ([2, 9, 2, 1], 11),
            ([1000000000], 1),
            ([1000000000, 1000000000], 2000000000),
            ([1000000000, 1, 1], 5),
        ],
    )
    def test_number_of_weeks(self, milestones: list[int], expected: int):
        result = run_number_of_weeks(Solution, milestones)
        assert_number_of_weeks(result, expected)

    @pytest.mark.parametrize(
        "milestones, expected",
        [
            ([10**9] * 100000, 100000000000000),
            ([10**9] + [1] * 99999, 199999),
            ([1] * 100000, 100000),
        ],
    )
    def test_number_of_weeks_near_limits(self, milestones: list[int], expected: int):
        result = run_number_of_weeks(Solution, milestones)
        assert_number_of_weeks(result, expected)
