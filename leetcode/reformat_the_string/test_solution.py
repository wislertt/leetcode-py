import pytest

from leetcode_py import logged_test

from .helpers import assert_reformat, run_reformat
from .solution import Solution


class TestReformatTheString:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "s, expected",
        [
            ("a0b1c2", "0a1b2c"),
            ("leetcode", ""),
            ("1229857369", ""),
            ("covid2019", "c2o0v1i9d"),
            ("ab123", "1a2b3"),
            ("a", "a"),
            ("7", "7"),
            ("a1", "a1"),
            ("1a", "a1"),
            ("ab", ""),
            ("12", ""),
            ("abc1", ""),
            ("a123", ""),
            ("abc12", "a1b2c"),
            ("aa00", "a0a0"),
            ("zzzz999", "z9z9z9z"),
        ],
    )
    def test_reformat(self, s: str, expected: str):
        result = run_reformat(Solution, s)
        assert_reformat(result, s, expected)

    @pytest.mark.parametrize(
        "s, expected",
        [("a" * 250 + "1" * 250, "a1" * 250), ("a" * 251 + "1" * 249, ""), ("z" * 500, "")],
    )
    def test_reformat_near_limits(self, s: str, expected: str):
        result = run_reformat(Solution, s)
        assert_reformat(result, s, expected)
