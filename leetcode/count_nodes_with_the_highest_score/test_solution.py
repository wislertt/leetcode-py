import pytest

from leetcode_py import logged_test

from .helpers import assert_count_highest_score_nodes, run_count_highest_score_nodes
from .solution import Solution


class TestCountNodesWithTheHighestScore:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "parents, expected",
        [
            ([-1, 2, 0, 2, 0], 3),
            ([-1, 2, 0], 2),
            ([-1, 0], 2),
            ([-1, 0, 0], 2),
            ([-1, 0, 1, 2, 3], 3),
            ([-1, 0, 0, 1, 1, 2, 2], 1),
            ([-1, 4, 4, 0, 0], 3),
            ([-1, 0, 0, 1, 2], 3),
            ([-1, 0, 1, 1, 2, 2, 3, 3], 1),
            ([-1, 3, 3, 0], 3),
            ([-1, 3, 5, 0, 0, 4], 2),
            ([-1, 4, 6, 0, 5, 3, 4, 0, 2], 1),
            ([-1, 10, 3, 11, 8, 6, 3, 11, 5, 0, 6, 9], 1),
            ([-1, 3, 6, 8, 11, 13, 8, 0, 0, 10, 2, 15, 6, 9, 7, 12], 1),
            ([-1, 18, 17, 13, 7, 12, 8, 11, 10, 4, 19, 0, 0, 15, 10, 6, 18, 6, 15, 12], 1),
        ],
    )
    def test_count_highest_score_nodes(self, parents: list[int], expected: int):
        result = run_count_highest_score_nodes(Solution, parents)
        assert_count_highest_score_nodes(result, expected)

    @pytest.mark.parametrize(
        "parents, expected",
        [
            pytest.param([-1, *range(99999)], 2, id="chain"),
            pytest.param([-1, *range(2, 100000), 0], 2, id="reversed-chain"),
            pytest.param([-1, *((i - 1) // 2 for i in range(1, 100000))], 1, id="complete"),
        ],
    )
    def test_count_highest_score_nodes_near_limits(self, parents: list[int], expected: int):
        result = run_count_highest_score_nodes(Solution, parents)
        assert_count_highest_score_nodes(result, expected)
