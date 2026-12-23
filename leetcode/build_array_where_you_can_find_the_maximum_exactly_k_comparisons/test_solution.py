import pytest

from leetcode_py import logged_test

from .helpers import assert_num_of_arrays, run_num_of_arrays
from .solution import Solution


class TestBuildArrayWhereYouCanFindTheMaximumExactlyKComparisons:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "n, m, k, expected",
        [
            (2, 3, 1, 6),
            (5, 2, 3, 0),
            (9, 1, 1, 1),
            (1, 1, 0, 0),
            (1, 1, 1, 1),
            (1, 100, 1, 100),
            (3, 3, 2, 12),
            (4, 4, 4, 1),
            (5, 3, 4, 0),
            (6, 6, 3, 11025),
            (10, 10, 5, 282622725),
            (20, 30, 7, 394208304),
            (37, 17, 7, 418930126),
            (50, 1, 1, 1),
            (50, 100, 0, 0),
            (50, 100, 1, 435886633),
            (50, 100, 25, 34549172),
            (50, 100, 50, 538992043),
            (50, 49, 50, 0),
        ],
    )
    def test_num_of_arrays(self, n: int, m: int, k: int, expected: int):
        result = run_num_of_arrays(Solution, n, m, k)
        assert_num_of_arrays(result, expected)
