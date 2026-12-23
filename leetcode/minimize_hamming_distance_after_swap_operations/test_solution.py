import pytest

from leetcode_py import logged_test

from .helpers import assert_minimum_hamming_distance, run_minimum_hamming_distance
from .solution import Solution


class TestMinimizeHammingDistanceAfterSwapOperations:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "source, target, allowed_swaps, expected",
        [
            ([1, 2, 3, 4], [2, 1, 4, 5], [[0, 1], [2, 3]], 1),
            ([1, 2, 3, 4], [1, 3, 2, 4], [], 2),
            ([5, 1, 2, 4, 3], [1, 5, 4, 2, 3], [[0, 4], [4, 2], [1, 3], [1, 4]], 0),
            ([1], [1], [], 0),
            ([1], [100000], [], 1),
            ([1, 2], [2, 1], [[0, 1]], 0),
            ([1, 2], [2, 1], [], 2),
            ([7, 7, 7], [7, 7, 7], [[0, 1], [1, 2]], 0),
            ([1, 1, 2], [1, 2, 2], [[0, 1], [1, 2], [0, 2]], 1),
            ([1, 2, 3, 4, 5], [5, 4, 3, 2, 1], [[0, 1], [1, 2], [2, 3], [3, 4]], 0),
            ([1, 2, 3, 4], [3, 4, 1, 2], [[0, 2], [2, 0], [0, 2], [1, 3]], 0),
            ([1, 2, 3, 4], [4, 3, 2, 1], [[0, 1], [2, 3]], 4),
            ([2, 2, 3, 3, 4], [3, 3, 2, 2, 4], [[0, 2], [1, 3]], 0),
            ([1, 2, 3, 4, 5, 6], [2, 1, 6, 5, 4, 3], [[0, 1], [2, 4], [4, 5]], 2),
        ],
    )
    def test_minimum_hamming_distance(
        self, source: list[int], target: list[int], allowed_swaps: list[list[int]], expected: int
    ):
        result = run_minimum_hamming_distance(Solution, source, target, allowed_swaps)
        assert_minimum_hamming_distance(result, expected)

    @pytest.mark.parametrize(
        "source, target, allowed_swaps, expected",
        [
            pytest.param(
                list(range(1, 100001)),
                list(range(100000, 0, -1)),
                [[i, i + 1] for i in range(99999)],
                0,
                id="chain",
            ),
            pytest.param(
                list(range(1, 100001)),
                list(range(100000, 0, -1)),
                [[0, i] for i in range(1, 100000)],
                0,
                id="star",
            ),
            pytest.param(
                [1] * 100000,
                [2] * 100000,
                [[i + 1, i] for i in range(99999)],
                100000,
                id="no-match",
            ),
            pytest.param(
                list(range(1, 100001)), list(range(100000, 0, -1)), [], 100000, id="no-swaps"
            ),
        ],
    )
    def test_minimum_hamming_distance_near_limits(
        self, source: list[int], target: list[int], allowed_swaps: list[list[int]], expected: int
    ):
        result = run_minimum_hamming_distance(Solution, source, target, allowed_swaps)
        assert_minimum_hamming_distance(result, expected)
