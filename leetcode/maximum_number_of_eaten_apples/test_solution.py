import pytest

from leetcode_py import logged_test

from .helpers import assert_eaten_apples, run_eaten_apples
from .solution import Solution


class TestMaximumNumberOfEatenApples:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "apples, days, expected",
        [
            ([1, 2, 3, 5, 2], [3, 2, 1, 4, 2], 7),
            ([3, 0, 0, 0, 0, 2], [3, 0, 0, 0, 0, 2], 5),
            ([0], [0], 0),
            ([1], [1], 1),
            ([5], [3], 3),
            ([2], [10], 2),
            ([20000], [20000], 20000),
            ([0, 0, 0], [0, 0, 0], 0),
            ([2, 1, 10], [2, 10, 1], 4),
            ([3, 1], [5, 1], 4),
            ([1, 0, 0, 0, 1], [1, 0, 0, 0, 1], 2),
            ([2, 2, 2, 2], [2, 2, 2, 2], 5),
            ([4, 0, 0, 3, 0, 0, 5], [2, 0, 0, 8, 0, 0, 2], 7),
            ([10, 9, 8, 7, 6, 5], [1, 2, 3, 4, 5, 6], 11),
            ([6, 1, 2, 4, 3, 4, 1, 4, 5, 6, 2], [4, 5, 7, 3, 3, 1, 5, 8, 6, 1, 3], 15),
            ([0, 1, 2, 4, 3, 6, 4, 2, 6, 5], [0, 5, 6, 2, 4, 7, 1, 4, 3, 2], 11),
            ([5, 4, 2, 4, 5, 1, 5, 1, 6, 6, 1], [6, 1, 8, 4, 6, 2, 2, 6, 4, 8, 7], 17),
        ],
    )
    def test_eaten_apples(self, apples: list[int], days: list[int], expected: int):
        result = run_eaten_apples(Solution, apples, days)
        assert_eaten_apples(result, expected)

    @pytest.mark.parametrize(
        "apples, days, expected",
        [
            ([20000] * 20000, [20000] * 20000, 39999),
            ([1] * 20000, [1] * 20000, 20000),
            ([0] * 19999 + [20000], [0] * 19999 + [20000], 20000),
            ([20000] + [0] * 19999, [20000] + [0] * 19999, 20000),
            ([2] * 20000, [20000] * 20000, 39999),
            ([20000] * 20000, [1] * 20000, 20000),
        ],
    )
    def test_eaten_apples_near_limits(self, apples: list[int], days: list[int], expected: int):
        result = run_eaten_apples(Solution, apples, days)
        assert_eaten_apples(result, expected)
