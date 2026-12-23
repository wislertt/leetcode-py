import pytest

from leetcode_py import logged_test

from .helpers import assert_count_pairs, run_count_pairs
from .solution import Solution


class TestCountPairsWithXorInARange:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums, low, high, expected",
        [
            ([1, 4, 2, 7], 2, 6, 6),
            ([9, 8, 4, 2, 1], 5, 14, 8),
            ([1], 1, 1, 0),
            ([1, 1], 1, 20000, 0),
            ([1, 2], 3, 3, 1),
            ([1, 2], 1, 2, 0),
            ([1, 2], 4, 9, 0),
            ([5, 5, 5, 10, 10], 15, 15, 6),
            ([1, 2, 3, 4, 5, 6, 7, 8], 1, 20000, 28),
            ([20000, 1], 20000, 20000, 0),
            ([20000, 19999, 16384, 16383], 1, 20000, 3),
            ([9, 5, 9, 10, 10, 7], 2, 3, 5),
            ([1, 26, 15, 1, 29, 5, 8, 28, 4, 8], 5, 19, 22),
            ([81, 117, 11, 2, 75, 112, 18, 137, 74, 148, 126, 200, 79, 18, 122], 194, 200, 5),
            (
                [
                    17285,
                    5288,
                    7549,
                    3742,
                    18320,
                    14449,
                    3028,
                    19291,
                    19462,
                    9029,
                    4925,
                    18503,
                    2166,
                    13276,
                    17238,
                    4572,
                    2036,
                    17829,
                    8810,
                    518,
                    5398,
                    4558,
                    7719,
                    9878,
                    6793,
                    11678,
                    12753,
                    17478,
                    8171,
                    19104,
                ],
                1918,
                2239,
                6,
            ),
        ],
    )
    def test_count_pairs(self, nums: list[int], low: int, high: int, expected: int):
        result = run_count_pairs(Solution, nums, low, high)
        assert_count_pairs(result, expected)

    @pytest.mark.parametrize(
        "nums, low, high, expected",
        [
            ([1] * 20000, 1, 20000, 0),
            ([1, 2] * 10000, 3, 3, 100000000),
            (list(range(1, 20001)), 1, 20000, 153811761),
            (list(range(20000, 0, -1)), 5000, 15000, 81918191),
        ],
    )
    def test_count_pairs_near_limits(self, nums: list[int], low: int, high: int, expected: int):
        result = run_count_pairs(Solution, nums, low, high)
        assert_count_pairs(result, expected)
