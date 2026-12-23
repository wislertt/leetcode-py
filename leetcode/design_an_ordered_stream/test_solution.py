import pytest

from leetcode_py import logged_test

from .helpers import assert_ordered_stream, run_ordered_stream
from .solution import OrderedStream


class TestDesignAnOrderedStream:
    @logged_test
    @pytest.mark.parametrize(
        "operations, inputs, expected",
        [
            (
                ["OrderedStream", "insert", "insert", "insert", "insert", "insert"],
                [[5], [3, "ccccc"], [1, "aaaaa"], [2, "bbbbb"], [5, "eeeee"], [4, "ddddd"]],
                [None, [], ["aaaaa"], ["bbbbb", "ccccc"], [], ["ddddd", "eeeee"]],
            ),
            (["OrderedStream", "insert"], [[1], [1, "xzpqt"]], [None, ["xzpqt"]]),
            (
                ["OrderedStream", "insert", "insert"],
                [[2], [1, "qhuhy"], [2, "mybwt"]],
                [None, ["qhuhy"], ["mybwt"]],
            ),
            (
                ["OrderedStream", "insert", "insert"],
                [[2], [2, "fordi"], [1, "putrp"]],
                [None, [], ["putrp", "fordi"]],
            ),
            (
                ["OrderedStream", "insert", "insert", "insert", "insert", "insert"],
                [[5], [1, "mosdh"], [2, "wsixz"], [3, "uongc"], [4, "jjrgy"], [5, "gjhyf"]],
                [None, ["mosdh"], ["wsixz"], ["uongc"], ["jjrgy"], ["gjhyf"]],
            ),
            (
                ["OrderedStream", "insert", "insert", "insert", "insert", "insert"],
                [[5], [5, "fzwyi"], [4, "amkcr"], [3, "umnpb"], [2, "biyvg"], [1, "szvtp"]],
                [None, [], [], [], [], ["szvtp", "biyvg", "umnpb", "amkcr", "fzwyi"]],
            ),
            (
                ["OrderedStream", "insert", "insert", "insert", "insert", "insert"],
                [[5], [2, "uyttk"], [3, "pkiqg"], [4, "awncn"], [5, "migbm"], [1, "jrjps"]],
                [None, [], [], [], [], ["jrjps", "uyttk", "pkiqg", "awncn", "migbm"]],
            ),
            (
                ["OrderedStream", "insert", "insert", "insert", "insert", "insert"],
                [[5], [1, "ebvig"], [3, "coywk"], [5, "gipwo"], [2, "znaep"], [4, "oopsa"]],
                [None, ["ebvig"], [], [], ["znaep", "coywk"], ["oopsa", "gipwo"]],
            ),
            (
                ["OrderedStream", "insert", "insert", "insert", "insert", "insert", "insert"],
                [
                    [6],
                    [2, "baviu"],
                    [1, "lqflh"],
                    [4, "wiowu"],
                    [3, "iyugr"],
                    [6, "kjyhh"],
                    [5, "rcxmu"],
                ],
                [None, [], ["lqflh", "baviu"], [], ["iyugr", "wiowu"], [], ["rcxmu", "kjyhh"]],
            ),
            (
                ["OrderedStream", "insert", "insert", "insert", "insert", "insert", "insert"],
                [
                    [6],
                    [4, "lrted"],
                    [5, "ojzlw"],
                    [6, "uvcei"],
                    [1, "bvyhh"],
                    [2, "mscar"],
                    [3, "vdvsd"],
                ],
                [None, [], [], [], ["bvyhh"], ["mscar"], ["vdvsd", "lrted", "ojzlw", "uvcei"]],
            ),
            (
                ["OrderedStream", "insert", "insert", "insert"],
                [[3], [3, "zzzzz"], [1, "zzzzz"], [2, "zzzzz"]],
                [None, [], ["zzzzz"], ["zzzzz", "zzzzz"]],
            ),
            (
                [
                    "OrderedStream",
                    "insert",
                    "insert",
                    "insert",
                    "insert",
                    "insert",
                    "insert",
                    "insert",
                ],
                [
                    [7],
                    [6, "nwumo"],
                    [1, "cbvxs"],
                    [4, "xhxan"],
                    [5, "mmuhn"],
                    [3, "hmzel"],
                    [7, "xvkql"],
                    [2, "uvsjd"],
                ],
                [
                    None,
                    [],
                    ["cbvxs"],
                    [],
                    [],
                    [],
                    [],
                    ["uvsjd", "hmzel", "xhxan", "mmuhn", "nwumo", "xvkql"],
                ],
            ),
            (
                [
                    "OrderedStream",
                    "insert",
                    "insert",
                    "insert",
                    "insert",
                    "insert",
                    "insert",
                    "insert",
                    "insert",
                    "insert",
                    "insert",
                ],
                [
                    [10],
                    [9, "xujem"],
                    [10, "fqkyx"],
                    [6, "qdmki"],
                    [5, "etgfc"],
                    [2, "djxaq"],
                    [3, "seypt"],
                    [1, "ophlo"],
                    [8, "mquzj"],
                    [7, "rftzv"],
                    [4, "qefso"],
                ],
                [
                    None,
                    [],
                    [],
                    [],
                    [],
                    [],
                    [],
                    ["ophlo", "djxaq", "seypt"],
                    [],
                    [],
                    ["qefso", "etgfc", "qdmki", "rftzv", "mquzj", "xujem", "fqkyx"],
                ],
            ),
            (
                [
                    "OrderedStream",
                    "insert",
                    "insert",
                    "insert",
                    "insert",
                    "insert",
                    "insert",
                    "insert",
                    "insert",
                    "insert",
                    "insert",
                    "insert",
                    "insert",
                    "insert",
                    "insert",
                    "insert",
                ],
                [
                    [15],
                    [9, "kxvat"],
                    [12, "cxjsc"],
                    [11, "piojc"],
                    [8, "dwued"],
                    [7, "ufgha"],
                    [15, "smhcu"],
                    [6, "vykgd"],
                    [10, "kzdkg"],
                    [3, "afmts"],
                    [4, "luqeq"],
                    [14, "okihw"],
                    [1, "ygdev"],
                    [2, "vjdal"],
                    [13, "ulhmp"],
                    [5, "tjzpk"],
                ],
                [
                    None,
                    [],
                    [],
                    [],
                    [],
                    [],
                    [],
                    [],
                    [],
                    [],
                    [],
                    [],
                    ["ygdev"],
                    ["vjdal", "afmts", "luqeq"],
                    [],
                    [
                        "tjzpk",
                        "vykgd",
                        "ufgha",
                        "dwued",
                        "kxvat",
                        "kzdkg",
                        "piojc",
                        "cxjsc",
                        "ulhmp",
                        "okihw",
                        "smhcu",
                    ],
                ],
            ),
        ],
    )
    def test_ordered_stream(
        self, operations: list[str], inputs: list[list[int | str]], expected: list[list[str] | None]
    ):
        result, _ = run_ordered_stream(OrderedStream, operations, inputs)
        assert_ordered_stream(result, expected)

    @pytest.mark.parametrize(
        "operations, inputs, expected",
        [
            pytest.param(
                ["OrderedStream"] + ["insert"] * 1000,
                [[1000]] + [[i, "abcde"] for i in range(1, 1001)],
                [None] + [["abcde"]] * 1000,
                id="ascending",
            ),
            pytest.param(
                ["OrderedStream"] + ["insert"] * 1000,
                [[1000]] + [[i, "zzzzz"] for i in range(1000, 0, -1)],
                [None] + [[]] * 999 + [["zzzzz"] * 1000],
                id="descending",
            ),
        ],
    )
    def test_ordered_stream_near_limits(
        self, operations: list[str], inputs: list[list[int | str]], expected: list[list[str] | None]
    ):
        result, _ = run_ordered_stream(OrderedStream, operations, inputs)
        assert_ordered_stream(result, expected)
