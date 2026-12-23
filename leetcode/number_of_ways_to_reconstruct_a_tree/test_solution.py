import pytest

from leetcode_py import logged_test

from .helpers import assert_check_ways, run_check_ways
from .solution import Solution


class TestNumberOfWaysToReconstructATree:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "pairs, expected",
        [
            ([[1, 2], [2, 3]], 1),
            ([[1, 2], [2, 3], [1, 3]], 2),
            ([[1, 2], [2, 3], [2, 4], [1, 5]], 0),
            ([[1, 2]], 2),
            ([[499, 500]], 2),
            ([[1, 2], [3, 4]], 0),
            ([[1, 2], [1, 3], [1, 4]], 1),
            ([[1, 2], [2, 3], [3, 4]], 0),
            ([[1, 2], [2, 3], [3, 4], [1, 4]], 0),
            ([[1, 2], [1, 3], [1, 4], [2, 3], [2, 4]], 2),
            ([[1, 2], [1, 3], [1, 4], [1, 5], [2, 3], [4, 5]], 2),
            ([[1, 2], [1, 3], [1, 4], [2, 3], [3, 4], [1, 5]], 1),
            ([[1, 3], [2, 3], [3, 4], [3, 5], [1, 2], [4, 5]], 2),
            ([[1, 2], [1, 3], [1, 4], [1, 5], [2, 3], [3, 4], [4, 5], [2, 5]], 0),
            ([[15, 204], [15, 450], [204, 264], [204, 406], [204, 450], [264, 406]], 2),
            ([[67, 416], [332, 416], [332, 476]], 0),
            ([[70, 251], [148, 251], [246, 251]], 1),
            ([[34, 105], [34, 333], [105, 317], [105, 333]], 2),
            ([[4, 232], [141, 232], [141, 351], [232, 351], [232, 419]], 2),
            ([[86, 129], [86, 344], [86, 433], [129, 344], [257, 344], [344, 433]], 1),
            ([[183, 399], [183, 437], [183, 458], [183, 498], [437, 498], [458, 498]], 1),
            ([[140, 410], [169, 410], [214, 338], [214, 410], [410, 423]], 0),
            ([[159, 260], [159, 309], [159, 400], [159, 413], [260, 309], [309, 400]], 1),
            ([[51, 321], [51, 327], [210, 321], [210, 327], [210, 436], [321, 327]], 0),
        ],
    )
    def test_check_ways(self, pairs: list[list[int]], expected: int):
        result = run_check_ways(Solution, pairs)
        assert_check_ways(result, expected)

    @pytest.mark.parametrize(
        "pairs, expected",
        [
            ([[x, y] for x in range(1, 448) for y in range(x + 1, 448)], 2),
            ([[1, y] for y in range(2, 501)], 1),
            (
                [[a, v] for v in range(2, 500) for a in (v >> s for s in range(1, v.bit_length()))],
                1,
            ),
            ([[r, y] for r in (1, 2) for y in range(3 + r % 2, 501, 2)], 0),
        ],
    )
    def test_check_ways_near_limits(self, pairs: list[list[int]], expected: int):
        result = run_check_ways(Solution, pairs)
        assert_check_ways(result, expected)
