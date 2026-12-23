import pytest

from leetcode_py import logged_test

from .helpers import assert_number_of_combinations, run_number_of_combinations
from .solution import Solution


class TestNumberOfWaysToSeparateNumbers:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "num, expected",
        [
            ("327", 2),
            ("094", 0),
            ("0", 0),
            ("1", 1),
            ("9", 1),
            ("10", 1),
            ("11", 2),
            ("21", 1),
            ("123", 3),
            ("101", 1),
            ("1111", 5),
            ("1203", 2),
            ("121212", 8),
            ("987654321", 8),
            ("123456789", 30),
            ("100100100", 3),
            ("5005", 1),
            ("312312311", 10),
            ("212211101111", 18),
            ("102101112022021021", 22),
        ],
    )
    def test_number_of_combinations(self, num: str, expected: int):
        result = run_number_of_combinations(Solution, num)
        assert_number_of_combinations(result, expected)

    @pytest.mark.parametrize(
        "num, expected",
        [
            pytest.param("1" * 3500, 755568658, id="all-ones"),
            pytest.param("9" * 3500, 755568658, id="all-nines"),
            pytest.param("1" + "0" * 3499, 1, id="one-then-zeros"),
            pytest.param("0" * 3500, 0, id="all-zeros"),
        ],
    )
    def test_number_of_combinations_near_limits(self, num: str, expected: int):
        result = run_number_of_combinations(Solution, num)
        assert_number_of_combinations(result, expected)
