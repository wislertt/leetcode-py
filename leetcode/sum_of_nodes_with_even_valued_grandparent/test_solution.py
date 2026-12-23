import pytest

from leetcode_py import logged_test

from .helpers import assert_sum_even_grandparent, run_sum_even_grandparent
from .solution import Solution


class TestSumOfNodesWithEvenValuedGrandparent:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "root_list, expected",
        [
            ([6, 7, 8, 2, 7, 1, 3, 9, None, 1, 4, None, None, None, 5], 18),
            ([1], 0),
            ([2], 0),
            ([2, 3, 4], 0),
            ([2, 1, 1, 5], 5),
            ([1, 2, 2, 3, 3], 0),
            ([2, 1, 3, 4, 5, 6, 7], 22),
            ([1, 2, 4, 3, 5, 7, 9, 11], 11),
            ([4, None, 3, None, 100], 100),
            ([8, 8, None, 8, None, 8], 16),
            ([1, 3, 5, 7, 9, 11, 13], 0),
            ([50, 96, 35, 2, 63, 21, None, 65], 151),
            ([57, None, 42, None, 40, 87, 59, 61, 14, 67, 70, 80, 31, 72], 358),
            (
                [
                    63,
                    6,
                    69,
                    56,
                    84,
                    87,
                    90,
                    None,
                    67,
                    92,
                    37,
                    None,
                    69,
                    None,
                    79,
                    71,
                    98,
                    43,
                    33,
                    23,
                    14,
                    34,
                    32,
                ],
                478,
            ),
        ],
    )
    def test_sum_even_grandparent(self, root_list: list[int | None], expected: int):
        result = run_sum_even_grandparent(Solution, root_list)
        assert_sum_even_grandparent(result, expected)

    @pytest.mark.parametrize(
        "root_list, expected",
        [
            ([2] + [2, None] * 9999, 19996),
            ([2] * 10000, 19994),
            ([100] * 10000, 999700),
            ([1] * 10000, 0),
        ],
    )
    def test_sum_even_grandparent_near_limits(self, root_list: list[int | None], expected: int):
        result = run_sum_even_grandparent(Solution, root_list)
        assert_sum_even_grandparent(result, expected)
