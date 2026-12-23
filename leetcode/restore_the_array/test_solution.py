import pytest

from leetcode_py import logged_test

from .helpers import assert_number_of_arrays, run_number_of_arrays
from .solution import Solution


class TestRestoreTheArray:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "s, k, expected",
        [
            ("1000", 10000, 1),
            ("1000", 10, 0),
            ("1317", 2000, 8),
            ("1", 1, 1),
            ("9", 8, 0),
            ("11111", 9, 1),
            ("11111", 100000, 16),
            ("2020", 30, 1),
            ("1001", 100, 1),
            ("1234567890", 90, 34),
            ("999999999", 1000000000, 256),
            ("1000000000", 1000000000, 1),
            ("1000000001", 1000000000, 1),
            ("600342244431311113256628376226052681059", 703, 165489921),
            ("111111111111111111111111111111111111111111111111111111111111", 1000000000, 677762018),
            ("2197669816069", 25, 0),
            ("312337", 25, 3),
            ("49155121", 100000, 120),
            ("11303642924834", 25, 0),
        ],
    )
    def test_number_of_arrays(self, s: str, k: int, expected: int):
        result = run_number_of_arrays(Solution, s, k)
        assert_number_of_arrays(result, expected)

    @pytest.mark.parametrize(
        "s, k, expected",
        [
            pytest.param("1" * 100000, 1000000000, 98806521, id="all-ones-max-k"),
            pytest.param("9" * 100000, 1, 0, id="all-nines-k-one"),
            pytest.param("1" * 100000, 1, 1, id="all-ones-k-one"),
            pytest.param("1" + "0" * 99999, 1000000000, 0, id="one-then-zeros"),
            pytest.param("1317" * 25000, 2000, 2551919, id="repeated-example"),
        ],
    )
    def test_number_of_arrays_near_limits(self, s: str, k: int, expected: int):
        result = run_number_of_arrays(Solution, s, k)
        assert_number_of_arrays(result, expected)
