import pytest

from leetcode_py import logged_test

from .helpers import assert_good_days_to_rob_bank, run_good_days_to_rob_bank
from .solution import Solution


class TestFindGoodDaysToRobTheBank:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "security, time, expected",
        [
            ([5, 3, 3, 3, 5, 6, 2], 2, [2, 3]),
            ([1, 1, 1, 1, 1], 0, [0, 1, 2, 3, 4]),
            ([1, 2, 3, 4, 5, 6], 2, []),
            ([1], 0, [0]),
            ([1], 1, []),
            ([0], 100000, []),
            ([3, 2, 1, 2, 3], 2, [2]),
            ([3, 2, 1, 2, 3], 3, []),
            ([1, 2, 3, 4, 5], 0, [0, 1, 2, 3, 4]),
            ([6, 5, 4, 3, 2, 1], 1, []),
            ([1, 2, 3, 4, 5, 6], 1, []),
            ([4, 4, 4, 4, 4], 2, [2]),
            ([2, 1, 2, 1, 2, 1, 2], 1, [1, 3, 5]),
            ([100000, 0, 100000], 1, [1]),
            ([9, 8, 7, 7, 7, 8, 9, 6, 5, 5, 6, 7], 2, [2, 3, 4, 8, 9]),
            ([3, 0, 3, 0, 4, 3, 2, 0, 0, 1], 1, [1, 3, 7, 8]),
            ([3, 2, 0, 2, 0, 3, 3, 2, 2, 0, 2, 3], 2, [9]),
            ([4, 3, 3, 3, 2, 2, 4, 3, 1, 3], 2, [4]),
            ([3, 0, 3, 1, 4, 1, 4, 3, 2, 3], 2, []),
            ([2, 1, 4, 3, 3, 1, 1, 0, 2, 4, 0], 1, [1, 3, 5, 7]),
        ],
    )
    def test_good_days_to_rob_bank(self, security: list[int], time: int, expected: list[int]):
        result = run_good_days_to_rob_bank(Solution, security, time)
        assert_good_days_to_rob_bank(result, expected)

    @pytest.mark.parametrize(
        "security, time, expected",
        [
            ([100000] * 100000, 100, list(range(100, 99900))),
            ([100000] * 100000, 49999, [49999, 50000]),
            (list(range(100000)), 0, list(range(100000))),
            (list(range(100000)), 100000, []),
            ([abs(i - 50000) for i in range(100000)], 49999, [50000]),
        ],
    )
    def test_good_days_to_rob_bank_near_limits(
        self, security: list[int], time: int, expected: list[int]
    ):
        result = run_good_days_to_rob_bank(Solution, security, time)
        assert_good_days_to_rob_bank(result, expected)
