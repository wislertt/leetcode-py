import pytest

from leetcode_py import logged_test

from .helpers import assert_ways_to_fill_array, run_ways_to_fill_array
from .solution import Solution


class TestCountWaysToMakeArrayWithProduct:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "queries, expected",
        [
            ([[2, 6], [5, 1], [73, 660]], [4, 1, 50734910]),
            ([[1, 1], [2, 2], [3, 3], [4, 4], [5, 5]], [1, 2, 3, 10, 5]),
            ([[1, 1]], [1]),
            ([[1, 10000]], [1]),
            ([[10000, 1]], [1]),
            ([[10000, 10000]], [418224726]),
            ([[10000, 9973]], [10000]),
            ([[10000, 8192]], [83600675]),
            ([[10000, 7560]], [564520510]),
            ([[3, 8], [3, 8], [2, 36]], [10, 10, 9]),
            ([[2, 9973], [3, 9409], [4, 9999]], [2, 6, 160]),
            ([[13, 64], [64, 13], [100, 100]], [18564, 64, 25502500]),
            (
                [[27, 55], [22, 51], [13, 15], [2, 33], [2, 94], [15, 55]],
                [729, 484, 169, 4, 4, 225],
            ),
            (
                [[15, 48], [15, 58], [23, 19], [19, 46], [1, 51], [3, 7], [10, 89], [16, 52]],
                [45900, 225, 23, 361, 1, 3, 10, 2176],
            ),
            (
                [
                    [23, 95],
                    [26, 38],
                    [11, 69],
                    [3, 43],
                    [12, 63],
                    [15, 28],
                    [5, 94],
                    [2, 39],
                    [26, 61],
                    [7, 27],
                ],
                [529, 676, 121, 3, 936, 1800, 25, 4, 26, 84],
            ),
        ],
    )
    def test_ways_to_fill_array(self, queries: list[list[int]], expected: list[int]):
        result = run_ways_to_fill_array(Solution, queries)
        assert_ways_to_fill_array(result, expected)

    @pytest.mark.parametrize(
        "queries, expected",
        [
            ([[10000, 8192]] * 10000, [83600675] * 10000),
            ([[10000, 7560]] * 10000, [564520510] * 10000),
            ([[10000, 9973]] * 10000, [10000] * 10000),
            ([[1, k] for k in range(1, 10001)], [1] * 10000),
        ],
    )
    def test_ways_to_fill_array_near_limits(self, queries: list[list[int]], expected: list[int]):
        result = run_ways_to_fill_array(Solution, queries)
        assert_ways_to_fill_array(result, expected)
