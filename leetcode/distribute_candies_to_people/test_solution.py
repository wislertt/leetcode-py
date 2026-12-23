import pytest

from leetcode_py import logged_test

from .helpers import assert_distribute_candies, run_distribute_candies
from .solution import Solution


class TestDistributeCandiesToPeople:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "candies, num_people, expected",
        [
            (7, 4, [1, 2, 3, 1]),
            (10, 3, [5, 2, 3]),
            (1, 1, [1]),
            (1, 5, [1, 0, 0, 0, 0]),
            (1000000000, 1, [1000000000]),
            (3, 2, [1, 2]),
            (4, 2, [2, 2]),
            (6, 3, [1, 2, 3]),
            (15, 5, [1, 2, 3, 4, 5]),
            (16, 5, [2, 2, 3, 4, 5]),
            (60, 4, [15, 18, 15, 12]),
            (100, 7, [9, 11, 13, 15, 17, 19, 16]),
            (2, 10, [1, 1, 0, 0, 0, 0, 0, 0, 0, 0]),
            (1000000000, 2, [500008040, 499991960]),
            (
                1000000000,
                12,
                [
                    83324539,
                    83328266,
                    83331993,
                    83335720,
                    83339447,
                    83343174,
                    83346901,
                    83350628,
                    83348074,
                    83313360,
                    83317086,
                    83320812,
                ],
            ),
            (
                999999999,
                9,
                [
                    111091933,
                    111096902,
                    111101871,
                    111106840,
                    111111809,
                    111116778,
                    111121747,
                    111126716,
                    111125403,
                ],
            ),
            (3307, 9, [333, 342, 351, 360, 369, 378, 387, 396, 391]),
            (3856, 4, [946, 968, 990, 952]),
            (1615, 3, [532, 551, 532]),
            (1387, 4, [334, 338, 351, 364]),
        ],
    )
    def test_distribute_candies(self, candies: int, num_people: int, expected: list[int]):
        result = run_distribute_candies(Solution, candies, num_people)
        assert_distribute_candies(result, expected)
