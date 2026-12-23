import pytest

from leetcode_py import logged_test

from .helpers import assert_asteroids_destroyed, run_asteroids_destroyed
from .solution import Solution


class TestDestroyingAsteroids:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "mass, asteroids, expected",
        [
            (10, [3, 9, 19, 5, 21], True),
            (5, [4, 9, 23, 4], False),
            (1, [1], True),
            (1, [2], False),
            (100000, [100000], True),
            (99999, [100000], False),
            (1, [1, 2, 4, 8, 16], True),
            (1, [1, 2, 4, 8, 17], False),
            (1, [16, 8, 4, 2, 1], True),
            (3, [3, 3, 3, 3], True),
            (2, [3, 3, 3], False),
            (5, [5, 10, 20, 40], True),
            (7, [1, 1, 1, 30], False),
            (7, [30, 10, 10, 3], True),
            (6, [30, 10, 10, 3], False),
            (4, [17, 22], False),
            (5, [27, 17, 20, 4, 9], True),
            (8, [19, 29, 28], False),
            (9, [4, 14, 21, 17, 5, 19], True),
            (4, [26, 8, 14, 16, 6, 5], False),
            (4, [29, 17, 27, 16], False),
            (8, [22, 26, 22, 28, 4], False),
            (1, [11, 26, 21, 25, 16], False),
        ],
    )
    def test_asteroids_destroyed(self, mass: int, asteroids: list[int], expected: bool):
        result = run_asteroids_destroyed(Solution, mass, asteroids)
        assert_asteroids_destroyed(result, expected)

    @pytest.mark.parametrize(
        "mass, asteroids, expected",
        [
            (100000, [100000] * 100000, True),
            (1, [1] * 100000, True),
            (1, list(range(1, 100001)), True),
            (99999, [100000] * 100000, False),
            (50000, [1] * 49999 + [100000], False),
            (50001, [100000] + [1] * 49999, True),
        ],
    )
    def test_asteroids_destroyed_near_limits(self, mass: int, asteroids: list[int], expected: bool):
        result = run_asteroids_destroyed(Solution, mass, asteroids)
        assert_asteroids_destroyed(result, expected)
