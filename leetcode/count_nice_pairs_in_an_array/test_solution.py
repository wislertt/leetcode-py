import pytest

from leetcode_py import logged_test

from .helpers import assert_count_nice_pairs, run_count_nice_pairs
from .solution import Solution


class TestCountNicePairsInAnArray:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums, expected",
        [
            ([42, 11, 1, 97], 2),
            ([13, 10, 35, 24, 76], 4),
            ([0], 0),
            ([1000000000], 0),
            ([0, 0], 1),
            ([1, 2, 3, 4, 5], 10),
            ([10, 100, 1000], 0),
            ([12, 21], 0),
            ([123, 123, 123], 3),
            ([120, 21, 1000000000, 1], 0),
            ([1, 11, 22, 101, 1001], 10),
            ([1000000000, 999999999, 0], 1),
            ([10, 21, 32, 43, 54], 10),
            ([198, 56, 94, 171, 123, 59, 84, 3, 30, 29], 1),
            (
                [
                    199,
                    159,
                    142,
                    133,
                    180,
                    189,
                    176,
                    200,
                    72,
                    146,
                    100,
                    7,
                    162,
                    137,
                    76,
                    56,
                    156,
                    173,
                    29,
                    102,
                    17,
                    148,
                    183,
                    99,
                    43,
                    53,
                    5,
                    171,
                    175,
                    32,
                ],
                22,
            ),
            (
                [
                    194,
                    184,
                    104,
                    165,
                    137,
                    143,
                    164,
                    28,
                    148,
                    46,
                    161,
                    87,
                    94,
                    7,
                    91,
                    67,
                    22,
                    17,
                    44,
                    70,
                    69,
                    108,
                    140,
                    197,
                    143,
                    130,
                    181,
                    124,
                    69,
                    62,
                    40,
                    21,
                    42,
                    176,
                    73,
                    190,
                    124,
                    152,
                    56,
                    8,
                    199,
                    108,
                    112,
                    93,
                    72,
                    130,
                    103,
                    185,
                    199,
                    130,
                    58,
                    5,
                    27,
                    124,
                    17,
                    67,
                    40,
                    113,
                    161,
                    86,
                ],
                90,
            ),
        ],
    )
    def test_count_nice_pairs(self, nums: list[int], expected: int):
        result = run_count_nice_pairs(Solution, nums)
        assert_count_nice_pairs(result, expected)

    @pytest.mark.parametrize(
        "nums, expected",
        [([0] * 100000, 999949972), ([1000000000] + [999999999] * 99999, 999849973)],
    )
    def test_count_nice_pairs_near_limits(self, nums: list[int], expected: int):
        result = run_count_nice_pairs(Solution, nums)
        assert_count_nice_pairs(result, expected)
