import pytest

from leetcode_py import logged_test

from .helpers import assert_maximum_invitations, run_maximum_invitations
from .solution import Solution


class TestMaximumNumberOfAcceptedInvitations:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "grid, expected",
        [
            ([[1, 1, 1], [1, 0, 1], [0, 0, 1]], 3),
            ([[1, 0, 1, 0], [1, 0, 0, 0], [0, 0, 1, 0], [1, 1, 1, 0]], 3),
            ([[0]], 0),
            ([[1]], 1),
            ([[0, 0], [0, 0]], 0),
            ([[1, 1, 1, 1]], 1),
            ([[1], [1], [1], [1]], 1),
            ([[1, 1], [1, 0]], 2),
            ([[1, 1, 0], [1, 1, 0], [1, 1, 0]], 2),
            ([[1, 0, 0], [0, 1, 0], [0, 0, 1]], 3),
            ([[1, 1, 0, 0], [0, 1, 1, 0], [0, 0, 1, 1], [1, 0, 0, 0]], 4),
            ([[1, 0, 0, 1, 0], [0, 1, 0, 0, 1], [0, 0, 1, 1, 1]], 3),
            ([[0, 1, 0], [0, 0, 0], [0, 0, 0], [1, 1, 0], [0, 0, 1]], 3),
            (
                [
                    [0, 1, 0, 0, 0, 0],
                    [1, 0, 0, 0, 0, 0],
                    [0, 0, 1, 0, 0, 0],
                    [0, 1, 1, 0, 0, 0],
                    [0, 1, 1, 0, 0, 0],
                    [0, 1, 0, 0, 1, 1],
                ],
                4,
            ),
            (
                [
                    [0, 0, 1, 0, 0, 0, 0],
                    [0, 1, 0, 1, 1, 0, 0],
                    [0, 1, 1, 0, 1, 1, 1],
                    [0, 1, 0, 1, 0, 0, 1],
                    [1, 0, 0, 1, 1, 0, 0],
                    [0, 0, 1, 0, 0, 0, 1],
                    [0, 0, 1, 1, 1, 0, 0],
                ],
                7,
            ),
            (
                [
                    [0, 0, 0, 1, 0, 0, 0, 0],
                    [0, 0, 0, 1, 1, 0, 0, 0],
                    [0, 1, 1, 0, 0, 1, 0, 1],
                    [1, 0, 1, 0, 1, 0, 0, 0],
                    [0, 0, 1, 0, 0, 0, 0, 0],
                    [1, 0, 1, 0, 1, 1, 0, 0],
                    [0, 0, 0, 0, 0, 1, 0, 1],
                    [0, 0, 1, 1, 0, 0, 0, 1],
                ],
                7,
            ),
            (
                [
                    [0, 0, 1, 0, 0, 0, 0, 1, 0],
                    [0, 1, 0, 0, 0, 0, 1, 0, 0],
                    [0, 0, 0, 0, 0, 1, 0, 0, 0],
                    [0, 1, 1, 0, 0, 0, 0, 0, 0],
                    [0, 0, 0, 0, 0, 0, 0, 0, 0],
                    [0, 0, 0, 0, 0, 0, 0, 0, 1],
                    [1, 0, 0, 1, 0, 0, 0, 0, 0],
                    [0, 0, 0, 0, 0, 0, 1, 0, 0],
                    [0, 0, 0, 0, 1, 1, 0, 0, 0],
                    [0, 0, 0, 0, 0, 0, 0, 1, 0],
                ],
                8,
            ),
        ],
    )
    def test_maximum_invitations(self, grid: list[list[int]], expected: int):
        result = run_maximum_invitations(Solution, grid)
        assert_maximum_invitations(result, expected)

    @pytest.mark.parametrize(
        "grid, expected",
        [
            ([[1] * 200 for _ in range(200)], 200),
            ([[0] * 200 for _ in range(200)], 0),
            ([[1] * 200], 1),
            ([[1] for _ in range(200)], 1),
            ([[int(j in (i, i - 1)) for j in range(200)] for i in range(200)], 200),
            ([[int(j in (199 - i, 200 - i)) for j in range(200)] for i in range(200)], 200),
            ([[int(i < 50 or j < 50) for j in range(200)] for i in range(200)], 100),
        ],
    )
    def test_maximum_invitations_near_limits(self, grid: list[list[int]], expected: int):
        result = run_maximum_invitations(Solution, grid)
        assert_maximum_invitations(result, expected)
