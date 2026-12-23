import pytest

from leetcode_py import logged_test

from .helpers import assert_reinitialize_permutation, run_reinitialize_permutation
from .solution import Solution


class TestMinimumNumberOfOperationsToReinitializeAPermutation:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "n, expected",
        [
            (2, 1),
            (4, 2),
            (6, 4),
            (8, 3),
            (10, 6),
            (12, 10),
            (16, 4),
            (18, 8),
            (24, 11),
            (32, 5),
            (50, 21),
            (100, 30),
            (512, 9),
            (514, 18),
            (998, 332),
            (1000, 36),
        ],
    )
    def test_reinitialize_permutation(self, n: int, expected: int):
        result = run_reinitialize_permutation(Solution, n)
        assert_reinitialize_permutation(result, expected)
