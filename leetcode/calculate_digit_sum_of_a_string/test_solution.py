import pytest

from leetcode_py import logged_test

from .helpers import assert_digit_sum, run_digit_sum
from .solution import Solution


class TestCalculateDigitSumOfAString:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "s, k, expected",
        [
            ("11111222223", 3, "135"),
            ("00000000", 3, "000"),
            ("1", 2, "1"),
            ("99", 2, "99"),
            ("999", 2, "99"),
            ("123", 3, "123"),
            ("1234", 3, "64"),
            ("9999999999", 2, "99"),
            ("1234567890", 4, "99"),
            ("7066662", 5, "258"),
            ("241154738888", 2, "14"),
            ("99212966161333941361", 6, "157"),
            ("187423535176387944364008788152070", 6, "2414"),
        ],
    )
    def test_digit_sum(self, s: str, k: int, expected: str):
        result = run_digit_sum(Solution, s, k)
        assert_digit_sum(result, expected)

    @pytest.mark.parametrize(
        "s, k, expected",
        [
            pytest.param("9" * 100, 2, "99", id="all-nines-k2"),
            pytest.param("9" * 100, 99, "8919", id="all-nines-k99"),
            pytest.param("7" * 100, 100, "7" * 100, id="length-equals-k"),
            pytest.param("0" * 100, 2, "00", id="all-zeros-k2"),
            pytest.param("1234567890" * 10, 3, "108", id="repeated-digits-k3"),
        ],
    )
    def test_digit_sum_near_limits(self, s: str, k: int, expected: str):
        result = run_digit_sum(Solution, s, k)
        assert_digit_sum(result, expected)
