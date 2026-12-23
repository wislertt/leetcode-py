import pytest

from leetcode_py import logged_test

from .helpers import assert_decode, run_decode
from .solution import Solution


class TestDecodeXORedArray:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "encoded, first, expected",
        [
            ([1, 2, 3], 1, [1, 0, 2, 1]),
            ([6, 2, 7, 3], 4, [4, 2, 0, 7, 4]),
            ([0], 0, [0, 0]),
            ([1], 0, [0, 1]),
            ([0], 100000, [100000, 100000]),
            ([100000], 100000, [100000, 0]),
            ([0, 0, 0, 0], 7, [7, 7, 7, 7, 7]),
            ([5, 5, 5, 5], 0, [0, 5, 0, 5, 0]),
            ([1, 2, 4, 8, 16], 0, [0, 1, 3, 7, 15, 31]),
            ([16, 8, 4, 2, 1], 31, [31, 15, 7, 3, 1, 0]),
            ([1, 3, 5, 7, 9, 11], 2, [2, 3, 0, 5, 2, 11, 0]),
            ([65535, 65536, 100000], 99999, [99999, 96608, 31072, 131008]),
            (
                [39852, 61099, 77215, 81456, 43963, 90962, 72074, 57488],
                16509,
                [16509, 56273, 13690, 71909, 9941, 36206, 126524, 63414, 5926],
            ),
            (
                [
                    35019,
                    46461,
                    10456,
                    36813,
                    41236,
                    7392,
                    13067,
                    33344,
                    4186,
                    29052,
                    70766,
                    41742,
                    14495,
                    99446,
                    15274,
                ],
                24927,
                [
                    24927,
                    59796,
                    23785,
                    29745,
                    64508,
                    23272,
                    17928,
                    29955,
                    63299,
                    59161,
                    38501,
                    98827,
                    73989,
                    72090,
                    40428,
                    42566,
                ],
            ),
        ],
    )
    def test_decode(self, encoded: list[int], first: int, expected: list[int]):
        result = run_decode(Solution, encoded, first)
        assert_decode(result, expected)

    @pytest.mark.parametrize(
        "encoded, first, expected",
        [([100000] * 9999, 0, [0, 100000] * 5000), ([0] * 9999, 100000, [100000] * 10000)],
    )
    def test_decode_near_limits(self, encoded: list[int], first: int, expected: list[int]):
        result = run_decode(Solution, encoded, first)
        assert_decode(result, expected)
