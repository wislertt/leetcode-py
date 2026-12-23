import pytest

from leetcode_py import logged_test

from .helpers import assert_to_hexspeak, run_to_hexspeak
from .solution import Solution


class TestHexspeak:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "num, expected",
        [
            ("257", "IOI"),
            ("3", "ERROR"),
            ("1", "I"),
            ("2", "ERROR"),
            ("9", "ERROR"),
            ("10", "A"),
            ("15", "F"),
            ("16", "IO"),
            ("17", "II"),
            ("18", "ERROR"),
            ("160", "AO"),
            ("11259375", "ABCDEF"),
            ("3735928559", "DEADBEEF"),
            ("4338", "ERROR"),
            ("10922", "ERROR"),
            ("699049", "ERROR"),
            ("733007751850", "AAAAAAAAAA"),
            ("999999999999", "ERROR"),
        ],
    )
    def test_to_hexspeak(self, num: str, expected: str):
        result = run_to_hexspeak(Solution, num)
        assert_to_hexspeak(result, expected)
