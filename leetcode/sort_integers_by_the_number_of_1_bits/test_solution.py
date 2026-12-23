import pytest

from leetcode_py import logged_test

from .helpers import assert_sort_by_bits, run_sort_by_bits
from .solution import Solution


class TestSortIntegersByTheNumberOf1Bits:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "arr, expected",
        [
            ([0, 1, 2, 3, 4, 5, 6, 7, 8], [0, 1, 2, 4, 8, 3, 5, 6, 7]),
            (
                [1024, 512, 256, 128, 64, 32, 16, 8, 4, 2, 1],
                [1, 2, 4, 8, 16, 32, 64, 128, 256, 512, 1024],
            ),
            ([0], [0]),
            ([10000], [10000]),
            ([0, 0, 0], [0, 0, 0]),
            ([5, 5, 3, 3, 1], [1, 3, 3, 5, 5]),
            ([10000, 0], [0, 10000]),
            ([1, 2, 3, 4, 5], [1, 2, 4, 3, 5]),
            ([8191, 8192, 10000, 9999], [8192, 10000, 9999, 8191]),
            ([7, 11, 13, 14], [7, 11, 13, 14]),
            ([15, 7, 3, 1, 0], [0, 1, 3, 7, 15]),
            ([2, 3, 2, 3, 2], [2, 2, 2, 3, 3]),
            ([15, 0, 33, 20, 33, 7], [0, 20, 33, 33, 7, 15]),
            ([10, 20, 20, 0, 34, 23, 13, 16, 34], [0, 16, 10, 20, 20, 34, 34, 13, 23]),
            (
                [1171, 5439, 1881, 3178, 969, 5119, 9171, 4330, 4906, 2063, 2185, 9197],
                [2185, 1171, 2063, 969, 3178, 4330, 4906, 1881, 9171, 5439, 9197, 5119],
            ),
            (
                [
                    6057,
                    7821,
                    202,
                    2095,
                    2050,
                    7766,
                    1534,
                    210,
                    8315,
                    2895,
                    9844,
                    3864,
                    5337,
                    2167,
                    9174,
                    8681,
                ],
                [
                    2050,
                    202,
                    210,
                    2095,
                    3864,
                    2167,
                    5337,
                    8315,
                    8681,
                    9844,
                    2895,
                    6057,
                    7766,
                    7821,
                    9174,
                    1534,
                ],
            ),
        ],
    )
    def test_sort_by_bits(self, arr: list[int], expected: list[int]):
        result = run_sort_by_bits(Solution, arr)
        assert_sort_by_bits(result, expected)

    @pytest.mark.parametrize(
        "arr, expected",
        [
            ([10000] * 500, [10000] * 500),
            ([0] * 500, [0] * 500),
            (list(range(499, -1, -1)), sorted(range(500), key=lambda x: (bin(x).count("1"), x))),
            ([8191, 8192] * 250, [8192] * 250 + [8191] * 250),
        ],
    )
    def test_sort_by_bits_near_limits(self, arr: list[int], expected: list[int]):
        result = run_sort_by_bits(Solution, arr)
        assert_sort_by_bits(result, expected)
