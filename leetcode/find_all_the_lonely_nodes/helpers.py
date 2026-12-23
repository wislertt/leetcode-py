from leetcode_py import TreeNode


def run_get_lonely_nodes(solution_class: type, root_list: list[int | None]):
    root = TreeNode[int].from_list(root_list)
    implementation = solution_class()
    return implementation.get_lonely_nodes(root)


def assert_get_lonely_nodes(result: list[int], expected: list[int]) -> bool:
    assert sorted(result) == sorted(expected)
    return True
