import pytest

from leetcode_py import logged_test

from .helpers import assert_find_elements, run_find_elements
from .solution import FindElements


class TestFindElementsInAContaminatedBinaryTree:
    @logged_test
    @pytest.mark.parametrize(
        "root_list, targets, expected",
        [
            ([-1, None, -1], [1, 2], [False, True]),
            ([-1, -1, -1, -1, -1], [1, 3, 5], [True, True, False]),
            ([-1, None, -1, -1, None, -1], [2, 3, 4, 5], [True, False, False, True]),
            ([-1], [0, 1, 2], [True, False, False]),
            ([-1], [1000000], [False]),
            ([-1, -1], [0, 1, 2, 3], [True, True, False, False]),
            ([-1, -1, None, -1], [1, 3, 4, 7], [True, True, False, False]),
            ([-1, None, -1, None, -1], [2, 5, 6, 13, 14], [True, False, True, False, False]),
            (
                [-1, -1, -1, -1, -1, -1, -1],
                [6, 0, 7, 3, 3, 8],
                [True, True, False, True, True, False],
            ),
            (
                [-1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1],
                [0, 7, 14, 15, 1000000],
                [True, True, True, False, False],
            ),
            (
                [-1, -1, -1, None, -1],
                [12, 13, 26, 20, 22, 18, 22, 1],
                [False, False, False, False, False, False, False, True],
            ),
            (
                [-1, None, -1, None, -1, -1, -1, -1],
                [20, 29, 17, 8, 2, 35, 2, 6],
                [False, False, False, False, True, False, True, True],
            ),
            (
                [-1, None, -1, -1, -1, -1, -1, -1, -1],
                [27, 9, 27, 19, 27, 1, 1, 24],
                [False, False, False, False, False, False, False, False],
            ),
            (
                [
                    -1,
                    -1,
                    None,
                    -1,
                    None,
                    -1,
                    -1,
                    -1,
                    -1,
                    None,
                    -1,
                    None,
                    -1,
                    -1,
                    None,
                    None,
                    -1,
                    -1,
                ],
                [13, 35, 33, 24, 20, 9, 22, 12],
                [False, False, True, False, False, False, False, False],
            ),
            (
                [
                    -1,
                    None,
                    -1,
                    -1,
                    None,
                    -1,
                    -1,
                    -1,
                    None,
                    None,
                    -1,
                    None,
                    -1,
                    None,
                    -1,
                    -1,
                    None,
                    -1,
                    -1,
                    -1,
                    None,
                    -1,
                    -1,
                    None,
                    None,
                    None,
                    -1,
                ],
                [10, 15, 4, 35, 19, 36, 11, 19],
                [False, False, False, False, False, False, True, False],
            ),
        ],
    )
    def test_find_elements(
        self, root_list: list[int | None], targets: list[int], expected: list[bool]
    ):
        result, _ = run_find_elements(FindElements, root_list, targets)
        assert_find_elements(result, expected)

    @pytest.mark.parametrize(
        "root_list, targets, expected",
        [
            ([-1] * 10000, list(range(10000)), [True] * 10000),
            ([-1] * 10000, list(range(9995, 10005)), [True] * 5 + [False] * 5),
            ([-1] + [None, -1] * 19, [2**k - 2 for k in range(1, 20)], [True] * 19),
            ([-1] + [-1, None] * 19, [2**19 - 1, 2**19, 10**6], [True, False, False]),
            ([-1], [10**6] * 10000, [False] * 10000),
        ],
    )
    def test_find_elements_near_limits(
        self, root_list: list[int | None], targets: list[int], expected: list[bool]
    ):
        result, _ = run_find_elements(FindElements, root_list, targets)
        assert_find_elements(result, expected)
