from leetcode_py import TreeNode


def run_sufficient_subset(solution_class: type, root_list: list[int | None], limit: int):
    root = TreeNode[int].from_list(root_list)
    implementation = solution_class()
    return implementation.sufficient_subset(root, limit)


def assert_sufficient_subset(result: TreeNode[int] | None, expected_list: list[int | None]) -> bool:
    expected = TreeNode[int].from_list(expected_list)
    assert result == expected
    return True
