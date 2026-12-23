import pytest

from leetcode_py import logged_test

from .helpers import assert_delete_duplicate_folder, run_delete_duplicate_folder
from .solution import Solution


class TestDeleteDuplicateFoldersInSystem:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "paths, expected",
        [
            ([["a"], ["c"], ["d"], ["a", "b"], ["c", "b"], ["d", "a"]], [["d"], ["d", "a"]]),
            (
                [
                    ["a"],
                    ["c"],
                    ["a", "b"],
                    ["c", "b"],
                    ["a", "b", "x"],
                    ["a", "b", "x", "y"],
                    ["w"],
                    ["w", "y"],
                ],
                [["c"], ["c", "b"], ["a"], ["a", "b"]],
            ),
            ([["a", "b"], ["c", "d"], ["c"], ["a"]], [["c"], ["c", "d"], ["a"], ["a", "b"]]),
            ([["a"]], [["a"]]),
            ([["a"], ["b"], ["c"]], [["a"], ["b"], ["c"]]),
            ([["a"], ["a", "x"], ["b"], ["b", "x"]], []),
            (
                [
                    ["a"],
                    ["a", "x"],
                    ["a", "x", "y"],
                    ["a", "z"],
                    ["b"],
                    ["b", "x"],
                    ["b", "x", "y"],
                    ["b", "z"],
                ],
                [],
            ),
            (
                [
                    ["a"],
                    ["a", "x"],
                    ["a", "x", "y"],
                    ["a", "z"],
                    ["b"],
                    ["b", "x"],
                    ["b", "x", "y"],
                    ["b", "z"],
                    ["b", "w"],
                ],
                [["a"], ["a", "z"], ["b"], ["b", "z"], ["b", "w"]],
            ),
            ([["a"], ["a", "x"], ["b"], ["b", "y"]], [["a"], ["a", "x"], ["b"], ["b", "y"]]),
            (
                [["a"], ["a", "x"], ["a", "x", "y"], ["b"], ["b", "x"]],
                [["a"], ["a", "x"], ["a", "x", "y"], ["b"], ["b", "x"]],
            ),
            (
                [["a"], ["a", "a"], ["a", "a", "a"], ["a", "a", "a", "a"]],
                [["a"], ["a", "a"], ["a", "a", "a"], ["a", "a", "a", "a"]],
            ),
            (
                [
                    ["a"],
                    ["a", "b"],
                    ["a", "b", "c"],
                    ["d"],
                    ["d", "a"],
                    ["d", "a", "b"],
                    ["d", "a", "b", "c"],
                ],
                [["d"]],
            ),
            (
                [
                    ["p"],
                    ["p", "q"],
                    ["p", "q", "r"],
                    ["s"],
                    ["s", "q"],
                    ["s", "q", "r"],
                    ["t"],
                    ["t", "q"],
                ],
                [["t"], ["t", "q"]],
            ),
            (
                [["a"], ["a", "bc"], ["d"], ["d", "b"], ["d", "c"]],
                [["a"], ["a", "bc"], ["d"], ["d", "b"], ["d", "c"]],
            ),
            ([["a"], ["b"], ["b", "a"], ["b", "a", "a"], ["a", "a"]], [["b"]]),
            (
                [
                    ["a", "a", "b", "a"],
                    ["a", "a", "b"],
                    ["a", "a"],
                    ["a", "b"],
                    ["a", "b", "b"],
                    ["a"],
                    ["a", "a", "a", "a"],
                    ["a", "a", "a"],
                ],
                [["a", "a"], ["a", "b"], ["a", "b", "b"], ["a"]],
            ),
            (
                [
                    ["a", "a", "a"],
                    ["b", "a", "b"],
                    ["b", "b"],
                    ["a"],
                    ["a", "a"],
                    ["b"],
                    ["b", "a"],
                    ["b", "b", "b", "a"],
                    ["b", "b", "b"],
                ],
                [["b", "a", "b"], ["b", "b"], ["a"], ["b"], ["b", "a"]],
            ),
            ([["a"], ["b", "a"], ["a", "a"], ["b"], ["b", "a", "a"]], [["b"]]),
            (
                [
                    ["a", "b", "a"],
                    ["a", "a"],
                    ["a", "b"],
                    ["a"],
                    ["a", "a", "a"],
                    ["a", "b", "b", "a"],
                    ["b"],
                    ["a", "b", "a", "a"],
                    ["a", "b", "b"],
                ],
                [["a", "b"], ["a"], ["b"]],
            ),
        ],
    )
    def test_delete_duplicate_folder(self, paths: list[list[str]], expected: list[list[str]]):
        result = run_delete_duplicate_folder(Solution, paths)
        assert_delete_duplicate_folder(result, expected)

    @pytest.mark.parametrize(
        "paths, expected",
        [
            (
                [
                    [
                        chr(97 + i % 26)
                        + chr(97 + i // 26 % 26)
                        + chr(97 + i // 676 % 26)
                        + chr(97 + i // 17576)
                    ]
                    for i in range(20000)
                ],
                [
                    [
                        chr(97 + i % 26)
                        + chr(97 + i // 26 % 26)
                        + chr(97 + i // 676 % 26)
                        + chr(97 + i // 17576)
                    ]
                    for i in range(20000)
                ],
            ),
            (
                [["p"], ["q"]]
                + [
                    [
                        r,
                        chr(97 + i % 26)
                        + chr(97 + i // 26 % 26)
                        + chr(97 + i // 676 % 26)
                        + chr(97 + i // 17576),
                    ]
                    for r in "pq"
                    for i in range(9999)
                ],
                [],
            ),
            ([["a"] * d for d in range(1, 501)], [["a"] * d for d in range(1, 501)]),
            ([[r] + ["a"] * d for r in "pq" for d in range(400)], []),
        ],
    )
    def test_delete_duplicate_folder_near_limits(
        self, paths: list[list[str]], expected: list[list[str]]
    ):
        result = run_delete_duplicate_folder(Solution, paths)
        assert_delete_duplicate_folder(result, expected)
