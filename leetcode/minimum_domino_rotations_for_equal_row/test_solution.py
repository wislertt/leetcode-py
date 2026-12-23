import pytest

from leetcode_py import logged_test

from .helpers import assert_min_domino_rotations, run_min_domino_rotations
from .solution import Solution


class TestMinimumDominoRotationsForEqualRow:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "tops, bottoms, expected",
        [
            ([2, 1, 2, 4, 2, 2], [5, 2, 6, 2, 3, 2], 2),
            ([3, 5, 1, 2, 3], [3, 6, 3, 3, 4], -1),
            ([1, 1], [1, 1], 0),
            ([1, 2], [2, 1], 1),
            ([1, 2], [3, 4], -1),
            ([6, 6, 6], [1, 2, 3], 0),
            ([2, 3, 4], [6, 6, 6], 0),
            ([1, 2, 3], [2, 3, 1], -1),
            ([1, 2, 1, 2], [2, 1, 2, 1], 2),
            ([1, 2, 2, 2], [2, 1, 1, 1], 1),
            ([5, 1, 1, 1], [1, 2, 3, 4], 1),
            ([1, 2, 3, 4, 6], [6, 6, 6, 6, 5], 1),
            ([1, 1, 1, 1, 2], [2, 2, 2, 2, 3], 1),
            ([1, 4, 4, 3, 4, 4], [4, 2, 5, 4, 6, 2], 2),
            ([4, 2, 4, 1, 4, 6, 4, 4], [3, 4, 6, 4, 3, 4, 2, 6], 3),
            ([4, 4, 4, 4, 3, 4, 2, 4, 4], [5, 4, 4, 4, 4, 4, 4, 1, 2], 2),
            ([4, 4, 1, 4, 3, 1, 2, 4, 3, 4], [6, 2, 4, 1, 4, 4, 4, 4, 4, 3], 4),
            ([4, 4, 4, 4, 4, 4, 6, 4, 2, 1], [1, 6, 2, 3, 1, 4, 4, 4, 4, 5], -1),
        ],
    )
    def test_min_domino_rotations(self, tops: list[int], bottoms: list[int], expected: int):
        result = run_min_domino_rotations(Solution, tops, bottoms)
        assert_min_domino_rotations(result, expected)
