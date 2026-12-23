import pytest

from leetcode_py import logged_test

from .helpers import assert_build_wall, run_build_wall
from .solution import Solution


class TestNumberOfWaysToBuildSturdyBrickWall:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "height, width, bricks, expected",
        [
            (2, 3, [1, 2], 2),
            (1, 1, [5], 0),
            (1, 1, [1], 1),
            (100, 1, [1], 1),
            (2, 1, [2, 3], 0),
            (1, 3, [1, 2], 3),
            (5, 3, [1, 2], 2),
            (3, 4, [4], 1),
            (100, 10, [10], 1),
            (2, 4, [2], 0),
            (1, 4, [2], 1),
            (3, 5, [2, 4], 0),
            (2, 5, [3, 2], 2),
            (4, 6, [1, 2, 3], 634),
            (7, 7, [2, 3, 5], 256),
            (1, 10, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 512),
            (2, 10, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 19683),
            (100, 10, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 946849490),
            (100, 10, [2, 3], 940398540),
            (100, 10, [10, 1, 9, 5], 800716634),
            (50, 9, [6, 3, 1], 501555922),
        ],
    )
    def test_build_wall(self, height: int, width: int, bricks: list[int], expected: int):
        result = run_build_wall(Solution, height, width, bricks)
        assert_build_wall(result, expected)
