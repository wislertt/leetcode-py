import pytest

from leetcode_py import logged_test

from .helpers import assert_circular_permutation, run_circular_permutation
from .solution import Solution


class TestCircularPermutationInBinaryRepresentation:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "n, start",
        [
            (2, 3),
            (3, 2),
            (1, 0),
            (1, 1),
            (2, 0),
            (2, 1),
            (2, 2),
            (3, 0),
            (3, 7),
            (3, 5),
            (4, 0),
            (4, 15),
            (4, 6),
            (5, 19),
            (6, 42),
            (8, 128),
            (10, 1023),
        ],
    )
    def test_circular_permutation(self, n: int, start: int):
        result = run_circular_permutation(Solution, n, start)
        assert_circular_permutation(result, n, start)

    @pytest.mark.parametrize("n, start", [(16, 0), (16, 65535), (16, 32768)])
    def test_circular_permutation_near_limits(self, n: int, start: int):
        result = run_circular_permutation(Solution, n, start)
        assert_circular_permutation(result, n, start)
