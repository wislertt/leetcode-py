import pytest

from leetcode_py import logged_test

from .helpers import assert_find_smallest_region, run_find_smallest_region
from .solution import Solution


def _name(i: int) -> str:
    return "".join(chr(97 + i // 26**k % 26) for k in range(4))


class TestSmallestCommonRegion:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "regions, region1, region2, expected",
        [
            (
                [
                    ["Earth", "North America", "South America"],
                    ["North America", "United States", "Canada"],
                    ["United States", "New York", "Boston"],
                    ["Canada", "Ontario", "Quebec"],
                    ["South America", "Brazil"],
                ],
                "Quebec",
                "New York",
                "North America",
            ),
            (
                [
                    ["Earth", "North America", "South America"],
                    ["North America", "United States", "Canada"],
                    ["United States", "New York", "Boston"],
                    ["Canada", "Ontario", "Quebec"],
                    ["South America", "Brazil"],
                ],
                "Canada",
                "South America",
                "Earth",
            ),
            (
                [
                    ["Earth", "North America", "South America"],
                    ["North America", "United States", "Canada"],
                    ["United States", "New York", "Boston"],
                    ["Canada", "Ontario", "Quebec"],
                    ["South America", "Brazil"],
                ],
                "New York",
                "Boston",
                "United States",
            ),
            (
                [
                    ["Earth", "North America", "South America"],
                    ["North America", "United States", "Canada"],
                    ["United States", "New York", "Boston"],
                    ["Canada", "Ontario", "Quebec"],
                    ["South America", "Brazil"],
                ],
                "Canada",
                "Quebec",
                "Canada",
            ),
            (
                [
                    ["Earth", "North America", "South America"],
                    ["North America", "United States", "Canada"],
                    ["United States", "New York", "Boston"],
                    ["Canada", "Ontario", "Quebec"],
                    ["South America", "Brazil"],
                ],
                "Brazil",
                "Earth",
                "Earth",
            ),
            (
                [
                    ["Earth", "North America", "South America"],
                    ["North America", "United States", "Canada"],
                    ["United States", "New York", "Boston"],
                    ["Canada", "Ontario", "Quebec"],
                    ["South America", "Brazil"],
                ],
                "Ontario",
                "Brazil",
                "Earth",
            ),
            ([["A", "B", "C"], ["B", "D", "E"]], "D", "E", "B"),
            ([["A", "B", "C"], ["B", "D", "E"]], "D", "C", "A"),
            ([["A", "B", "C"], ["B", "D", "E"]], "D", "B", "B"),
            ([["B", "D", "E"], ["A", "B", "C"]], "E", "A", "A"),
            ([["A", "B"], ["B", "C"], ["C", "D"], ["D", "E"]], "E", "B", "B"),
            ([["D", "E"], ["C", "D"], ["B", "C"], ["A", "B"]], "D", "E", "D"),
            ([["a", "b"], ["b", "B"]], "a", "B", "a"),
            ([["M", "G", "L"], ["L", "P", "T"], ["Q", "M", "H"]], "P", "T", "L"),
            (
                [["S", "W", "C"], ["C", "L"], ["L", "B", "N"], ["H", "G", "S", "A", "U"]],
                "H",
                "U",
                "H",
            ),
            (
                [
                    ["X", "A"],
                    ["E", "G", "M"],
                    ["B", "H"],
                    ["A", "K"],
                    ["G", "B"],
                    ["I", "E", "W", "F"],
                    ["W", "R", "L"],
                    ["R", "X", "Q"],
                ],
                "I",
                "M",
                "I",
            ),
        ],
    )
    def test_find_smallest_region(
        self, regions: list[list[str]], region1: str, region2: str, expected: str
    ):
        result = run_find_smallest_region(Solution, regions, region1, region2)
        assert_find_smallest_region(result, expected)

    @pytest.mark.parametrize(
        "regions, region1, region2, expected",
        [
            pytest.param(
                [[_name(i), _name(i + 1)] for i in range(10**4)],
                _name(10**4),
                _name(5000),
                _name(5000),
                id="deep-chain",
            ),
            pytest.param(
                [[_name(i), *(_name(19 * i + j) for j in range(1, 20))] for i in range(10**4)],
                _name(19 * 9999 + 19),
                _name(19 * 9999 + 1),
                _name(9999),
                id="wide-siblings",
            ),
            pytest.param(
                [[_name(i), *(_name(19 * i + j) for j in range(1, 20))] for i in range(10**4)],
                _name(19 * 9999 + 19),
                _name(2),
                _name(0),
                id="wide-root",
            ),
        ],
    )
    def test_find_smallest_region_near_limits(
        self, regions: list[list[str]], region1: str, region2: str, expected: str
    ):
        result = run_find_smallest_region(Solution, regions, region1, region2)
        assert_find_smallest_region(result, expected)
