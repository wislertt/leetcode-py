import pytest

from leetcode_py import logged_test

from .helpers import assert_moves_to_make_zigzag, run_moves_to_make_zigzag
from .solution import Solution


class TestDecreaseElementsToMakeArrayZigzag:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums, expected",
        [
            ([1, 2, 3], 2),
            ([9, 6, 1, 6, 2], 4),
            ([1], 0),
            ([1000], 0),
            ([1, 1], 1),
            ([1, 2], 0),
            ([2, 1], 0),
            ([5, 5, 5], 1),
            ([1, 1, 1, 1], 2),
            ([1, 2, 1, 2, 1], 0),
            ([2, 1, 2, 1, 2], 0),
            ([3, 2, 1], 2),
            ([1, 2, 3, 4, 5, 6], 4),
            ([10, 4, 4, 10, 10, 6, 2, 3], 13),
            ([2, 7, 10, 9, 8, 9], 4),
            ([1000, 1000, 1000, 1000, 1000], 2),
            ([1, 1000, 1, 1000, 1000, 1], 1000),
            ([17, 16, 16, 16, 6, 18, 5, 2, 2, 15, 1, 11], 8),
            ([167, 230, 949, 384, 407, 80, 990, 746, 887, 959, 999, 812, 674, 610, 616], 276),
            (
                [
                    471,
                    608,
                    77,
                    70,
                    849,
                    739,
                    551,
                    832,
                    287,
                    753,
                    718,
                    506,
                    728,
                    299,
                    92,
                    386,
                    475,
                    701,
                    567,
                    320,
                    691,
                    112,
                    330,
                    669,
                    374,
                    159,
                    619,
                    472,
                    347,
                    895,
                    258,
                    42,
                    206,
                    44,
                    85,
                    793,
                    183,
                    838,
                    74,
                    402,
                ],
                3669,
            ),
        ],
    )
    def test_moves_to_make_zigzag(self, nums: list[int], expected: int):
        result = run_moves_to_make_zigzag(Solution, nums)
        assert_moves_to_make_zigzag(result, expected)
