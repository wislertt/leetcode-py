import pytest

from leetcode_py import logged_test

from .helpers import assert_min_build_time, run_min_build_time
from .solution import Solution


class TestMinimumTimeToBuildBlocks:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "blocks, split, expected",
        [
            ([1], 1, 1),
            ([1, 2], 5, 7),
            ([1, 2, 3], 1, 4),
            ([100000], 100, 100000),
            ([7, 7], 1, 8),
            ([5, 5, 5, 5], 3, 11),
            ([1, 1, 1, 1, 1], 100, 301),
            ([1, 2, 3, 4, 5, 6, 7, 8], 1, 9),
            ([8, 7, 6, 5, 4, 3, 2, 1], 4, 19),
            ([1, 1, 1, 100000], 100, 100100),
            ([1, 2, 4, 8, 16, 32, 64], 2, 66),
            ([10, 20, 30, 40, 50], 10, 60),
            ([2, 9, 4, 7, 2, 7], 3, 15),
            ([10, 8, 28, 4, 19, 24, 1, 24, 24], 7, 45),
            ([93, 87, 15, 18, 74, 68, 82, 88, 15, 85, 96, 39], 15, 141),
            (
                [
                    90204,
                    87739,
                    88345,
                    67593,
                    37683,
                    22129,
                    76638,
                    88123,
                    58334,
                    47524,
                    18318,
                    52883,
                    38243,
                    95007,
                    54980,
                ],
                100,
                95107,
            ),
            ([1] * 1000, 1, 11),
            ([100000] * 1000, 100, 101000),
            (list(range(1, 100001, 100)), 100, 100001),
            (list(range(1000, 0, -1)), 1, 1001),
        ],
    )
    def test_min_build_time(self, blocks: list[int], split: int, expected: int):
        result = run_min_build_time(Solution, blocks, split)
        assert_min_build_time(result, expected)
