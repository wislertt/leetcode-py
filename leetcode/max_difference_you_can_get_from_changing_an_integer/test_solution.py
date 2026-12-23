import pytest

from leetcode_py import logged_test

from .helpers import assert_max_diff, run_max_diff
from .solution import Solution


class TestMaxDifferenceYouCanGetFromChangingAnInteger:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "num, expected",
        [
            (555, 888),
            (9, 8),
            (1, 8),
            (8, 8),
            (10, 80),
            (11, 88),
            (100, 800),
            (111, 888),
            (123456, 820000),
            (9288, 8700),
            (1101057, 8808050),
            (1000, 8000),
            (99999999, 88888888),
            (100000000, 800000000),
            (90909, 89898),
            (19, 89),
            (10201, 80208),
        ],
    )
    def test_max_diff(self, num: int, expected: int):
        result = run_max_diff(Solution, num)
        assert_max_diff(result, expected)
