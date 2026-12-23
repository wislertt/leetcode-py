import pytest

from leetcode_py import logged_test

from .helpers import assert_minimum_time, run_minimum_time
from .solution import Solution


class TestMinimumTimeToRemoveAllCarsContainingIllegalGoods:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "s, expected",
        [
            ("1100101", 5),
            ("0010", 2),
            ("0", 0),
            ("1", 1),
            ("00", 0),
            ("11", 2),
            ("0000000", 0),
            ("1111111", 7),
            ("010", 2),
            ("00100", 2),
            ("1000001", 2),
            ("0001000", 2),
            ("101010101", 8),
            ("0000011111", 5),
            ("1111100000", 5),
            ("11001111111101", 12),
            ("010010101101", 10),
            ("00100001011101101001", 15),
            ("110001010101010011111111001111", 26),
            ("0000010001100010100000000", 10),
            ("0000000000000000110100010000100001101001", 17),
        ],
    )
    def test_minimum_time(self, s: str, expected: int):
        result = run_minimum_time(Solution, s)
        assert_minimum_time(result, expected)

    @pytest.mark.parametrize(
        "s, expected",
        [
            pytest.param("1" * 200000, 200000, id="all-ones"),
            pytest.param("0" * 200000, 0, id="all-zeros"),
            pytest.param("0" * 99999 + "1" + "0" * 100000, 2, id="single-middle"),
            pytest.param("10" * 100000, 199999, id="alternating"),
            pytest.param("1" + "0" * 199998 + "1", 2, id="both-ends"),
        ],
    )
    def test_minimum_time_near_limits(self, s: str, expected: int):
        result = run_minimum_time(Solution, s)
        assert_minimum_time(result, expected)
