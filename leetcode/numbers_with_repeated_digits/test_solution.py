import pytest

from leetcode_py import logged_test

from .helpers import assert_num_dup_digits_at_most_n, run_num_dup_digits_at_most_n
from .solution import Solution


class TestNumbersWithRepeatedDigits:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "n, expected",
        [
            (20, 1),
            (100, 10),
            (1000, 262),
            (1, 0),
            (9, 0),
            (10, 0),
            (11, 1),
            (12, 1),
            (21, 1),
            (22, 2),
            (99, 9),
            (101, 11),
            (110, 12),
            (120, 21),
            (321, 69),
            (987, 249),
            (988, 250),
            (1023, 284),
            (2024, 775),
            (9876, 4602),
            (10000, 4726),
            (54321, 35467),
            (112345, 78175),
            (999999, 831429),
            (1000000, 831430),
            (7654321, 7077801),
            (98765432, 96419582),
            (123456789, 121064705),
            (987654321, 982042551),
            (987654322, 982042552),
            (999999999, 994388229),
            (1000000000, 994388230),
        ],
    )
    def test_num_dup_digits_at_most_n(self, n: int, expected: int):
        result = run_num_dup_digits_at_most_n(Solution, n)
        assert_num_dup_digits_at_most_n(result, expected)
