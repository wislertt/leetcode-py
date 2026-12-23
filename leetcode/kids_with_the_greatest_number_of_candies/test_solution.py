import pytest

from leetcode_py import logged_test

from .helpers import assert_kids_with_candies, run_kids_with_candies
from .solution import Solution


class TestKidsWithTheGreatestNumberOfCandies:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "candies, extra_candies, expected",
        [
            ([2, 3, 5, 1, 3], 3, [True, True, True, False, True]),
            ([4, 2, 1, 1, 2], 1, [True, False, False, False, False]),
            ([12, 1, 12], 10, [True, False, True]),
            ([1, 1], 1, [True, True]),
            ([1, 100], 1, [False, True]),
            ([100, 1], 50, [True, False]),
            ([7, 7, 7, 7], 2, [True, True, True, True]),
            ([1, 2, 3, 4, 5], 2, [False, False, True, True, True]),
            ([9, 8, 7, 6], 1, [True, True, False, False]),
            ([50, 100, 49], 50, [True, True, False]),
            ([68, 22, 43, 63, 83, 81], 15, [True, False, False, False, True, True]),
            (
                [80, 62, 1, 20, 51, 78, 74, 28, 17, 61],
                2,
                [True, False, False, False, False, True, False, False, False, False],
            ),
            (
                [30, 54, 5, 54, 52, 38, 54, 27, 33, 7, 21, 73, 5, 54, 26],
                35,
                [
                    False,
                    True,
                    False,
                    True,
                    True,
                    True,
                    True,
                    False,
                    False,
                    False,
                    False,
                    True,
                    False,
                    True,
                    False,
                ],
            ),
        ],
    )
    def test_kids_with_candies(self, candies: list[int], extra_candies: int, expected: list[bool]):
        result = run_kids_with_candies(Solution, candies, extra_candies)
        assert_kids_with_candies(result, expected)
