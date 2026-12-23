import pytest

from leetcode_py import logged_test

from .helpers import assert_number_of_rounds, run_number_of_rounds
from .solution import Solution


class TestTheNumberOfFullRoundsYouHavePlayed:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "login_time, logout_time, expected",
        [
            ("09:31", "10:14", 1),
            ("21:30", "03:00", 22),
            ("00:00", "23:59", 95),
            ("00:01", "00:00", 95),
            ("00:00", "00:15", 1),
            ("00:00", "00:14", 0),
            ("00:01", "00:14", 0),
            ("00:14", "00:30", 1),
            ("00:16", "00:29", 0),
            ("12:01", "12:00", 95),
            ("23:45", "00:00", 1),
            ("23:46", "00:14", 0),
            ("23:59", "00:00", 0),
            ("23:59", "23:58", 95),
            ("10:00", "11:00", 4),
            ("10:01", "10:59", 2),
            ("16:28", "14:26", 87),
            ("04:27", "22:00", 70),
            ("22:27", "05:34", 28),
            ("22:59", "10:23", 45),
        ],
    )
    def test_number_of_rounds(self, login_time: str, logout_time: str, expected: int):
        result = run_number_of_rounds(Solution, login_time, logout_time)
        assert_number_of_rounds(result, expected)
