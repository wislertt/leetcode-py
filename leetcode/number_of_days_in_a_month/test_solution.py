import pytest

from leetcode_py import logged_test

from .helpers import assert_number_of_days, run_number_of_days
from .solution import Solution


class TestNumberOfDaysInAMonth:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "year, month, expected",
        [
            (1992, 7, 31),
            (2000, 2, 29),
            (1900, 2, 28),
            (1583, 1, 31),
            (1583, 2, 28),
            (1584, 2, 29),
            (1600, 2, 29),
            (1700, 2, 28),
            (1800, 2, 28),
            (2100, 2, 28),
            (2100, 12, 31),
            (2023, 2, 28),
            (2024, 2, 29),
            (2022, 2, 28),
            (2021, 1, 31),
            (2021, 2, 28),
            (2021, 3, 31),
            (2021, 4, 30),
            (2021, 5, 31),
            (2021, 6, 30),
            (2021, 7, 31),
            (2021, 8, 31),
            (2021, 9, 30),
            (2021, 10, 31),
            (2021, 11, 30),
            (2021, 12, 31),
        ],
    )
    def test_number_of_days(self, year: int, month: int, expected: int):
        result = run_number_of_days(Solution, year, month)
        assert_number_of_days(result, expected)
