from leetcode_py import TreeNode


def run_find_distance(solution_class: type, root_list: list[int | None], p: int, q: int):
    root = TreeNode[int].from_list(root_list)
    implementation = solution_class()
    return implementation.find_distance(root, p, q)


def assert_find_distance(result: int, expected: int) -> bool:
    assert result == expected
    return True
