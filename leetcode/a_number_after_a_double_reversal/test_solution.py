import pytest

from leetcode_py import logged_test

from .helpers import assert_is_same_after_reversals, run_is_same_after_reversals
from .solution import Solution


class TestANumberAfterADoubleReversal:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "num, expected",
        [
            (526, True),
            (1800, False),
            (0, True),
            (1, True),
            (9, True),
            (10, False),
            (11, True),
            (100, False),
            (101, True),
            (120, False),
            (1001, True),
            (12300, False),
            (123456, True),
            (999999, True),
            (1000000, False),
            (500005, True),
        ],
    )
    def test_is_same_after_reversals(self, num: int, expected: bool):
        result = run_is_same_after_reversals(Solution, num)
        assert_is_same_after_reversals(result, expected)
