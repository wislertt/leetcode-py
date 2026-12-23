import pytest

from leetcode_py import logged_test

from .helpers import assert_invalid_transactions, run_invalid_transactions
from .solution import Solution


class TestInvalidTransactions:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "transactions, expected",
        [
            (
                ["alice,20,800,mtv", "alice,50,100,beijing"],
                ["alice,20,800,mtv", "alice,50,100,beijing"],
            ),
            (["alice,20,800,mtv", "alice,50,1200,mtv"], ["alice,50,1200,mtv"]),
            (["alice,20,800,mtv", "bob,50,1200,mtv"], ["bob,50,1200,mtv"]),
            ([], []),
            (["alice,0,1000,mtv"], []),
            (["alice,0,1001,mtv"], ["alice,0,1001,mtv"]),
            (["alice,1000,2000,mtv"], ["alice,1000,2000,mtv"]),
            (["alice,0,0,mtv", "alice,60,0,beijing"], ["alice,0,0,mtv", "alice,60,0,beijing"]),
            (["alice,0,0,mtv", "alice,61,0,beijing"], []),
            (["alice,9,100,mtv", "alice,100,100,beijing"], []),
            (["alice,20,800,mtv", "bob,20,800,beijing"], []),
            (["alice,20,800,mtv", "alice,20,800,mtv"], []),
            (
                ["alice,20,800,mtv", "alice,20,800,mtv", "alice,80,800,rome"],
                ["alice,20,800,mtv", "alice,20,800,mtv", "alice,80,800,rome"],
            ),
            (
                ["alice,20,1200,mtv", "alice,20,1200,mtv"],
                ["alice,20,1200,mtv", "alice,20,1200,mtv"],
            ),
            (
                ["alice,20,1500,mtv", "alice,70,100,rome"],
                ["alice,20,1500,mtv", "alice,70,100,rome"],
            ),
            (
                ["bob,300,10,rome", "bob,200,10,mtv", "bob,250,10,mtv", "bob,100,10,rome"],
                ["bob,300,10,rome", "bob,250,10,mtv"],
            ),
            (
                ["alice,10,5,mtv", "alice,70,5,rome", "alice,130,5,mtv", "alice,191,5,rome"],
                ["alice,10,5,mtv", "alice,70,5,rome", "alice,130,5,mtv"],
            ),
            (
                ["mtv,20,800,alice", "alice,20,800,mtv", "mtv,30,800,mtv"],
                ["mtv,20,800,alice", "mtv,30,800,mtv"],
            ),
            (
                [
                    "alice,262,221,rome",
                    "alice,276,707,rome",
                    "alice,50,584,rome",
                    "alice,243,564,rome",
                    "alice,282,96,rome",
                    "bob,42,266,mtv",
                ],
                [],
            ),
            (
                [
                    "alice,275,367,mtv",
                    "bob,361,812,mtv",
                    "alice,312,89,rome",
                    "alice,289,785,mtv",
                    "alice,49,1157,rome",
                    "alice,251,1019,mtv",
                    "bob,321,781,rome",
                    "alice,234,926,rome",
                ],
                [
                    "alice,275,367,mtv",
                    "bob,361,812,mtv",
                    "alice,312,89,rome",
                    "alice,289,785,mtv",
                    "alice,49,1157,rome",
                    "alice,251,1019,mtv",
                    "bob,321,781,rome",
                    "alice,234,926,rome",
                ],
            ),
            (
                [
                    "bob,166,350,rome",
                    "bob,325,692,mtv",
                    "alice,103,433,rome",
                    "bob,306,697,mtv",
                    "alice,96,1108,rome",
                    "bob,60,607,mtv",
                    "alice,209,550,mtv",
                    "alice,268,571,rome",
                    "alice,125,71,rome",
                    "alice,13,80,mtv",
                ],
                ["alice,96,1108,rome", "alice,209,550,mtv", "alice,268,571,rome"],
            ),
        ],
    )
    def test_invalid_transactions(self, transactions: list[str], expected: list[str]):
        result = run_invalid_transactions(Solution, transactions)
        assert_invalid_transactions(result, expected)

    @pytest.mark.parametrize(
        "transactions, expected",
        [
            (["alice,500,1000,mtv"] * 1000, []),
            (
                ["alice,500,1000,mtv"] * 999 + ["alice,560,0,rome"],
                ["alice,500,1000,mtv"] * 999 + ["alice,560,0,rome"],
            ),
            (
                [f"alice,{i},1000,mtv" for i in range(500)]
                + [f"alice,{i},1000,rome" for i in range(500, 1000)],
                [f"alice,{i},1000,mtv" for i in range(440, 500)]
                + [f"alice,{i},1000,rome" for i in range(500, 560)],
            ),
        ],
    )
    def test_invalid_transactions_near_limits(self, transactions: list[str], expected: list[str]):
        result = run_invalid_transactions(Solution, transactions)
        assert_invalid_transactions(result, expected)
