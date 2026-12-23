from leetcode_py import TreeNode


def run_btree_game_winning_move(solution_class: type, root_list: list[int | None], n: int, x: int):
    root = TreeNode[int].from_list(root_list)
    implementation = solution_class()
    return implementation.btree_game_winning_move(root, n, x)


def assert_btree_game_winning_move(result: bool, expected: bool) -> bool:
    assert result == expected
    return True
