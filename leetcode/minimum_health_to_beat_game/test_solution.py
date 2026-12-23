import pytest

from leetcode_py import logged_test

from .helpers import assert_minimum_health, run_minimum_health
from .solution import Solution


class TestMinimumHealthToBeatGame:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "damage, armor, expected",
        [
            ([2, 7, 4, 3], 4, 13),
            ([2, 5, 3, 4], 7, 10),
            ([3, 3, 3], 0, 10),
            ([0], 0, 1),
            ([5], 0, 6),
            ([5], 5, 1),
            ([5], 9, 1),
            ([9], 4, 6),
            ([0, 0, 0], 10, 1),
            ([1, 2, 3, 4, 5], 3, 13),
            ([5, 4, 3, 2, 1], 100, 11),
            ([8, 8, 2], 8, 11),
            ([4, 7, 1, 7], 2, 18),
            ([4, 7, 13, 3, 11, 8], 5, 42),
            ([17, 18, 2, 30, 21, 18, 22, 25, 22], 25, 151),
            ([2, 2, 36, 21, 35, 8, 19, 40, 18, 26, 0, 44], 45, 208),
        ],
    )
    def test_minimum_health(self, damage: list[int], armor: int, expected: int):
        result = run_minimum_health(Solution, damage, armor)
        assert_minimum_health(result, expected)

    @pytest.mark.parametrize(
        "damage, armor, expected",
        [
            ([100000] * 100000, 100000, 9999900001),
            ([100000] * 100000, 0, 10000000001),
            ([0] * 99999 + [100000], 100000, 1),
            (list(range(1, 100001)), 50000, 5000000000 + 1),
        ],
    )
    def test_minimum_health_near_limits(self, damage: list[int], armor: int, expected: int):
        result = run_minimum_health(Solution, damage, armor)
        assert_minimum_health(result, expected)
