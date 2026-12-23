import pytest

from leetcode_py import logged_test

from .helpers import assert_max_value, run_max_value
from .solution import Solution


class TestMaximumValueAfterInsertion:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "n, x, expected",
        [
            ("99", 9, "999"),
            ("-13", 2, "-123"),
            ("73", 6, "763"),
            ("-55", 2, "-255"),
            ("1", 1, "11"),
            ("1", 9, "91"),
            ("9", 1, "91"),
            ("-1", 9, "-19"),
            ("-9", 1, "-19"),
            ("987654321", 5, "9876554321"),
            ("123456789", 5, "5123456789"),
            ("-123456789", 5, "-1234556789"),
            ("-987654321", 5, "-5987654321"),
            ("5555", 5, "55555"),
            ("-5555", 5, "-55555"),
            ("469975787943862651173569913153377", 3, "4699757879438632651173569913153377"),
            ("567", 8, "8567"),
            ("-94462", 1, "-194462"),
            ("45529711", 7, "745529711"),
            ("-356625489193", 2, "-2356625489193"),
        ],
    )
    def test_max_value(self, n: str, x: int, expected: str):
        result = run_max_value(Solution, n, x)
        assert_max_value(result, expected)

    @pytest.mark.parametrize(
        "n, x, expected",
        [
            pytest.param("9" * 100000, 9, "9" * 100001, id="all-nines"),
            pytest.param("9" * 100000, 1, "9" * 100000 + "1", id="append-positive"),
            pytest.param("1" * 100000, 9, "9" + "1" * 100000, id="prepend-positive"),
            pytest.param("-" + "1" * 99999, 2, "-" + "1" * 99999 + "2", id="append-negative"),
            pytest.param("-" + "9" * 99999, 1, "-1" + "9" * 99999, id="prepend-negative"),
            pytest.param(
                "-" + "1" * 50000 + "9" * 49999,
                5,
                "-" + "1" * 50000 + "5" + "9" * 49999,
                id="middle-negative",
            ),
        ],
    )
    def test_max_value_near_limits(self, n: str, x: int, expected: str):
        result = run_max_value(Solution, n, x)
        assert_max_value(result, expected)
