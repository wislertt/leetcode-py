import pytest

from leetcode_py import logged_test

from .helpers import assert_day_of_the_week, run_day_of_the_week
from .solution import Solution


class TestDayOfTheWeek:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "day, month, year, expected",
        [
            (31, 8, 2019, "Saturday"),
            (18, 7, 1999, "Sunday"),
            (15, 8, 1993, "Sunday"),
            (1, 1, 1971, "Friday"),
            (31, 12, 1971, "Friday"),
            (29, 2, 1972, "Tuesday"),
            (1, 3, 1972, "Wednesday"),
            (28, 2, 1973, "Wednesday"),
            (1, 3, 1973, "Thursday"),
            (31, 12, 1999, "Friday"),
            (1, 1, 2000, "Saturday"),
            (29, 2, 2000, "Tuesday"),
            (1, 3, 2000, "Wednesday"),
            (29, 2, 2024, "Thursday"),
            (31, 12, 2024, "Tuesday"),
            (1, 1, 2100, "Friday"),
            (28, 2, 2100, "Sunday"),
            (1, 3, 2100, "Monday"),
            (31, 12, 2100, "Friday"),
            (9, 1, 1986, "Thursday"),
            (4, 2, 2097, "Monday"),
            (19, 3, 2043, "Thursday"),
            (17, 4, 2018, "Tuesday"),
            (8, 5, 1997, "Thursday"),
            (8, 6, 2034, "Thursday"),
            (22, 7, 2061, "Friday"),
            (27, 8, 2088, "Friday"),
            (1, 9, 1999, "Wednesday"),
            (14, 10, 2068, "Sunday"),
            (28, 11, 2006, "Tuesday"),
            (22, 12, 2073, "Friday"),
        ],
    )
    def test_day_of_the_week(self, day: int, month: int, year: int, expected: str):
        result = run_day_of_the_week(Solution, day, month, year)
        assert_day_of_the_week(result, expected)
