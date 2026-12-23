import pytest

from leetcode_py import logged_test

from .helpers import assert_convert_time, run_convert_time
from .solution import Solution


class TestMinimumNumberOfOperationsToConvertTime:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "current, correct, expected",
        [
            ("02:30", "04:35", 3),
            ("11:00", "11:01", 1),
            ("00:00", "00:00", 0),
            ("23:59", "23:59", 0),
            ("00:00", "23:59", 32),
            ("09:00", "09:05", 1),
            ("09:00", "09:15", 1),
            ("09:00", "10:00", 1),
            ("09:00", "09:04", 4),
            ("09:00", "09:14", 6),
            ("09:59", "10:00", 1),
            ("00:00", "00:59", 9),
            ("06:04", "23:49", 20),
            ("01:42", "17:54", 20),
            ("00:22", "13:34", 17),
            ("06:24", "17:56", 15),
            ("00:20", "23:03", 29),
            ("00:31", "20:16", 22),
        ],
    )
    def test_convert_time(self, current: str, correct: str, expected: int):
        result = run_convert_time(Solution, current, correct)
        assert_convert_time(result, expected)
