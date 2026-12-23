from leetcode_py import TreeNode


def run_is_valid_sequence(solution_class: type, root_list: list[int | None], arr: list[int]):
    root = TreeNode[int].from_list(root_list)
    implementation = solution_class()
    return implementation.is_valid_sequence(root, arr)


def assert_is_valid_sequence(result: bool, expected: bool) -> bool:
    assert result == expected
    return True
