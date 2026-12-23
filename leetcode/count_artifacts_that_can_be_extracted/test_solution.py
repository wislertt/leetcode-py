import pytest

from leetcode_py import logged_test

from .helpers import assert_dig_artifacts, run_dig_artifacts
from .solution import Solution


class TestCountArtifactsThatCanBeExtracted:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "n, artifacts, dig, expected",
        [
            (2, [[0, 0, 0, 0], [0, 1, 1, 1]], [[0, 0], [0, 1]], 1),
            (2, [[0, 0, 0, 0], [0, 1, 1, 1]], [[0, 0], [0, 1], [1, 1]], 2),
            (1, [[0, 0, 0, 0]], [[0, 0]], 1),
            (2, [[0, 0, 1, 1]], [[0, 0], [0, 1], [1, 0]], 0),
            (2, [[0, 0, 1, 1]], [[1, 1], [1, 0], [0, 1], [0, 0]], 1),
            (4, [[0, 0, 0, 3]], [[0, 0], [0, 1], [0, 2], [0, 3]], 1),
            (4, [[0, 3, 3, 3]], [[0, 3], [1, 3], [3, 3]], 0),
            (3, [[0, 0, 0, 1], [1, 0, 1, 1]], [[2, 2]], 0),
            (5, [[0, 0, 1, 1], [3, 3, 4, 4]], [[3, 3], [3, 4], [4, 3], [4, 4], [0, 0]], 1),
            (1000, [[999, 999, 999, 999], [0, 0, 0, 0]], [[999, 999]], 1),
            (
                3,
                [[0, 1, 0, 1], [1, 1, 1, 2], [0, 0, 0, 0]],
                [[2, 1], [1, 2], [2, 2], [1, 1], [0, 2]],
                1,
            ),
            (
                4,
                [[3, 3, 3, 3], [0, 2, 2, 2], [1, 3, 1, 3], [3, 0, 3, 1]],
                [
                    [0, 2],
                    [1, 3],
                    [1, 0],
                    [1, 1],
                    [3, 3],
                    [0, 3],
                    [3, 0],
                    [2, 2],
                    [0, 1],
                    [1, 2],
                    [3, 2],
                    [3, 1],
                    [0, 0],
                ],
                4,
            ),
            (3, [[0, 1, 1, 2], [1, 0, 2, 0]], [[0, 1], [0, 2], [2, 2], [1, 2], [1, 0]], 0),
            (
                3,
                [[1, 0, 1, 1], [2, 0, 2, 0], [0, 1, 0, 1]],
                [[0, 1], [2, 0], [0, 2], [1, 0], [2, 1], [0, 0], [1, 1], [2, 2]],
                3,
            ),
        ],
    )
    def test_dig_artifacts(
        self, n: int, artifacts: list[list[int]], dig: list[list[int]], expected: int
    ):
        result = run_dig_artifacts(Solution, n, artifacts, dig)
        assert_dig_artifacts(result, expected)

    @pytest.mark.parametrize(
        "n, artifacts, dig, expected",
        [
            (
                1000,
                [[2 * i, 2 * j, 2 * i + 1, 2 * j + 1] for i in range(50) for j in range(500)],
                [[r, c] for r in range(100) for c in range(1000)],
                25000,
            ),
            (
                1000,
                [[2 * i, 2 * j, 2 * i + 1, 2 * j + 1] for i in range(50) for j in range(500)],
                [[r, c] for r in range(100) for c in range(1000)][:-1],
                24999,
            ),
        ],
    )
    def test_dig_artifacts_near_limits(
        self, n: int, artifacts: list[list[int]], dig: list[list[int]], expected: int
    ):
        result = run_dig_artifacts(Solution, n, artifacts, dig)
        assert_dig_artifacts(result, expected)
