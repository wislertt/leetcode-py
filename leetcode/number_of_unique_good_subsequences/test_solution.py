import pytest

from leetcode_py import logged_test

from .helpers import (
    assert_number_of_unique_good_subsequences,
    run_number_of_unique_good_subsequences,
)
from .solution import Solution


class TestNumberOfUniqueGoodSubsequences:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "binary, expected",
        [
            ("001", 2),
            ("11", 2),
            ("101", 5),
            ("0", 1),
            ("1", 1),
            ("00", 1),
            ("10", 3),
            ("01", 2),
            ("1010", 8),
            ("0000111", 4),
            ("111000", 13),
            ("100110101", 71),
            ("0101010101", 89),
            ("11001100110011", 577),
        ],
    )
    def test_number_of_unique_good_subsequences(self, binary: str, expected: int):
        result = run_number_of_unique_good_subsequences(Solution, binary)
        assert_number_of_unique_good_subsequences(result, expected)

    @pytest.mark.parametrize(
        "binary, expected",
        [
            pytest.param("1" * 100000, 100000, id="all-ones"),
            pytest.param("0" * 100000, 1, id="all-zeros"),
            pytest.param("1" + "0" * 99999, 100001, id="one-then-zeros"),
            pytest.param("10" * 50000, 879053727, id="alternating"),
            pytest.param("0" * 50000 + "1" * 50000, 50001, id="zeros-then-ones"),
        ],
    )
    def test_number_of_unique_good_subsequences_near_limits(self, binary: str, expected: int):
        result = run_number_of_unique_good_subsequences(Solution, binary)
        assert_number_of_unique_good_subsequences(result, expected)
