from leetcode_py import TreeNode


def run_max_ancestor_diff(solution_class: type, root_list: list[int | None]):
    root = TreeNode[int].from_list(root_list)
    implementation = solution_class()
    return implementation.max_ancestor_diff(root)


def assert_max_ancestor_diff(result: int, expected: int) -> bool:
    assert result == expected
    return True
