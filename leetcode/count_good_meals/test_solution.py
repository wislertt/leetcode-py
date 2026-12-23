import pytest

from leetcode_py import logged_test

from .helpers import assert_count_pairs, run_count_pairs
from .solution import Solution


class TestCountGoodMeals:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "deliciousness, expected",
        [
            ([1, 3, 5, 7, 9], 4),
            ([1, 1, 1, 3, 3, 3, 7], 15),
            ([1], 0),
            ([0], 0),
            ([0, 0], 0),
            ([0, 1], 1),
            ([1, 1], 1),
            ([2, 2, 2, 2], 6),
            ([3, 3, 3], 0),
            ([0, 1, 2, 4, 8, 16], 5),
            ([1048576, 1048576], 1),
            ([0, 1048576], 1),
            ([1, 1048575, 1048576, 0], 3),
            ([149, 107, 1, 63, 0, 1, 6867, 1325, 5611, 2581, 39, 89, 46, 18, 12, 20, 22, 234], 12),
            ([7, 4, 8, 1, 3, 4, 8, 5, 6, 8, 6, 6, 2, 7, 5, 5, 2, 6, 2, 8], 28),
            (
                [
                    53,
                    34,
                    63,
                    47,
                    49,
                    23,
                    61,
                    26,
                    49,
                    12,
                    32,
                    11,
                    6,
                    48,
                    28,
                    0,
                    9,
                    43,
                    21,
                    0,
                    27,
                    64,
                    35,
                    56,
                    57,
                    44,
                    4,
                    10,
                    5,
                    0,
                    27,
                    2,
                    4,
                    43,
                    62,
                    7,
                    20,
                    35,
                    55,
                    38,
                    57,
                    13,
                    6,
                    2,
                    56,
                    58,
                    20,
                    48,
                    36,
                    12,
                    31,
                    25,
                    36,
                    44,
                    32,
                    64,
                    26,
                    41,
                    49,
                    57,
                ],
                75,
            ),
        ],
    )
    def test_count_pairs(self, deliciousness: list[int], expected: int):
        result = run_count_pairs(Solution, deliciousness)
        assert_count_pairs(result, expected)

    @pytest.mark.parametrize(
        "deliciousness, expected",
        [
            ([0] * 100000, 0),
            ([1] * 100000, 999949972),
            ([1048576] * 100000, 999949972),
            ([0, 1048576] * 50000, 749974979),
            (list(range(100000)), 99999),
        ],
    )
    def test_count_pairs_near_limits(self, deliciousness: list[int], expected: int):
        result = run_count_pairs(Solution, deliciousness)
        assert_count_pairs(result, expected)
