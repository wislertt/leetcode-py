import pytest

from leetcode_py import logged_test

from .helpers import assert_balanced_string_split, run_balanced_string_split
from .solution import Solution


class TestSplitAStringInBalancedStrings:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "s, expected",
        [
            ("RLRRLLRLRL", 4),
            ("RLRRRLLRLL", 2),
            ("LLLLRRRR", 1),
            ("LR", 1),
            ("RL", 1),
            ("LRRL", 2),
            ("RRLL", 1),
            ("LRLRLR", 3),
            ("LLRLRR", 1),
            ("RRLRLLLR", 2),
            ("LLRRRRLLLR", 3),
            ("RLLLRRRLLRRL", 5),
            ("RRRLLLLLLRRR", 2),
            ("RL" * 500, 500),
            ("L" * 500 + "R" * 500, 1),
            ("LLRR" * 125 + "RRRLLL" * 83 + "RL", 209),
        ],
    )
    def test_balanced_string_split(self, s: str, expected: int):
        result = run_balanced_string_split(Solution, s)
        assert_balanced_string_split(result, expected)
