import pytest

from leetcode_py import logged_test

from .helpers import assert_maximum_score, run_maximum_score
from .solution import Solution


class TestMaximumScoreFromRemovingStones:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "a, b, c, expected",
        [
            (2, 4, 6, 6),
            (4, 4, 6, 7),
            (1, 8, 8, 8),
            (1, 1, 1, 1),
            (1, 1, 2, 2),
            (1, 1, 100000, 2),
            (100000, 1, 1, 2),
            (1, 100000, 1, 2),
            (100000, 100000, 100000, 150000),
            (99999, 100000, 100000, 149999),
            (1, 100000, 100000, 100000),
            (50000, 50000, 100000, 100000),
            (49999, 50000, 100000, 99999),
            (50000, 50001, 100000, 100000),
            (3, 5, 7, 7),
            (9, 2, 3, 5),
            (6, 6, 7, 9),
        ],
    )
    def test_maximum_score(self, a: int, b: int, c: int, expected: int):
        result = run_maximum_score(Solution, a, b, c)
        assert_maximum_score(result, expected)
