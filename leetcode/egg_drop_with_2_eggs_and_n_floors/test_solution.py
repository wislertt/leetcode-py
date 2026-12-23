import pytest

from leetcode_py import logged_test

from .helpers import assert_two_egg_drop, run_two_egg_drop
from .solution import Solution


class TestEggDropWith2EggsAndNFloors:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "n, expected",
        [
            (2, 2),
            (100, 14),
            (1, 1),
            (3, 2),
            (4, 3),
            (6, 3),
            (7, 4),
            (10, 4),
            (11, 5),
            (15, 5),
            (16, 6),
            (105, 14),
            (106, 15),
            (500, 32),
            (990, 44),
            (991, 45),
            (1000, 45),
        ],
    )
    def test_two_egg_drop(self, n: int, expected: int):
        result = run_two_egg_drop(Solution, n)
        assert_two_egg_drop(result, expected)
