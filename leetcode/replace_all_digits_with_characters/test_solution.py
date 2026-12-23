import pytest

from leetcode_py import logged_test

from .helpers import assert_replace_digits, run_replace_digits
from .solution import Solution


class TestReplaceAllDigitsWithCharacters:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "s, expected",
        [
            ("a1c1e1", "abcdef"),
            ("a1b2c3d4e", "abbdcfdhe"),
            ("a", "a"),
            ("z", "z"),
            ("a0", "aa"),
            ("a9", "aj"),
            ("z0", "zz"),
            ("q9", "qz"),
            ("y1x2w3", "yzxzwz"),
            ("a1a1a1", "ababab"),
            ("h0e0l0l0o", "hheellllo"),
            ("m5n4o3p2q1r", "mrnrorprqrr"),
        ],
    )
    def test_replace_digits(self, s: str, expected: str):
        result = run_replace_digits(Solution, s)
        assert_replace_digits(result, expected)

    @pytest.mark.parametrize(
        "s, expected",
        [("a9" * 50, "aj" * 50), ("z0" * 50, "z" * 100), ("a1" * 49 + "a", "ab" * 49 + "a")],
    )
    def test_replace_digits_near_limits(self, s: str, expected: str):
        result = run_replace_digits(Solution, s)
        assert_replace_digits(result, expected)
