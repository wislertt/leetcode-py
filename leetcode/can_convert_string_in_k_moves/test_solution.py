import pytest

from leetcode_py import logged_test

from .helpers import assert_can_convert_string, run_can_convert_string
from .solution import Solution


class TestCanConvertStringInKMoves:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "s, t, k, expected",
        [
            ("input", "ouput", 9, True),
            ("abc", "bcd", 10, False),
            ("aab", "bbb", 27, True),
            ("aab", "bbb", 26, False),
            ("a", "a", 0, True),
            ("a", "b", 0, False),
            ("a", "b", 1, True),
            ("z", "a", 1, True),
            ("a", "z", 24, False),
            ("a", "z", 25, True),
            ("abc", "ab", 100, False),
            ("ab", "abc", 100, False),
            ("abc", "abc", 1000000000, True),
            ("aaa", "bbb", 53, True),
            ("aaa", "bbb", 52, False),
            ("abcxyz", "zyxcba", 1000000000, True),
            ("bcc", "aaa", 13, False),
            ("baa", "caa", 51, True),
            ("bcba", "abaa", 20, False),
            ("baba", "cbac", 8, False),
            ("cca", "ccc", 22, True),
            ("caba", "abcc", 68, True),
        ],
    )
    def test_can_convert_string(self, s: str, t: str, k: int, expected: bool):
        result = run_can_convert_string(Solution, s, t, k)
        assert_can_convert_string(result, expected)

    @pytest.mark.parametrize(
        "s, t, k, expected",
        [
            pytest.param("a" * 100000, "b" * 100000, 2599975, True, id="all-shift-one-fits"),
            pytest.param("a" * 100000, "b" * 100000, 2599974, False, id="all-shift-one-short"),
            pytest.param("z" * 100000, "z" * 100000, 0, True, id="identical-zero-moves"),
            pytest.param("a" * 100000, "b" * 99999, 1000000000, False, id="length-mismatch"),
        ],
    )
    def test_can_convert_string_near_limits(self, s: str, t: str, k: int, expected: bool):
        result = run_can_convert_string(Solution, s, t, k)
        assert_can_convert_string(result, expected)
