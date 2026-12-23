from leetcode_py import TreeNode


def run_can_merge(solution_class: type, tree_lists: list[list[int | None]]):
    built = [TreeNode[int].from_list(values) for values in tree_lists]
    trees = [tree for tree in built if tree is not None]
    implementation = solution_class()
    return implementation.can_merge(trees)


def assert_can_merge(result: TreeNode[int] | None, expected_list: list[int | None]) -> bool:
    expected = TreeNode[int].from_list(expected_list)
    assert result == expected
    return True
