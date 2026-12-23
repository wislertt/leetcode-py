import pytest

from leetcode_py import logged_test

from .helpers import assert_watched_videos_by_friends, run_watched_videos_by_friends
from .solution import Solution


class TestGetWatchedVideosByYourFriends:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "watched_videos, friends, id, level, expected",
        [
            (
                [["A", "B"], ["C"], ["B", "C"], ["D"]],
                [[1, 2], [0, 3], [0, 3], [1, 2]],
                0,
                1,
                ["B", "C"],
            ),
            ([["A", "B"], ["C"], ["B", "C"], ["D"]], [[1, 2], [0, 3], [0, 3], [1, 2]], 0, 2, ["D"]),
            (
                [["A", "B"], ["C"], ["B", "C"], ["D"]],
                [[1, 2], [0, 3], [0, 3], [1, 2]],
                3,
                1,
                ["B", "C"],
            ),
            ([["a"], ["b"]], [[1], [0]], 0, 1, ["b"]),
            ([["a"], ["b"]], [[], []], 0, 1, []),
            ([["a"], ["b"], ["c"], ["d"]], [[1], [0, 2], [1, 3], [2]], 0, 3, ["d"]),
            ([["a"], ["b"], ["c"], ["d"]], [[1], [0, 2], [1, 3], [2]], 1, 3, []),
            (
                [["x"], ["z", "y"], ["y"], ["z"], ["z"]],
                [[1, 2, 3, 4], [0], [0], [0], [0]],
                0,
                1,
                ["y", "z"],
            ),
            (
                [["x"], ["z"], ["y"], ["w"], ["v"]],
                [[1, 2, 3, 4], [0], [0], [0], [0]],
                1,
                2,
                ["v", "w", "y"],
            ),
            ([["q"], ["b", "a"], ["a", "b"]], [[1, 2], [0], [0]], 0, 1, ["a", "b"]),
            ([["m"], ["n"], ["o"]], [[1, 2], [0, 2], [0, 1]], 0, 2, []),
            (
                [["a"], ["ab", "a"], ["abc", "ab"], ["b"]],
                [[1, 2, 3], [0], [0], [0]],
                0,
                1,
                ["a", "abc", "b", "ab"],
            ),
            ([["s"], ["t"], ["u"], ["v"], ["w"]], [[1], [0], [3], [2, 4], [3]], 0, 2, []),
            (
                [["a"], ["b"], ["c"], ["d", "e"], ["e"], ["f"]],
                [[1, 2], [0, 3], [0, 3, 4], [1, 2], [2, 5], [4]],
                0,
                2,
                ["d", "e"],
            ),
        ],
    )
    def test_watched_videos_by_friends(
        self,
        watched_videos: list[list[str]],
        friends: list[list[int]],
        id: int,
        level: int,
        expected: list[str],
    ):
        result = run_watched_videos_by_friends(Solution, watched_videos, friends, id, level)
        assert_watched_videos_by_friends(result, expected)

    @pytest.mark.parametrize(
        "watched_videos, friends, id, level, expected",
        [
            (
                [[f"v{i}"] for i in range(100)],
                [[1]] + [[i - 1, i + 1] for i in range(1, 99)] + [[98]],
                0,
                99,
                ["v99"],
            ),
            (
                [["same"] * 100 for _ in range(100)],
                [[j for j in range(100) if j != i] for i in range(100)],
                0,
                1,
                ["same"],
            ),
            (
                [["same"] * 100 for _ in range(100)],
                [[j for j in range(100) if j != i] for i in range(100)],
                99,
                99,
                [],
            ),
        ],
    )
    def test_watched_videos_by_friends_near_limits(
        self,
        watched_videos: list[list[str]],
        friends: list[list[int]],
        id: int,
        level: int,
        expected: list[str],
    ):
        result = run_watched_videos_by_friends(Solution, watched_videos, friends, id, level)
        assert_watched_videos_by_friends(result, expected)
