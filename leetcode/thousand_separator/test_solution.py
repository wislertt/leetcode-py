import pytest

from leetcode_py import logged_test

from .helpers import assert_thousand_separator, run_thousand_separator
from .solution import Solution


class TestThousandSeparator:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "n, expected",
        [
            (987, "987"),
            (1234, "1.234"),
            (0, "0"),
            (7, "7"),
            (42, "42"),
            (100, "100"),
            (999, "999"),
            (1000, "1.000"),
            (1001, "1.001"),
            (10005, "10.005"),
            (123456, "123.456"),
            (999999, "999.999"),
            (1000000, "1.000.000"),
            (123456789, "123.456.789"),
            (1000000000, "1.000.000.000"),
            (2147483647, "2.147.483.647"),
        ],
    )
    def test_thousand_separator(self, n: int, expected: str):
        result = run_thousand_separator(Solution, n)
        assert_thousand_separator(result, expected)
