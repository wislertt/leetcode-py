from leetcode_py import TreeNode


def run_get_all_elements(
    solution_class: type, root1_list: list[int | None], root2_list: list[int | None]
):
    root1 = TreeNode[int].from_list(root1_list)
    root2 = TreeNode[int].from_list(root2_list)
    implementation = solution_class()
    return implementation.get_all_elements(root1, root2)


def assert_get_all_elements(result: list[int], expected: list[int]) -> bool:
    assert result == expected
    return True
