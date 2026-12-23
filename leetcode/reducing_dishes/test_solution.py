import pytest

from leetcode_py import logged_test

from .helpers import assert_max_satisfaction, run_max_satisfaction
from .solution import Solution


class TestReducingDishes:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "satisfaction, expected",
        [
            ([-1, -8, 0, 5, -9], 14),
            ([4, 3, 2], 20),
            ([-1, -4, -5], 0),
            ([5], 5),
            ([-5], 0),
            ([0], 0),
            ([1000], 1000),
            ([-1000], 0),
            ([0, 0, 0], 0),
            ([2, 2, 2], 12),
            ([-1, 1], 1),
            ([-2, 5, -1, 3], 25),
            ([1, 2, 3, 4, 5], 55),
            ([-3, -2, -1, 10], 30),
            ([19, -19, 12, -18, 2, 17], 198),
            ([-17, -4, 11, -4, -5, 17, -17, -13], 106),
            ([20, -10, -19, -8, 17, -7, 14, 6, 1, 12], 499),
        ],
    )
    def test_max_satisfaction(self, satisfaction: list[int], expected: int):
        result = run_max_satisfaction(Solution, satisfaction)
        assert_max_satisfaction(result, expected)

    @pytest.mark.parametrize(
        "satisfaction, expected",
        [([1000] * 500, 125250000), ([-1000] * 500, 0), ([-1000] * 250 + [1000] * 250, 62500000)],
    )
    def test_max_satisfaction_near_limits(self, satisfaction: list[int], expected: int):
        result = run_max_satisfaction(Solution, satisfaction)
        assert_max_satisfaction(result, expected)
