import pytest

from leetcode_py import logged_test

from .helpers import assert_average, run_average
from .solution import Solution


class TestAverageSalaryExcludingTheMinimumAndMaximumSalary:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "salary, expected",
        [
            ([4000, 3000, 1000, 2000], 2500.0),
            ([1000, 2000, 3000], 2000.0),
            ([3000, 2000, 1000], 2000.0),
            ([1000, 1001, 1002], 1001.0),
            ([1000, 500000, 1000000], 500000.0),
            ([1000, 1001, 1000000], 1001.0),
            ([1000, 999999, 1000000], 999999.0),
            ([6000, 5000, 4000, 3000, 2000, 1000], 3500.0),
            ([8000, 9000, 2000, 3000, 6000, 1000], 4750.0),
            ([1000, 2000, 3000, 5000], 2500.0),
            ([48000, 59000, 99000, 13000, 78000, 45000, 31000], 52200.0),
            ([25000, 26000, 28000, 31000, 1000000], 28333.333333333332),
            ([238053, 8995, 554917, 328554], 283303.5),
            ([352402, 228108, 5704, 239722, 756660, 858786, 691324, 504379], 462099.1666666667),
            (
                [
                    759712,
                    310015,
                    723221,
                    118541,
                    502646,
                    131171,
                    699085,
                    842400,
                    517273,
                    657025,
                    280151,
                    114778,
                ],
                469884.0,
            ),
        ],
    )
    def test_average(self, salary: list[int], expected: float):
        result = run_average(Solution, salary)
        assert_average(result, expected)

    @pytest.mark.parametrize(
        "salary, expected",
        [
            (list(range(1000, 1100)), 1049.5),
            (list(range(1000000, 999900, -1)), 999950.5),
            ([1000, *range(999902, 1000001)], 999950.5),
        ],
    )
    def test_average_near_limits(self, salary: list[int], expected: float):
        result = run_average(Solution, salary)
        assert_average(result, expected)
