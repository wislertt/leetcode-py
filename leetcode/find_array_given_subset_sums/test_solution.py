import pytest

from leetcode_py import logged_test

from .helpers import assert_recover_array, run_recover_array
from .solution import Solution


class TestFindArrayGivenSubsetSums:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "n, sums, expected",
        [
            (3, [-3, -2, -1, 0, 0, 1, 2, 3], [1, 2, -3]),
            (2, [0, 0, 0, 0], [0, 0]),
            (4, [0, 0, 5, 5, 4, -1, 4, 9, 9, -1, 4, 3, 4, 8, 3, 8], [0, -1, 4, 5]),
            (1, [0, 7], [7]),
            (1, [0, -7], [-7]),
            (1, [0, 0], [0]),
            (1, [0, 10000], [10000]),
            (1, [0, -10000], [-10000]),
            (2, [-5, 5, 0, 0], [5, -5]),
            (3, [0, -3, -5, -2, -3, -1, -4, -6], [-1, -2, -3]),
            (3, [2, 0, 4, 6, 2, 2, 4, 4], [2, 2, 2]),
            (4, [10, 6, 13, 15, 5, 9, 2, 12, 11, 4, 0, 1, 7, 14, 8, 3], [1, 2, 4, 8]),
            (4, [0, -4, 0, 4, 0, 0, 4, 8, 4, 0, 8, 4, 0, 4, 4, -4], [-4, 0, 4, 4]),
            (
                5,
                [
                    0,
                    2,
                    6,
                    5,
                    6,
                    8,
                    9,
                    5,
                    1,
                    5,
                    2,
                    -1,
                    -1,
                    7,
                    5,
                    -1,
                    4,
                    1,
                    4,
                    -2,
                    7,
                    3,
                    0,
                    8,
                    8,
                    2,
                    3,
                    8,
                    9,
                    2,
                    -2,
                    -1,
                ],
                [3, -1, -1, 6, 0],
            ),
            (
                5,
                [
                    45,
                    0,
                    54,
                    -24,
                    70,
                    110,
                    -73,
                    -28,
                    45,
                    21,
                    5,
                    16,
                    5,
                    12,
                    94,
                    -89,
                    49,
                    61,
                    -4,
                    61,
                    16,
                    25,
                    -49,
                    -40,
                    21,
                    -44,
                    -33,
                    -24,
                    65,
                    0,
                    9,
                    -40,
                ],
                [49, -40, -49, 45, 16],
            ),
            (
                4,
                [
                    -243,
                    -50,
                    366,
                    193,
                    173,
                    -274,
                    -447,
                    -81,
                    162,
                    0,
                    -31,
                    -690,
                    -254,
                    -497,
                    416,
                    609,
                ],
                [193, -243, -447, 416],
            ),
        ],
    )
    def test_recover_array(self, n: int, sums: list[int], expected: list[int]):
        result = run_recover_array(Solution, n, sums)
        assert_recover_array(result, expected)

    @pytest.mark.parametrize(
        "n, sums, expected",
        [
            pytest.param(15, [0] * 32768, [0] * 15, id="all-zeros"),
            pytest.param(
                15, [666 * i.bit_count() for i in range(32768)], [666] * 15, id="all-equal-positive"
            ),
            pytest.param(
                15,
                [-666 * i.bit_count() for i in range(32768)],
                [-666] * 15,
                id="all-equal-negative",
            ),
            pytest.param(
                14,
                [700 * ((i & 127).bit_count() - (i >> 7).bit_count()) for i in range(16384)],
                [700] * 7 + [-700] * 7,
                id="mixed-signs",
            ),
            pytest.param(
                15,
                [*range(-10000, -1808), *range(8192)] * 2,
                [-10000, *(2**k for k in range(13)), 0],
                id="distinct-range",
            ),
        ],
    )
    def test_recover_array_near_limits(self, n: int, sums: list[int], expected: list[int]):
        result = run_recover_array(Solution, n, sums)
        assert_recover_array(result, expected)
