import pytest

from leetcode_py import logged_test

from .helpers import assert_count_matches, run_count_matches
from .solution import Solution


class TestCountItemsMatchingARule:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "items, rule_key, rule_value, expected",
        [
            (
                [
                    ["phone", "blue", "pixel"],
                    ["computer", "silver", "lenovo"],
                    ["phone", "gold", "iphone"],
                ],
                "color",
                "silver",
                1,
            ),
            (
                [
                    ["phone", "blue", "pixel"],
                    ["computer", "silver", "phone"],
                    ["phone", "gold", "iphone"],
                ],
                "type",
                "phone",
                2,
            ),
            ([["a", "b", "c"]], "type", "a", 1),
            ([["a", "b", "c"]], "color", "b", 1),
            ([["a", "b", "c"]], "name", "c", 1),
            ([["a", "b", "c"]], "name", "a", 0),
            ([["x", "x", "x"], ["x", "x", "x"], ["x", "x", "x"]], "color", "x", 3),
            ([["tv", "black", "sony"], ["tv", "white", "lg"]], "name", "apple", 0),
            (
                [["red", "green", "blue"], ["green", "blue", "red"], ["blue", "red", "green"]],
                "type",
                "red",
                1,
            ),
            (
                [["red", "green", "blue"], ["green", "blue", "red"], ["blue", "red", "green"]],
                "color",
                "red",
                1,
            ),
            ([["phone", "blue", "pixel"], ["phones", "blue", "pixel"]], "type", "phone", 1),
            ([["abcdefghij", "abcdefghij", "abcdefghij"]], "name", "abcdefghij", 1),
            (
                [["car", "red", "audi"], ["bike", "red", "bmx"], ["car", "blue", "bmw"]],
                "color",
                "red",
                2,
            ),
            (
                [["car", "red", "audi"], ["car", "red", "audi"], ["car", "blue", "audi"]],
                "name",
                "audi",
                3,
            ),
        ],
    )
    def test_count_matches(
        self, items: list[list[str]], rule_key: str, rule_value: str, expected: int
    ):
        result = run_count_matches(Solution, items, rule_key, rule_value)
        assert_count_matches(result, expected)

    @pytest.mark.parametrize(
        "items, rule_key, rule_value, expected",
        [
            ([["phone", "blue", "pixel"]] * 10000, "type", "phone", 10000),
            ([["phone", "blue", "pixel"]] * 10000, "name", "iphone", 0),
            ([["tv", "red", "lg"], ["tv", "blue", "lg"]] * 5000, "color", "blue", 5000),
        ],
    )
    def test_count_matches_near_limits(
        self, items: list[list[str]], rule_key: str, rule_value: str, expected: int
    ):
        result = run_count_matches(Solution, items, rule_key, rule_value)
        assert_count_matches(result, expected)
