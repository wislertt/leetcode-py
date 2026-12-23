import pytest

from leetcode_py import logged_test

from .helpers import assert_num_of_ways, run_num_of_ways
from .solution import Solution


class TestNumberOfWaysToPaintN3Grid:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "n, expected",
        [
            (1, 12),
            (5000, 30228214),
            (2, 54),
            (3, 246),
            (4, 1122),
            (5, 5118),
            (6, 23346),
            (7, 106494),
            (10, 10107954),
            (20, 690883140),
            (100, 905790447),
            (1000, 650420578),
            (4999, 134620719),
        ],
    )
    def test_num_of_ways(self, n: int, expected: int):
        result = run_num_of_ways(Solution, n)
        assert_num_of_ways(result, expected)
