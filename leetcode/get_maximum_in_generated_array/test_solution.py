import pytest

from leetcode_py import logged_test

from .helpers import assert_get_maximum_generated, run_get_maximum_generated
from .solution import Solution


class TestGetMaximumInGeneratedArray:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "n, expected",
        [
            (7, 3),
            (2, 1),
            (3, 2),
            (0, 0),
            (1, 1),
            (4, 2),
            (5, 3),
            (6, 3),
            (10, 4),
            (11, 5),
            (15, 5),
            (31, 8),
            (50, 13),
            (64, 13),
            (99, 21),
            (100, 21),
        ],
    )
    def test_get_maximum_generated(self, n: int, expected: int):
        result = run_get_maximum_generated(Solution, n)
        assert_get_maximum_generated(result, expected)
