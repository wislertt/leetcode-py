import pytest

from leetcode_py import logged_test

from .helpers import assert_maximum_time, run_maximum_time
from .solution import Solution


class TestLatestTimeByReplacingHiddenDigits:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "time, expected",
        [
            ("2?:?0", "23:50"),
            ("0?:3?", "09:39"),
            ("1?:22", "19:22"),
            ("??:??", "23:59"),
            ("?0:00", "20:00"),
            ("?3:15", "23:15"),
            ("?4:00", "14:00"),
            ("?9:59", "19:59"),
            ("2?:??", "23:59"),
            ("??:00", "23:00"),
            ("00:00", "00:00"),
            ("23:59", "23:59"),
            ("12:?4", "12:54"),
            ("12:4?", "12:49"),
            ("0?:??", "09:59"),
            ("?7:??", "17:59"),
        ],
    )
    def test_maximum_time(self, time: str, expected: str):
        result = run_maximum_time(Solution, time)
        assert_maximum_time(result, expected)
