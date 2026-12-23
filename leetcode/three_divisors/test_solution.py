import pytest

from leetcode_py import logged_test

from .helpers import assert_is_three, run_is_three
from .solution import Solution


class TestThreeDivisors:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "n, expected",
        [
            (2, False),
            (4, True),
            (1, False),
            (3, False),
            (6, False),
            (8, False),
            (9, True),
            (16, False),
            (25, True),
            (36, False),
            (49, True),
            (121, True),
            (100, False),
            (9409, True),
            (9973, False),
            (10000, False),
        ],
    )
    def test_is_three(self, n: int, expected: bool):
        result = run_is_three(Solution, n)
        assert_is_three(result, expected)
