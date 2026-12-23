import pytest

from leetcode_py import logged_test

from .helpers import assert_maximum_even_split, run_maximum_even_split
from .solution import Solution


class TestMaximumSplitOfPositiveEvenIntegers:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "final_sum, expected",
        [
            (12, [2, 4, 6]),
            (7, []),
            (28, [6, 8, 2, 12]),
            (1, []),
            (2, [2]),
            (4, [4]),
            (6, [2, 4]),
            (8, [2, 6]),
            (10, [2, 8]),
            (14, [2, 4, 8]),
            (18, [2, 4, 12]),
            (20, [2, 4, 6, 8]),
            (30, [2, 4, 6, 8, 10]),
            (42, [2, 4, 6, 8, 10, 12]),
            (99, []),
            (100, [2, 4, 6, 8, 10, 12, 14, 16, 28]),
            (110, [2, 4, 6, 8, 10, 12, 14, 16, 18, 20]),
            (112, [2, 4, 6, 8, 10, 12, 14, 16, 18, 22]),
            (
                1000,
                [
                    2,
                    4,
                    6,
                    8,
                    10,
                    12,
                    14,
                    16,
                    18,
                    20,
                    22,
                    24,
                    26,
                    28,
                    30,
                    32,
                    34,
                    36,
                    38,
                    40,
                    42,
                    44,
                    46,
                    48,
                    50,
                    52,
                    54,
                    56,
                    58,
                    60,
                    70,
                ],
            ),
        ],
    )
    def test_maximum_even_split(self, final_sum: int, expected: list[int]):
        result = run_maximum_even_split(Solution, final_sum)
        assert_maximum_even_split(result, expected)

    @pytest.mark.parametrize(
        "final_sum, expected",
        [
            (10000000000, [*range(2, 199998, 2), 299998]),
            (9999999998, [*range(2, 199998, 2), 299996]),
            (9999999999, []),
            (9999900000, [*range(2, 199999, 2)]),
        ],
    )
    def test_maximum_even_split_near_limits(self, final_sum: int, expected: list[int]):
        result = run_maximum_even_split(Solution, final_sum)
        assert_maximum_even_split(result, expected)
