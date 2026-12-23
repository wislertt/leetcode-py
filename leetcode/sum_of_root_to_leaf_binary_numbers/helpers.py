from leetcode_py import TreeNode


def run_sum_root_to_leaf(solution_class: type, root_list: list[int | None]):
    root = TreeNode[int].from_list(root_list)
    implementation = solution_class()
    return implementation.sum_root_to_leaf(root)


def assert_sum_root_to_leaf(result: int, expected: int) -> bool:
    assert result == expected
    return True
