import pytest

from leetcode_py import logged_test

from .helpers import assert_most_similar, run_most_similar
from .solution import Solution


class TestTheMostSimilarPathInAGraph:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "n, roads, names, target_path, expected",
        [
            (
                5,
                [[0, 2], [0, 3], [1, 2], [1, 3], [1, 4], [2, 4]],
                ["ATL", "PEK", "LAX", "DXB", "HND"],
                ["ATL", "DXB", "HND", "LAX"],
                [0, 2, 4, 2],
            ),
            (
                4,
                [[1, 0], [2, 0], [3, 0], [2, 1], [3, 1], [3, 2]],
                ["ATL", "PEK", "LAX", "DXB"],
                ["ABC", "DEF", "GHI", "JKL", "MNO", "PQR", "STU", "VWX"],
                [0, 1, 0, 1, 0, 1, 0, 1],
            ),
            (
                6,
                [[0, 1], [1, 2], [2, 3], [3, 4], [4, 5]],
                ["ATL", "PEK", "LAX", "ATL", "DXB", "HND"],
                ["ATL", "DXB", "HND", "DXB", "ATL", "LAX", "PEK"],
                [3, 4, 5, 4, 3, 2, 1],
            ),
            (2, [[0, 1]], ["AAA", "BBB"], ["BBB"], [1]),
            (2, [[0, 1]], ["AAA", "BBB"], ["AAA", "AAA", "AAA"], [0, 1, 0]),
            (3, [[0, 1], [1, 2]], ["AAA", "BBB", "CCC"], ["CCC", "BBB", "AAA"], [2, 1, 0]),
            (3, [[0, 1], [1, 2]], ["AAA", "BBB", "CCC"], ["AAA", "CCC"], [0, 1]),
            (
                4,
                [[0, 1], [0, 2], [0, 3]],
                ["HUB", "AAA", "BBB", "CCC"],
                ["AAA", "HUB", "CCC", "HUB", "BBB"],
                [1, 0, 3, 0, 2],
            ),
            (
                4,
                [[0, 1], [1, 2], [2, 3]],
                ["SFO", "SFO", "JFK", "JFK"],
                ["SFO", "JFK", "JFK", "SFO"],
                [0, 1, 2, 1],
            ),
            (
                4,
                [[0, 1], [1, 2], [2, 3]],
                ["CCC", "AAA", "AAA", "AAA"],
                ["BBB", "BBB", "CCC", "CCC", "BBB"],
                [0, 1, 0, 1, 0],
            ),
            (
                6,
                [[0, 1], [1, 2], [1, 3], [3, 4], [1, 5]],
                ["AAA", "CCC", "BBB", "AAA", "CCC", "CCC"],
                ["CCC", "BBB", "AAA"],
                [1, 2, 1],
            ),
            (
                5,
                [[0, 1], [0, 2], [0, 3], [1, 4], [4, 0]],
                ["CCC", "BBB", "CCC", "CCC", "BBB"],
                ["AAA", "CCC", "AAA", "AAA"],
                [0, 2, 0, 1],
            ),
            (
                4,
                [[0, 1], [1, 2], [1, 3], [0, 3]],
                ["AAA", "CCC", "BBB", "BBB"],
                ["BBB", "AAA", "AAA"],
                [2, 1, 0],
            ),
            (
                4,
                [[0, 1], [1, 2], [2, 3], [0, 2]],
                ["AAA", "CCC", "BBB", "BBB"],
                ["AAA", "CCC", "AAA", "BBB", "CCC"],
                [0, 1, 0, 2, 1],
            ),
        ],
    )
    def test_most_similar(
        self,
        n: int,
        roads: list[list[int]],
        names: list[str],
        target_path: list[str],
        expected: list[int],
    ):
        result = run_most_similar(Solution, n, roads, names, target_path)
        assert_most_similar(result, n, roads, names, target_path, expected)

    @pytest.mark.parametrize(
        "n, roads, names, target_path, expected",
        [
            (
                100,
                [[i, j] for i in range(100) for j in range(i + 1, 100)],
                ["AAA"] * 100,
                ["AAA"] * 100,
                [0, 1] * 50,
            ),
            (
                100,
                [[i, i + 1] for i in range(99)],
                ["A" + chr(65 + i // 26) + chr(65 + i % 26) for i in range(100)],
                ["A" + chr(65 + i // 26) + chr(65 + i % 26) for i in range(100)],
                list(range(100)),
            ),
        ],
    )
    def test_most_similar_near_limits(
        self,
        n: int,
        roads: list[list[int]],
        names: list[str],
        target_path: list[str],
        expected: list[int],
    ):
        result = run_most_similar(Solution, n, roads, names, target_path)
        assert_most_similar(result, n, roads, names, target_path, expected)
