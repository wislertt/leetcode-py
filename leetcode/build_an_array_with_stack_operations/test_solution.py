import pytest

from leetcode_py import logged_test

from .helpers import assert_build_array, run_build_array
from .solution import Solution


class TestBuildAnArrayWithStackOperations:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "target, n, expected",
        [
            ([1, 3], 3, ["Push", "Push", "Pop", "Push"]),
            ([1, 2, 3], 3, ["Push", "Push", "Push"]),
            ([1, 2], 4, ["Push", "Push"]),
            ([1], 1, ["Push"]),
            ([1], 100, ["Push"]),
            ([2], 2, ["Push", "Pop", "Push"]),
            ([3], 3, ["Push", "Pop", "Push", "Pop", "Push"]),
            ([2, 3, 4], 4, ["Push", "Pop", "Push", "Push", "Push"]),
            ([1, 3, 5], 5, ["Push", "Push", "Pop", "Push", "Push", "Pop", "Push"]),
            ([2, 4, 6], 8, ["Push", "Pop", "Push", "Push", "Pop", "Push", "Push", "Pop", "Push"]),
            ([1, 5], 10, ["Push", "Push", "Pop", "Push", "Pop", "Push", "Pop", "Push"]),
            (
                [4, 5, 9],
                9,
                [
                    "Push",
                    "Pop",
                    "Push",
                    "Pop",
                    "Push",
                    "Pop",
                    "Push",
                    "Push",
                    "Push",
                    "Pop",
                    "Push",
                    "Pop",
                    "Push",
                    "Pop",
                    "Push",
                ],
            ),
            (
                [1, 2, 7, 8],
                12,
                [
                    "Push",
                    "Push",
                    "Push",
                    "Pop",
                    "Push",
                    "Pop",
                    "Push",
                    "Pop",
                    "Push",
                    "Pop",
                    "Push",
                    "Push",
                ],
            ),
        ],
    )
    def test_build_array(self, target: list[int], n: int, expected: list[str]):
        result = run_build_array(Solution, target, n)
        assert_build_array(result, expected, target, n)

    @pytest.mark.parametrize(
        "target, n, expected",
        [(list(range(1, 101)), 100, ["Push"] * 100), ([100], 100, ["Push", "Pop"] * 99 + ["Push"])],
    )
    def test_build_array_near_limits(self, target: list[int], n: int, expected: list[str]):
        result = run_build_array(Solution, target, n)
        assert_build_array(result, expected, target, n)
