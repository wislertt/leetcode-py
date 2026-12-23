import pytest

from leetcode_py import logged_test

from .helpers import assert_maximum_bob_points, run_maximum_bob_points
from .solution import Solution


class TestMaximumPointsInAnArcheryCompetition:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "num_arrows, alice_arrows, expected",
        [
            (9, [1, 1, 0, 1, 0, 0, 2, 1, 0, 1, 2, 0], [0, 0, 0, 0, 1, 1, 0, 0, 1, 2, 3, 1]),
            (3, [0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 2], [0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 0]),
            (1, [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]),
            (1, [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1], [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0]),
            (1, [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0], [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]),
            (12, [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], [0, 0, 0, 0, 0, 0, 2, 2, 2, 2, 2, 2]),
            (12, [12, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]),
            (7, [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 7], [0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 0]),
            (24, [2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2], [0, 0, 0, 0, 3, 3, 3, 3, 3, 3, 3, 3]),
            (66, [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11], [0, 0, 0, 4, 5, 0, 7, 8, 9, 10, 11, 12]),
            (66, [11, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1, 0], [0, 11, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1]),
            (30, [0, 0, 0, 0, 0, 0, 5, 5, 5, 5, 5, 5], [1, 1, 1, 1, 1, 1, 0, 0, 6, 6, 6, 6]),
            (5, [0, 0, 0, 2, 0, 1, 1, 0, 1, 0, 0, 0], [0, 0, 0, 0, 1, 0, 0, 1, 0, 1, 1, 1]),
            (17, [1, 2, 1, 0, 1, 0, 2, 1, 2, 3, 2, 2], [0, 0, 0, 1, 0, 1, 0, 2, 3, 4, 3, 3]),
            (40, [2, 5, 2, 2, 2, 5, 3, 3, 5, 2, 5, 4], [0, 0, 0, 3, 3, 6, 4, 4, 6, 3, 6, 5]),
            (
                100,
                [9, 7, 5, 8, 8, 10, 7, 10, 10, 6, 9, 11],
                [6, 0, 6, 9, 9, 11, 8, 11, 11, 7, 10, 12],
            ),
        ],
    )
    def test_maximum_bob_points(
        self, num_arrows: int, alice_arrows: list[int], expected: list[int]
    ):
        result = run_maximum_bob_points(Solution, num_arrows, alice_arrows)
        assert_maximum_bob_points(result, num_arrows, alice_arrows, expected)

    @pytest.mark.parametrize(
        "num_arrows, alice_arrows, expected",
        [
            (100000, [100000, *[0] * 11], [99989, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]),
            (100000, [*[0] * 11, 100000], [99990, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0]),
            (
                100000,
                [*[8333] * 11, 8337],
                [8322, 8334, 8334, 8334, 8334, 8334, 8334, 8334, 8334, 8334, 8334, 8338],
            ),
            (
                100000,
                [*[0] * 6, *[16666] * 5, 16670],
                [16656, 1, 1, 1, 1, 1, 0, 16667, 16667, 16667, 16667, 16671],
            ),
        ],
    )
    def test_maximum_bob_points_near_limits(
        self, num_arrows: int, alice_arrows: list[int], expected: list[int]
    ):
        result = run_maximum_bob_points(Solution, num_arrows, alice_arrows)
        assert_maximum_bob_points(result, num_arrows, alice_arrows, expected)
