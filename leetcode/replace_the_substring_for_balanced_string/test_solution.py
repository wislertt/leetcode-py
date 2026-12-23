import pytest

from leetcode_py import logged_test

from .helpers import assert_balanced_string, run_balanced_string
from .solution import Solution


class TestReplaceTheSubstringForBalancedString:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "s, expected",
        [
            ("QWER", 0),
            ("QQWE", 1),
            ("QQQW", 2),
            ("QQQQ", 3),
            ("WWEE", 2),
            ("RREEWWQQ", 0),
            ("QQWWEERR", 0),
            ("QQQQWWWW", 4),
            ("WQWRQQQW", 3),
            ("QWERQWER", 0),
            ("QQQWERQQ", 3),
            ("EQWERQQQ", 2),
            ("RRRRRRRRRRRR", 9),
            ("QWEQQREWQQQQ", 4),
            ("RQQQQQQE", 4),
            ("WQQQERRWQWQQ", 3),
            ("RWQRQQQEQEREEWWR", 1),
            ("QQQEWRRWQQRWQWWQEQWE", 5),
        ],
    )
    def test_balanced_string(self, s: str, expected: int):
        result = run_balanced_string(Solution, s)
        assert_balanced_string(result, expected)

    @pytest.mark.parametrize(
        "s, expected",
        [
            pytest.param("Q" * 100000, 75000, id="all-q"),
            pytest.param("QWER" * 25000, 0, id="balanced"),
            pytest.param("Q" * 50000 + "W" * 50000, 50000, id="two-halves"),
        ],
    )
    def test_balanced_string_near_limits(self, s: str, expected: int):
        result = run_balanced_string(Solution, s)
        assert_balanced_string(result, expected)
