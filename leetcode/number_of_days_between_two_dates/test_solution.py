import pytest

from leetcode_py import logged_test

from .helpers import assert_days_between_dates, run_days_between_dates
from .solution import Solution


class TestNumberOfDaysBetweenTwoDates:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "date1, date2, expected",
        [
            ("2019-06-29", "2019-06-30", 1),
            ("2020-01-15", "2019-12-31", 15),
            ("1971-01-01", "1971-01-01", 0),
            ("2100-12-31", "2100-12-31", 0),
            ("1971-01-01", "2100-12-31", 47481),
            ("2100-12-31", "1971-01-01", 47481),
            ("2020-02-28", "2020-03-01", 2),
            ("2019-02-28", "2019-03-01", 1),
            ("2000-02-28", "2000-03-01", 2),
            ("2100-02-28", "2100-03-01", 1),
            ("1999-12-31", "2000-01-01", 1),
            ("2021-01-01", "2022-01-01", 365),
            ("2024-01-01", "2025-01-01", 366),
            ("2023-07-04", "2023-01-04", 181),
            ("1985-10-26", "2015-10-21", 10952),
        ],
    )
    def test_days_between_dates(self, date1: str, date2: str, expected: int):
        result = run_days_between_dates(Solution, date1, date2)
        assert_days_between_dates(result, expected)
