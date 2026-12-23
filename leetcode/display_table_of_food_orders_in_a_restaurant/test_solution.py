import pytest

from leetcode_py import logged_test

from .helpers import assert_display_table, run_display_table
from .solution import Solution


class TestDisplayTableOfFoodOrdersInARestaurant:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "orders, expected",
        [
            (
                [
                    ["David", "3", "Ceviche"],
                    ["Corina", "10", "Beef Burrito"],
                    ["David", "3", "Fried Chicken"],
                    ["Carla", "5", "Water"],
                    ["Carla", "5", "Ceviche"],
                    ["Rous", "3", "Ceviche"],
                ],
                [
                    ["Table", "Beef Burrito", "Ceviche", "Fried Chicken", "Water"],
                    ["3", "0", "2", "1", "0"],
                    ["5", "0", "1", "0", "1"],
                    ["10", "1", "0", "0", "0"],
                ],
            ),
            (
                [
                    ["James", "12", "Fried Chicken"],
                    ["Ratesh", "12", "Fried Chicken"],
                    ["Amadeus", "12", "Fried Chicken"],
                    ["Adam", "1", "Canadian Waffles"],
                    ["Brianna", "1", "Canadian Waffles"],
                ],
                [["Table", "Canadian Waffles", "Fried Chicken"], ["1", "2", "0"], ["12", "0", "3"]],
            ),
            (
                [
                    ["Laura", "2", "Bean Burrito"],
                    ["Jhon", "2", "Beef Burrito"],
                    ["Melissa", "2", "Soda"],
                ],
                [["Table", "Bean Burrito", "Beef Burrito", "Soda"], ["2", "1", "1", "1"]],
            ),
            ([["A", "1", "Tea"]], [["Table", "Tea"], ["1", "1"]]),
            ([["A", "500", "a"]], [["Table", "a"], ["500", "1"]]),
            (
                [["A", "7", "Tea"], ["A", "7", "Tea"], ["A", "7", "Tea"]],
                [["Table", "Tea"], ["7", "3"]],
            ),
            (
                [["A", "100", "Pie"], ["B", "20", "Pie"], ["C", "3", "Pie"]],
                [["Table", "Pie"], ["3", "1"], ["20", "1"], ["100", "1"]],
            ),
            (
                [["A", "2", "apple"], ["B", "2", "Banana"], ["C", "2", "Apple"]],
                [["Table", "Apple", "Banana", "apple"], ["2", "1", "1", "1"]],
            ),
            (
                [["A", "9", "Soup"], ["B", "10", "Salad"], ["C", "11", "Soup"]],
                [["Table", "Salad", "Soup"], ["9", "0", "1"], ["10", "1", "0"], ["11", "0", "1"]],
            ),
            (
                [["A B", "4", "Iced Tea"], ["C", "4", "Iced"], ["D", "4", "IcedTea"]],
                [["Table", "Iced", "Iced Tea", "IcedTea"], ["4", "1", "1", "1"]],
            ),
            (
                [["Abcdefghijklmnopqrst", "1", "Abcdefghijklmnopqrst"]],
                [["Table", "Abcdefghijklmnopqrst"], ["1", "1"]],
            ),
            (
                [
                    ["Ann", "12", "Egg"],
                    ["Cy", "50", "Egg"],
                    ["Bob", "12", "Rice"],
                    ["Ann", "50", "Cake"],
                    ["Bob", "50", "Cake"],
                ],
                [["Table", "Cake", "Egg", "Rice"], ["12", "0", "1", "1"], ["50", "2", "1", "0"]],
            ),
            (
                [
                    ["Ann", "5", "Egg"],
                    ["Bob", "12", "Egg"],
                    ["Ann", "50", "Rice"],
                    ["Ann", "5", "Cake"],
                    ["Ann", "5", "Rice"],
                    ["Bob", "12", "Egg"],
                    ["Bob", "5", "Egg"],
                    ["Ann", "1", "Rice"],
                ],
                [
                    ["Table", "Cake", "Egg", "Rice"],
                    ["1", "0", "0", "1"],
                    ["5", "1", "2", "1"],
                    ["12", "0", "2", "0"],
                    ["50", "0", "0", "1"],
                ],
            ),
            (
                [
                    ["Bob", "5", "Egg"],
                    ["Ann", "50", "Egg"],
                    ["Ann", "5", "Egg"],
                    ["Ann", "5", "Cake"],
                    ["Ann", "1", "Cake"],
                    ["Cy", "12", "Rice"],
                    ["Ann", "5", "Rice"],
                    ["Bob", "5", "Rice"],
                    ["Ann", "1", "Egg"],
                    ["Cy", "50", "Egg"],
                    ["Ann", "50", "Egg"],
                    ["Cy", "5", "Rice"],
                ],
                [
                    ["Table", "Cake", "Egg", "Rice"],
                    ["1", "1", "1", "0"],
                    ["5", "1", "2", "3"],
                    ["12", "0", "0", "1"],
                    ["50", "0", "3", "0"],
                ],
            ),
        ],
    )
    def test_display_table(self, orders: list[list[str]], expected: list[list[str]]):
        result = run_display_table(Solution, orders)
        assert_display_table(result, expected)

    @pytest.mark.parametrize(
        "orders, expected",
        [
            (
                [["A", str(i % 500 + 1), "Tea"] for i in range(50000)],
                [["Table", "Tea"], *[[str(t), "100"] for t in range(1, 501)]],
            )
        ],
    )
    def test_display_table_near_limits(self, orders: list[list[str]], expected: list[list[str]]):
        result = run_display_table(Solution, orders)
        assert_display_table(result, expected)
