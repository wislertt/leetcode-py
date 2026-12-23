import pytest

from leetcode_py import logged_test

from .helpers import assert_reformat_number, run_reformat_number
from .solution import Solution


class TestReformatPhoneNumber:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "number, expected",
        [
            ("1-23-45 6", "123-456"),
            ("123 4-567", "123-45-67"),
            ("123 4-5678", "123-456-78"),
            ("12", "12"),
            ("123", "123"),
            ("1234", "12-34"),
            ("12345", "123-45"),
            ("--17-5 229 35-39475 ", "175-229-353-94-75"),
            ("1 - 2", "12"),
            ("  0-0  0 ", "000"),
            ("9-8-7-6", "98-76"),
            ("000000", "000-000"),
            ("0000000", "000-00-00"),
            ("5555-5555-55", "555-555-55-55"),
            ("9876543210", "987-654-32-10"),
        ],
    )
    def test_reformat_number(self, number: str, expected: str):
        result = run_reformat_number(Solution, number)
        assert_reformat_number(result, expected)

    @pytest.mark.parametrize(
        "number, expected",
        [
            ("1" * 100, "111-" * 32 + "11-11"),
            ("123" * 33, "123-" * 32 + "123"),
            ("7" * 98, "777-" * 32 + "77"),
            ("4" + " -" * 49 + "2", "42"),
        ],
    )
    def test_reformat_number_near_limits(self, number: str, expected: str):
        result = run_reformat_number(Solution, number)
        assert_reformat_number(result, expected)
