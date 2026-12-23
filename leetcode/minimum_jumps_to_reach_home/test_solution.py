import pytest

from leetcode_py import logged_test

from .helpers import assert_minimum_jumps, run_minimum_jumps
from .solution import Solution


class TestMinimumJumpsToReachHome:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "forbidden, a, b, x, expected",
        [
            ([14, 4, 18, 1, 15], 3, 15, 9, 3),
            ([8, 3, 16, 6, 12, 20], 15, 13, 11, -1),
            ([1, 6, 2, 14, 5, 17, 4], 16, 9, 7, 2),
            ([5], 3, 2, 0, 0),
            ([5], 2, 1, 1, 2),
            ([3], 3, 1, 6, -1),
            ([100], 5, 3, 2, 2),
            ([100], 5, 3, 4, 4),
            ([100], 2, 2, 3, -1),
            ([4], 3, 1, 1, -1),
            ([2000], 1, 1, 1999, 1999),
            (
                [
                    162,
                    118,
                    178,
                    152,
                    167,
                    100,
                    40,
                    74,
                    199,
                    186,
                    26,
                    73,
                    200,
                    127,
                    30,
                    124,
                    193,
                    84,
                    184,
                    36,
                    103,
                    149,
                    153,
                    9,
                    54,
                    154,
                    133,
                    95,
                    45,
                    198,
                    79,
                    157,
                    64,
                    122,
                    59,
                    71,
                    48,
                    177,
                    82,
                    35,
                    14,
                    176,
                    16,
                    108,
                    111,
                    6,
                    168,
                    31,
                    134,
                    164,
                    136,
                    72,
                    98,
                ],
                29,
                98,
                80,
                121,
            ),
        ],
    )
    def test_minimum_jumps(self, forbidden: list[int], a: int, b: int, x: int, expected: int):
        result = run_minimum_jumps(Solution, forbidden, a, b, x)
        assert_minimum_jumps(result, expected)

    @pytest.mark.parametrize(
        "forbidden, a, b, x, expected",
        [
            (list(range(1001, 2001)), 1, 2000, 1000, 1000),
            ([1], 1999, 2000, 2000, 3998),
            (list(range(1, 1001)), 2000, 1999, 1001, -1),
        ],
    )
    def test_minimum_jumps_near_limits(
        self, forbidden: list[int], a: int, b: int, x: int, expected: int
    ):
        result = run_minimum_jumps(Solution, forbidden, a, b, x)
        assert_minimum_jumps(result, expected)
