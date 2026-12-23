import pytest

from leetcode_py import logged_test

from .helpers import assert_valid_path, run_valid_path
from .solution import Solution


class TestFindIfPathExistsInGraph:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "n, edges, source, destination, expected",
        [
            (3, [[0, 1], [1, 2], [2, 0]], 0, 2, True),
            (6, [[0, 1], [0, 2], [3, 5], [5, 4], [4, 3]], 0, 5, False),
            (1, [], 0, 0, True),
            (2, [], 0, 1, False),
            (2, [], 1, 1, True),
            (2, [[0, 1]], 0, 1, True),
            (2, [[0, 1]], 1, 0, True),
            (4, [[0, 1], [1, 2], [2, 3]], 3, 0, True),
            (5, [[0, 1], [0, 2], [0, 3], [0, 4]], 4, 1, True),
            (6, [[0, 1], [1, 2], [2, 0], [3, 4], [4, 5], [5, 3]], 1, 4, False),
            (5, [[3, 4], [2, 3], [1, 2], [0, 1]], 0, 4, True),
            (7, [[0, 1], [2, 3], [4, 5], [5, 6], [1, 2]], 0, 3, True),
            (7, [[0, 1], [2, 3], [4, 5], [5, 6], [1, 2]], 0, 6, False),
            (6, [[3, 0], [5, 3], [2, 0]], 0, 5, True),
            (8, [[6, 3], [5, 0], [7, 4], [2, 1], [3, 0]], 0, 7, False),
            (10, [[9, 0], [8, 2], [9, 3], [9, 7], [9, 1], [5, 3], [6, 3]], 0, 9, True),
            (
                12,
                [[6, 3], [9, 0], [6, 4], [4, 2], [5, 0], [5, 2], [9, 8], [10, 8], [8, 3]],
                0,
                11,
                False,
            ),
        ],
    )
    def test_valid_path(
        self, n: int, edges: list[list[int]], source: int, destination: int, expected: bool
    ):
        result = run_valid_path(Solution, n, edges, source, destination)
        assert_valid_path(result, expected)

    @pytest.mark.parametrize(
        "n, edges, source, destination, expected",
        [
            (200000, [[i, i + 1] for i in range(199999)], 0, 199999, True),
            (200000, [[i, i + 1] for i in range(199999) if i != 100000], 0, 199999, False),
            (200000, [[0, i] for i in range(1, 200000)], 199999, 1, True),
            (200000, [], 0, 199999, False),
            (200000, [[i, (i + 1) % 200000] for i in range(200000)], 0, 100000, True),
        ],
    )
    def test_valid_path_near_limits(
        self, n: int, edges: list[list[int]], source: int, destination: int, expected: bool
    ):
        result = run_valid_path(Solution, n, edges, source, destination)
        assert_valid_path(result, expected)
