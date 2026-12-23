import pytest

from leetcode_py import logged_test

from .helpers import assert_num_different_integers, run_num_different_integers
from .solution import Solution


class TestNumberOfDifferentIntegersInAString:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "word, expected",
        [
            ("a123bc34d8ef34", 3),
            ("leet1234code234", 2),
            ("a1b01c001", 1),
            ("a", 0),
            ("abc", 0),
            ("0", 1),
            ("7", 1),
            ("0a00b000", 1),
            ("1a2b3c", 3),
            ("10a100a010", 2),
            ("123456", 1),
            ("xyz000123xyz123", 1),
            ("ab0a2b2abab00", 2),
            ("0b011a000b00121b1", 4),
            ("ab21b01010", 2),
            ("00a0100b10", 3),
            ("0a220aa00a0", 2),
            ("2a212a012120ba0b0a0b", 4),
        ],
    )
    def test_num_different_integers(self, word: str, expected: int):
        result = run_num_different_integers(Solution, word)
        assert_num_different_integers(result, expected)

    @pytest.mark.parametrize(
        "word, expected",
        [
            pytest.param("a" * 1000, 0, id="all-letters"),
            pytest.param("9" * 1000, 1, id="one-long-integer"),
            pytest.param("0" * 1000, 1, id="all-zeros"),
            pytest.param("1a" * 500, 1, id="repeated-integer"),
            pytest.param("".join(f"{i}a" for i in range(100, 350)), 250, id="many-distinct"),
        ],
    )
    def test_num_different_integers_near_limits(self, word: str, expected: int):
        result = run_num_different_integers(Solution, word)
        assert_num_different_integers(result, expected)
