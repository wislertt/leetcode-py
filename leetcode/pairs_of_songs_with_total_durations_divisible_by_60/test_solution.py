import pytest

from leetcode_py import logged_test

from .helpers import assert_num_pairs_divisible_by_60, run_num_pairs_divisible_by_60
from .solution import Solution


class TestPairsOfSongsWithTotalDurationsDivisibleBy60:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "time, expected",
        [
            ([30, 20, 150, 100, 40], 3),
            ([60, 60, 60], 3),
            ([1], 0),
            ([60], 0),
            ([30, 30], 1),
            ([30, 31], 0),
            ([1, 59], 1),
            ([500, 500], 0),
            ([500, 40], 1),
            ([30, 90, 150, 210], 6),
            ([60, 120, 180, 240, 300], 10),
            ([1, 2, 3, 4, 5], 0),
            ([10, 50, 10, 50, 110], 6),
            ([15, 45, 75, 105, 135, 165], 9),
            ([59, 58, 57, 1, 2, 3], 3),
            ([20, 20, 40, 40, 40, 100], 8),
            ([30, 60, 30, 60, 1, 59, 119], 4),
            ([480, 420, 360, 499, 41, 101], 5),
            ([430, 390, 160, 350, 60, 270, 280, 270], 4),
            ([110, 100, 280, 470, 140, 70, 470, 330, 420, 330], 6),
            ([230, 180, 370, 450, 100, 260, 310, 390, 500, 470, 240, 340], 10),
        ],
    )
    def test_num_pairs_divisible_by_60(self, time: list[int], expected: int):
        result = run_num_pairs_divisible_by_60(Solution, time)
        assert_num_pairs_divisible_by_60(result, expected)
