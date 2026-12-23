from leetcode_py import TreeNode


def run_deepest_leaves_sum(solution_class: type, root_list: list[int | None]):
    root = TreeNode[int].from_list(root_list)
    implementation = solution_class()
    return implementation.deepest_leaves_sum(root)


def assert_deepest_leaves_sum(result: int, expected: int) -> bool:
    assert result == expected
    return True
