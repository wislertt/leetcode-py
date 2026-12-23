import pytest

from leetcode_py import logged_test

from .helpers import assert_num_sub, run_num_sub
from .solution import Solution


class TestNumberOfSubstringsWithOnly1s:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "s, expected",
        [
            ("0110111", 9),
            ("101", 2),
            ("111111", 21),
            ("0", 0),
            ("1", 1),
            ("00000", 0),
            ("11", 3),
            ("10101010", 4),
            ("1111100000", 15),
            ("0000011111", 15),
            ("11011011", 9),
            ("1010011100111101", 19),
            ("100101011011001", 10),
            ("111011101100100110001101100101", 27),
            ("00000011100000111100010111001001010011100110100011", 39),
        ],
    )
    def test_num_sub(self, s: str, expected: int):
        result = run_num_sub(Solution, s)
        assert_num_sub(result, expected)

    @pytest.mark.parametrize(
        "s, expected",
        [
            pytest.param("1" * 100000, 49965, id="all-ones"),
            pytest.param("0" * 100000, 0, id="all-zeros"),
            pytest.param("10" * 50000, 50000, id="alternating"),
        ],
    )
    def test_num_sub_near_limits(self, s: str, expected: int):
        result = run_num_sub(Solution, s)
        assert_num_sub(result, expected)
