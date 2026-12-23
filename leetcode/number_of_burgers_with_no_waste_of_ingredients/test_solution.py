import pytest

from leetcode_py import logged_test

from .helpers import assert_num_of_burgers, run_num_of_burgers
from .solution import Solution


class TestNumberOfBurgersWithNoWasteOfIngredients:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "tomato_slices, cheese_slices, expected",
        [
            (16, 7, [1, 6]),
            (17, 4, []),
            (4, 17, []),
            (0, 0, [0, 0]),
            (2, 1, [0, 1]),
            (4, 1, [1, 0]),
            (0, 1, []),
            (1, 0, []),
            (6, 2, [1, 1]),
            (8, 2, [2, 0]),
            (10, 2, []),
            (3, 1, []),
            (20, 5, [5, 0]),
            (10, 5, [0, 5]),
            (12, 4, [2, 2]),
            (10000000, 2500000, [2500000, 0]),
            (10000000, 5000000, [0, 5000000]),
            (10000000, 10000000, []),
            (10000000, 3000000, [2000000, 1000000]),
            (9999999, 3000000, []),
            (0, 10000000, []),
        ],
    )
    def test_num_of_burgers(self, tomato_slices: int, cheese_slices: int, expected: list[int]):
        result = run_num_of_burgers(Solution, tomato_slices, cheese_slices)
        assert_num_of_burgers(result, expected)
