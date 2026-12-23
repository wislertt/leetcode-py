import pytest

from leetcode_py import logged_test

from .helpers import assert_plates_between_candles, run_plates_between_candles
from .solution import Solution


class TestPlatesBetweenCandles:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "s, queries, expected",
        [
            ("**|**|***|", [[2, 5], [5, 9]], [2, 3]),
            (
                "***|**|*****|**||**|*",
                [[1, 17], [4, 5], [14, 17], [5, 11], [15, 16]],
                [9, 0, 0, 0, 0],
            ),
            ("||**||**|*", [[3, 8]], [2]),
            ("***", [[0, 2], [1, 1]], [0, 0]),
            ("|||", [[0, 2], [0, 0]], [0, 0]),
            ("|*|", [[0, 2], [0, 1], [1, 2], [1, 1]], [1, 0, 0, 0]),
            ("*|*", [[0, 2], [1, 1]], [0, 0]),
            ("**|", [[0, 2], [2, 2]], [0, 0]),
            ("|**", [[0, 2], [0, 0]], [0, 0]),
            ("|***|", [[0, 4], [0, 4], [1, 4], [0, 3]], [3, 3, 0, 0]),
            ("*|**|*|***|*", [[0, 11], [1, 10], [2, 9], [4, 6], [11, 11]], [6, 6, 1, 1, 0]),
            ("|*|*|*|*|", [[0, 8], [1, 7], [2, 6], [3, 5], [4, 4]], [4, 2, 2, 0, 0]),
            ("*|*|**", [[1, 4], [1, 2], [5, 5], [3, 4], [1, 5]], [1, 0, 0, 0, 1]),
            ("**|***|**", [[5, 8], [0, 0], [2, 4], [6, 7], [5, 8]], [0, 0, 0, 0, 0]),
            ("***|*||****|*|", [[8, 8], [8, 8], [4, 13], [6, 7], [0, 11]], [0, 0, 5, 0, 5]),
            ("****|*|***||**||****", [[6, 14], [9, 14], [2, 3], [9, 13], [7, 7]], [5, 2, 0, 0, 0]),
        ],
    )
    def test_plates_between_candles(self, s: str, queries: list[list[int]], expected: list[int]):
        result = run_plates_between_candles(Solution, s, queries)
        assert_plates_between_candles(result, expected)

    @pytest.mark.parametrize(
        "s, queries, expected",
        [
            pytest.param(
                *(
                    "|" + "*" * 99998 + "|",
                    [[0, 99999]] * 50000 + [[1, 99999]] * 50000,
                    [99998] * 50000 + [0] * 50000,
                ),
                id="all-plates-between-two-candles",
            ),
            pytest.param(*("*" * 100000, [[0, 99999]] * 100000, [0] * 100000), id="all-plates"),
            pytest.param(*("|" * 100000, [[0, 99999]] * 100000, [0] * 100000), id="all-candles"),
            pytest.param(
                *(
                    "|*" * 50000,
                    [[0, 99999]] * 50000 + [[1, 99998]] * 50000,
                    [49999] * 50000 + [49998] * 50000,
                ),
                id="alternating",
            ),
        ],
    )
    def test_plates_between_candles_near_limits(
        self, s: str, queries: list[list[int]], expected: list[int]
    ):
        result = run_plates_between_candles(Solution, s, queries)
        assert_plates_between_candles(result, expected)
