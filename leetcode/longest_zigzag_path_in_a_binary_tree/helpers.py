from leetcode_py import TreeNode


def run_longest_zig_zag(solution_class: type, root_list: list[int | None]):
    root = TreeNode[int].from_list(root_list)
    implementation = solution_class()
    return implementation.longest_zig_zag(root)


def assert_longest_zig_zag(result: int, expected: int) -> bool:
    assert result == expected
    return True
