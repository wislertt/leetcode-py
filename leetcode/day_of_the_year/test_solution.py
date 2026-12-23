import pytest

from leetcode_py import logged_test

from .helpers import assert_day_of_year, run_day_of_year
from .solution import Solution


class TestDayOfTheYear:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "date, expected",
        [
            ("2019-01-09", 9),
            ("2019-02-10", 41),
            ("1900-01-01", 1),
            ("2019-12-31", 365),
            ("1900-02-28", 59),
            ("1900-03-01", 60),
            ("1900-12-31", 365),
            ("2000-02-29", 60),
            ("2000-03-01", 61),
            ("2000-12-31", 366),
            ("2004-02-29", 60),
            ("2016-12-31", 366),
            ("2019-03-01", 60),
            ("2012-01-31", 31),
            ("2012-02-01", 32),
            ("2008-10-10", 284),
            ("1999-09-09", 252),
            ("1904-07-04", 186),
            ("2018-11-30", 334),
            ("1950-06-15", 166),
        ],
    )
    def test_day_of_year(self, date: str, expected: int):
        result = run_day_of_year(Solution, date)
        assert_day_of_year(result, expected)
